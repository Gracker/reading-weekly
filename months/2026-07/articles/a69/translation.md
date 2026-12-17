# 强制内联可能会很慢

前几天我们在工作中把编译器从 Visual Studio 2010 升级到 2015，我注意到 Release 配置的构建时间涨了。涨得还挺明显：完整重编「引擎」从约 6 分钟变成约 12 分钟。得想想办法了！

用我之前加过的同一个[构建剖析器](https://aras-p.info/blog/2017/08/08/Unreasonable-Effectiveness-of-Profilers/)，我很快找到一个用 VS2015 要编译 10 分钟的 C++ 源文件，还有几个稍没那么极端的。

和之前一样，慢的文件往往是我们 SIMD 数学库的重度用户，我开始往「哎呀，要查清怎么削减它这么多复杂度，大概得费不少功夫」这个方向想。毕竟那是一堆我看不懂的模板的分形。

不过，在给微软的[缺陷报告](https://connect.microsoft.com/VisualStudio/feedback/details/3141368/cl-exe-in-vs2015-much-slower-to-compile-some-c-code-than-vs2010-template-heavy-5x-slower-with-o1-or-o2)里得到的反馈（「2015 编译同样代码比 2010 慢了很多」；不管怎样都值得告知他们）提示，罪魁祸首可能是我们对 `__forceinline` 的用法。

### 让两个函数不再内联，构建快了一倍

来自我对缺陷报告的回答：

> 这里的基本根因是有几个函数（一个是 `inverse_WorksFor_SingularAffineX`，还有几个类似的，看起来由同一组宏展开出来）有非常非常深的内联树。大约 8000 个独立的内联实例，其中大部分来自 `__forceinline` 函数。

看我们的代码，我能看到数学库里几乎所有东西都用了强制内联。据我所知（AFAIK），原因是为了绕过「SIMD 参数通过栈传递」的 x64 ABI 问题，这个问题在微软于 VS 2013 [加入](https://en.wikipedia.org/wiki/X86_calling_conventions#Microsoft_vectorcall) `__vectorcall` 之前一直存在。

多数内联是合理的，不过也许我们确实有些函数很长或很*深*？结果：还真有。我们有一个通过 SVD（奇异值分解）实现的「健壮矩阵求逆」函数，它被强制内联，连同它调用的一切。SVD 求逆是：几次矩阵转置、5 次 Jacobi 迭代（涉及一堆四元数-矩阵转换与转置）、奇异值排序、一些因式分解、再来几次四元数-矩阵转换等等。这些统统编译下来是 6.5 KB 的机器码。在我看来，这*远远*超出「适合强制内联」的合理范围了！

于是我把 `svdInverse` 和类似的 `svdOrthogonalize` 函数从头文件移到了 .cpp 文件。

**完整构建快了一倍**；从 11 分 54 秒降到 5 分 46 秒。

那个带很多单元测试的最慢文件，之前编译要 660 秒，现在 6.5 秒编完。这是一次……**100 倍的编译时间加速**。

> 编译器输出里如果有这样一项会很有用：某种诊断开关，能告诉我「嘿，你把这个标成了强制内联，但这个函数编译下来有好几 KB，而且被用在不止少数几个地方」。
>
> 因为今天要调查这种事，基本上就是「读源代码，猜哪些函数最后会很大」。或者，做一个不内联的特殊构建，再用 [Sizer](https://github.com/aras-p/sizer) / [SymbolSort](https://github.com/adrianstone55/SymbolSort) / [Bloaty McBloatface](https://github.com/google/bloaty) 找出大函数。这些在大型代码库里都挺麻烦的。

然后我又把另外两个函数也改成不内联，构建又快了点儿。完整构建回到了约 5 分钟，只是在几百万行的代码库里稍微挪动了 4 个函数。还不错！

*这一次*，构建慢的主因*不是*模板元编程！　:)

### 关于内联编译时间的合成测试

为了检查这是不是只是「我们的代码」里有的问题，我做了一个小的合成测试。里面是一堆没意义的、什么有用的事都不做的函数，但大致「近似」了我们代码库里的情况。

``` c++
#if defined(_MSC_VER)
#define INL __forceinline
#else
#define INL inline __attribute__((always_inline))
#endif

// --- Basic stuff of what you might see in a "SSE2 SIMD math library" code
#include <emmintrin.h>

struct float4
{
    __m128 val;
    float4() { val = _mm_setzero_ps(); }
    float4(float x) { val = _mm_set1_ps(x); }
    float4(float x, float y) { val = _mm_set_ps(y, x, y, x); }
    float4(float x, float y, float z) { val = _mm_set_ps(0.f, z, y, x); }
    float4(float x, float y, float z, float w) { val = _mm_set_ps(w, z, y, x); }
    float4(__m128 v) { val = v; }
};

static INL float4 operator+(const float4& a, const float4& b) { return float4(_mm_add_ps(a.val, b.val)); }
static INL float4 operator-(const float4& a, const float4& b) { return float4(_mm_sub_ps(a.val, b.val)); }
static INL float4 operator*(const float4& a, const float4& b) { return float4(_mm_mul_ps(a.val, b.val)); }
static INL float4 operator/(const float4& a, const float4& b) { return float4(_mm_div_ps(a.val, b.val)); }
static INL float4 csum(const float4 &p)
{
    __m128 r = _mm_add_ps(p.val, _mm_castsi128_ps(_mm_shuffle_epi32(_mm_castps_si128(p.val), _MM_SHUFFLE(0, 3, 2, 1))));
    return _mm_add_ps(r, _mm_castsi128_ps(_mm_shuffle_epi32(_mm_castps_si128(r), _MM_SHUFFLE(1, 0, 3, 2))));
}
static INL float4 dot(const float4 &p0, const float4 &p1) { return csum(p0*p1); }
static INL float4 dot(const float4 &p) { return dot(p, p); }
static INL float4 rsqrt(const float4 &x)
{
    #define C0  9.999998e-01f
    #define C1  3.0000002e+00f
    #define C2  .5f
    #define C3  340282346638528859811704183484516925440.f
    __m128 e = _mm_mul_ps(_mm_rsqrt_ps((__m128) x.val), _mm_set_ps(C0, C0, C0, C0));
    e = _mm_min_ps(e, _mm_set_ps(C3, C3, C3, C3));
    return _mm_mul_ps(_mm_mul_ps(e, _mm_set_ps(C2, C2, C2, C2)), _mm_sub_ps(_mm_set_ps(C1, C1, C1, C1), _mm_mul_ps(_mm_mul_ps(x.val, e), e)));
}
static INL float4 normalize(const float4 &v)
{
    return v*rsqrt(dot(v));
}

// --- Functions that don't really make sense, I just kinda randomly
// approximated what we had, without pulling all of it into a repro.
// They don't do anything useful whatsoever; just for testing compile
// time performance.

static INL float4 ident() { return float4(0.f, 0.f, 0.f, 1.f); }
static INL float4 whatever1(const float4 &x, const float4 &y)
{
    return csum(x) / x + y;
}
static INL float4 whatever2(const float4& q1, const float4& q2)
{
    return whatever1(q1 * q2, q2 - q1) * (q1 + q2);
}
static INL float4 whatever3(const float4 &pq, const float4 &mask)
{
    const float c8 = 0.923879532511287f;
    const float s8 = 0.38268343236509f;
    const float g = 5.82842712474619f;

    float4 ch = float4(2) * (normalize(pq) - normalize(mask));
    float4 sh = pq * normalize(ch);
    float4 r = ((g*sh*sh - ch*ch) + sh / float4(s8, s8, s8, c8)) * mask;
    return normalize(r);
}
struct matrix
{
    float4 m0, m1, m2;
};
static INL float4 whateverIteration(matrix &s, int count = 5)
{
    matrix qm;
    float4 q, v = ident();
    for (int iter = 0; iter < count; iter++)
    {
        q = whatever3(s.m0, float4(0, 0, 1, 1));
        v = whatever2(v, q);
        v = normalize(v);
        q = whatever3(s.m1, float4(1, 0, 0, 1));
        v = whatever2(v, q);
        v = normalize(v);
        q = whatever3(s.m2, float4(0, 1, 0, 1));
        v = whatever2(v, q);
        v = normalize(v);
    }
    return v;
}

// Now, kinda "obviously" this function is a bit too large to be force-inlined.
// This is what I'm testing with; having & not having an "INL" on this function.
static INL float4 whateverDecomposition(const matrix &a, const float4 &u, const float4 &v)
{
    float4 r;
    matrix s = a;
    s.m0 = normalize(s.m0) + u;
    s.m1 = normalize(s.m1) * v;
    s.m2 = normalize(s.m2);
    r = whateverIteration(s);
    r = normalize(v) * u + (normalize(u) / v);
    s.m0 = s.m0 + r;
    s.m1 = s.m1 + r;
    s.m2 = s.m2 + r;
    r = whateverIteration(s);
    s.m0 = s.m0 / normalize(r);
    s.m1 = s.m1 / normalize(v+r);
    s.m2 = s.m2 / normalize(v*r);
    r = whateverIteration(s);
    s.m0 = s.m0 * s.m1;
    s.m1 = s.m1 * s.m2 - r;
    s.m2 = s.m2 * s.m0 + r;
    r = whateverIteration(s);
    return r;
}

int main(int argc, const char** argv)
{
    matrix a;
    a.m0 = (float)argv[0][0];
    a.m1 = (float)argc;
    a.m2 = (float)(argv[0][0] - argc);

    float4 u = a.m0;
    float4 v = a.m1;
    float4 e = whateverDecomposition(a, a.m0, a.m1);
    e = e + whateverDecomposition(a, a.m2, normalize(a.m1));
    e = e + whateverDecomposition(a, normalize(a.m2), e);
    e = e + whateverDecomposition(a, e, e);
    e = e + whateverDecomposition(a, normalize(e), normalize(e));
    e = e * whateverDecomposition(a, e, e);
    e = e - whateverDecomposition(a, e, e);
    e = e * whateverDecomposition(a, e, e);
    e = e + whateverDecomposition(a, e, e);
    float4 r = normalize(e);

    return (int)_mm_cvtss_f32(r.val);
}
```

我在不同编译器下测了编译时间。Visual Studio 用 `/O2` 编译，clang/gcc 用 `-O2`，得到「优化构建」。全部在同一台机器上（Core i7-5820K）；clang/gcc 通过 Windows 10 的 Linux 子系统。所有情况都编译为 x64 架构。两个计时情形下，源码唯一的区别是去掉了单个 `whateverDecomposition` 函数的强制内联。

| 编译器           | 时间  | 去掉强制内联的时间 | 加速比 |
|--------------------|-------|---------------------------|---------|
| MSVC 2010 SP1      | 8.1s  | 0.4s                      | 20x     |
| MSVC 2015 Update 3 | 19.8s | 0.6s                      | **33x** |
| MSVC 2017 15.3     | 9.8s  | 0.7s                      | 14x     |
| g++ 5.4            | 1.5s  | 0.5s                      | 3x      |
| clang 3.8          | 0.5s  | 0.3s                      | 1.7x    |

结论似乎是：跟 gcc/clang 相比，Visual Studio 编译器在深层内联上*慢得多*。而且 VS2015 在那里某处确实有一次编译回归，到了 VS2017 基本消失了。

*（我本来会把这一切加到我在 Microsoft Connect 上的[缺陷报告](https://connect.microsoft.com/VisualStudio/feedback/details/3141368/cl-exe-in-vs2015-much-slower-to-compile-some-c-code-than-vs2010-template-heavy-5x-slower-with-o1-or-o2)里去……只是我好像没法在上面再加评论了。抱歉了微软！）*
