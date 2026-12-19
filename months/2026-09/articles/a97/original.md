# 高通性能优化实战之BoostFramework 性能接口使用说明

BoostFramework 性能接口使用说明背景在学习使用高通的性能框架QPerf时候，一般都会在frame

## BoostFramework 性能接口使用说明

## 背景

在学习使用高通的性能框架QPerf时候，一般都会在framework层面有一个专门的BoostFramework这个类来作为调用触发高通QPerf的业务实现。

![](articles/a97/images/a97-001.png)

那么BoostFramework.java中的这些接口具体应该如何调用呢？这个写接口含义和使用的场景又是什么呢？

## 概述

android.util.BoostFramework 通过反射加载 /system/framework/QPerformance.jar（实现类 com.qualcomm.qti.Performance），向 Qualcomm mpctl 守护进程发送性能锁请求以控制 CPU 频率、调度器参数、DDR 带宽、L3 缓存等硬件资源。

三个核心方法：

| 方法 | 用途 | IPC 路径 |
| --- | --- | --- |
| perfHint | 通过 hintId 查找 XML 配置并应用 | QPerformance → HAL → mpctl → MPCTL_CMD_PERFLOCKHINTACQ |
| perfLockAcquire | 直接传递 opcode/value 对，不走配置查找 | QPerformance → HAL → mpctl → MPCTL_CMD_PERFLOCKACQ |
| perfLockRelease | 手动释放性能锁 | QPerformance → HAL → mpctl → MPCTL_CMD_PERFLOCKREL |

## 1. perfHint

```java
public int perfHint(int hintId, String userDataStr, int userData1, int userData2)
```

### 参数

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| hintId | int | Hint ID，范围 0x1000--0x11FF，对应 perfboostsconfig.xml 中 Config 的 Id 属性 |
| userDataStr | String | Hint 标签/包名，用于日志标记 |
| userData1 | int | **duration（毫秒）**。传 0 使用 XML 中 Timeout 属性的值；传 >0 则覆盖 XML 配置的超时时间 |
| userData2 | int | **hint_type**。必须匹配 XML Config 的 Type 属性值。Config 若无 Type 属性则 mType=-1，无法通过 perfHint 触发 |

### 返回值

- > 0 --- 成功，返回 handle 编号
- -1 --- 失败（方法为 null、HAL 不可用等）

> **注意：** handle > 0 **不代表** 所有 resource 都实际生效。mpctl 代码明确注释："even if we fail to apply all resource locks we still add this request to our db as we had sent the handle to client"。每个 resource 的 sysfs 写入可能独立失败（如内核节点不存在），但整体请求仍返回成功。

### XML Config 匹配规则

GetBoostConfig() 精确匹配条件（四条件必须同时满足）：

```text
mId == hintId && mType == type     // Id 和 Type 都必须匹配
    && targetNameMatch && mEnable == true
```

**关键：** hintId 和 hintType（即 userData2）**同时参与匹配** 。例如 0x1081 Type=1 和 0x1081 Type=2 是不同的配置。如果传 Type=0 但 XML 中无 Type="0" 的 Config，则匹配失败。

### 使用案例

**案例 1：使用 XML 默认超时时间**

```java
BoostFramework boost = new BoostFramework("MyApp");
// duration=0，使用 XML 中 Timeout 属性的值
int handle = boost.perfHint(0x00001081, "my.package", 0, 1);
if (handle > 0) {
    Log.i(TAG, "boost applied, handle=" + handle);
}
// 锁会在 XML Timeout 时间后自动释放，无需手动调用 perfLockRelease
```

对应 XML 配置示例（perfboostsconfig.xml）：

```xml
<Config
    Id="0x00001081" Type="1" Enable="true" Timeout="2000" Target="sdm845"
    Resources="0x40804000, 0xFFF, 0x40804100, 0xFFF,
               0x40800000, 1747, 0x40800100, 1516" />
```

**案例 2：指定 duration 覆盖 XML 超时**

```java
// 覆盖 XML 的 Timeout，只持续 500ms
int handle = boost.perfHint(0x00001081, "my.package", 500, 1);
```

**案例 3：通过反射调用（适用于无法直接访问 @hide API 的模块）**

```java
Class<?> boostClass = Class.forName("android.util.BoostFramework");
Constructor<?> ctor = boostClass.getConstructor(String.class);
Object instance = ctor.newInstance("MyTag");
Method method = boostClass.getDeclaredMethod("perfHint",
        int.class, String.class, int.class, int.class);
int ret = (int) method.invoke(instance, 0x00001081, "my.package", 0, 1);
```

### 常见问题

| 现象 | 原因 | 解决 |
| --- | --- | --- |
| ret=-1，日志 sPerfHintFunc is null | 设备 QPerformance JAR 无此方法 | 换用 perfHint(int, int) 或 perfLockAcquire |
| ret > 0 但频率没变化 | ① duration 传了 >0 的小值（如 1ms），定时器立即释放；② 内核模块缺失（无 msm_performance），sysfs 写入静默失败；③ 资源被更高优先级锁抢占 | ① duration 传 0 用 XML Timeout；② 确认 /sys/module/msm_performance/ 是否存在 |
| Unsupported hint_id | XML Config 的 hintId/Type 不匹配，或文件未推送到设备 | 检查设备上 /vendor/etc/perf/perfboostsconfig.xml 是否有对应条目 |
| Config 不含 Type 属性 | mType=-1，无法通过 perfHint 触发 | 此类 Config 只能用 perfLockAcquire 直接传 opcode/value |

## 2. perfLockAcquire

```java
public int perfLockAcquire(int duration, int... list)
```

### 参数

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| duration | int | 锁持续时间（毫秒）。0 表示永久持有，需手动调用 perfLockRelease() |
| list | int... | **交替的 opcode/value 对**。偶数索引为资源 opcode（32 位编码），奇数索引为对应的值 |

与 perfHint 的核心区别：**直接传递 opcode/value 对，不走 XML 配置查找** ，因此不需要 XML 中有对应的 Config 条目。

### 返回值

- > 0 --- handle 编号
- -1 --- 失败

### 使用案例

**案例 1：短时触摸提频（200ms）**

框架 PhoneWindow 中触摸事件的典型提频方式：

```java
// 200ms 内将 min/max 频率提升到最大值
int handle = boost.perfLockAcquire(200,
    0x40800000, 0xFFF,   // MIN_FREQ BIG cluster  → max
    0x40800100, 0xFFF,   // MIN_FREQ LITTLE cluster → max
    0x40804000, 0xFFF,   // MAX_FREQ BIG cluster  → max
    0x40804100, 0xFFF    // MAX_FREQ LITTLE cluster → max
);
```

**案例 2：滑动提频（185ms，含调度器参数）**

```java
// sched_boost + min_freq 提升 + prefer_idle
int handle = boost.perfLockAcquire(185,
    0x40C00000, 0x01,    // SCHED_BOOST = 1
    0x40800000, 0x44C,   // MIN_FREQ BIG cluster → 1100MHz
    0x40800100, 0x44C,   // MIN_FREQ LITTLE cluster → 1100MHz
    0x40C04000, 0x01     // SCHED_PREFER_IDLE = 1
);
```

**案例 3：永久锁 + 手动释放**

```java
// duration=0，永久持有
int handle = boost.perfLockAcquire(0,
    0x40804000, 0xFFF,   // MAX_FREQ BIG → max
    0x40804100, 0xFFF    // MAX_FREQ LITTLE → max
);
// ... 执行需要提频的操作 ...
Thread.sleep(5000);
int ret = boost.perfLockRelease(); // 手动释放
```

### 常用资源 opcode 速查

| Opcode | 含义 | 值示例 |
| --- | --- | --- |
| 0x40800000 | CPU MIN_FREQ BIG cluster | 0xFFF=max, 0x44C=1100MHz |
| 0x40800100 | CPU MIN_FREQ LITTLE cluster | 同上 |
| 0x40804000 | CPU MAX_FREQ BIG cluster | 0xFFF=max |
| 0x40804100 | CPU MAX_FREQ LITTLE cluster | 0xFFF=max |
| 0x40C00000 | SCHED_BOOST | 1=boost, 3=最强boost |
| 0x40C04000 | SCHED_PREFER_IDLE | 0/1 |
| 0x40C20000 | SCHED_DOWNMIGRATE | 40=更难离开大核 |
| 0x40C1C000 | SCHED_UPMIGRATE | 50=更容易上大核 |
| 0x41800000 | CPUBW_HWMON_MIN_FREQ (DDR) | 59 |
| 0x43400000 | L3_MEMLAT_MIN_FREQ | 1190 |

## 3. perfLockRelease

```java
public int perfLockRelease()
```

### 说明

释放调用者当前持有的性能锁。

- duration > 0 的锁由 mpctl POSIX 定时器自动释放，无需显式调用
- duration = 0 的锁（永久锁）必须手动调用此方法释放

释放时 mpctl 将每个 resource 恢复到默认值：cpu_min_freq 写 0，cpu_max_freq 写 UINT_MAX（即不限制）。

### 返回值

- 1 --- 释放成功
- -1 --- 失败
- 若 handle 已被定时器自动释放，日志显示 "Request does not exist, nothing released"

### 使用案例

```java
BoostFramework boost = new BoostFramework("MyTag");

// 获取永久锁
int handle = boost.perfLockAcquire(0,
    0x40800000, 0xFFF,
    0x40800100, 0xFFF
);
if (handle > 0) {
    // 执行需要提频的密集计算
    doWork();
    // 手动释放
    int ret = boost.perfLockRelease();
    Log.i("MyTag", "release ret=" + ret);  // 预期 ret=1
}
```

### 日志解读

```text
// 正常释放
perf_lock_rel: input handle=112
Request removed

// 重复释放（锁已被定时器自动释放）
perf_lock_rel: input handle=100
Request does not exist, nothing released
```

## 调试技巧

查看 perf HAL 完整日志：

```bash
adb logcat -s "ANDR-PERF-MPCTL:*" "ANDR-PERF-OPTSHANDLER:*" "ANDR-PERF-RESOURCEQS:*" "ANDR-PERF-RESOURCE:*" "BoostFramework:*"
```

关键日志行解读：

```text
# perfHint 调用到达 mpctl，time 即 pl_time（duration 参数）
Received time=0, data=0, hint_id=0x1081 hint_type=1

# GetBoostConfig 查到了 N 对 opcode/value
mNumArgs=N

# 资源正在写入 sysfs（关注 ret 是否 >0）
[QPerf] cpu_options WRITE: node=/sys/module/msm_performance/parameters/cpu_max_freq fmt=... ret=19

# 定时器触发释放（time=0 且 hint_id=0x0 表示 release）
Received time=0, data=0, hint_id=0x0, hint_type=0 handle=112
perf_lock_rel: input handle=112
```

如果 perf_lock_acq 和 perf_lock_rel 之间间隔很短（毫秒级），说明 duration 太小或误传了极小值。

## perfHint vs perfLockAcquire 对比

| | perfHint | perfLockAcquire |
| --- | --- | --- |
| 资源来源 | XML Config 查找（perfboostsconfig.xml） | 调用方直接传 opcode/value |
| 需要 XML 配置 | 是（Id+Type 必须匹配） | 否 |
| 超时来源 | XML Timeout 或 userData1 | duration 参数 |
| 适用场景 | 固定平台的预定义场景（启动、滑动、安装等） | 灵活的一次性提频（触摸、自定义场景） |
| 框架使用 | 较少 | 大量使用（touch/scroll/fling） |

相关的BoostFramework实战使用剖析的方案已在马哥的[高级性能优化实战专题课程](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247495676&idx=1&sn=b325f1a8eb3609b21c32d8c20029fe63&scene=21#wechat_redirect)中有深入讲解，有需要学习的可以私聊马哥哈。



优惠获取方式及相关试看资料获取

性能优化课程详细课表：

[安卓系统性能优化高级实战开发专题发布啦](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247495662&idx=1&sn=034d778503708ba2213f7690d5c07b9a&scene=21#wechat_redirect)

性能优化部分成果展示：

[为什么性能优化是必学课？这些优化成果就是答案](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247495676&idx=1&sn=b325f1a8eb3609b21c32d8c20029fe63&scene=21#wechat_redirect)

请联系马哥微信：



更多fw开发和性能优化vip干货独享知识讨论，面试题讨论，及面试定制指导上岸fw工程师服务，课程优惠购买成为vip学员进入vip群，积极讨论各种行业难点痛点疑难问题，答疑服务等。
