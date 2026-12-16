# Android 插桩原理与实践

插桩（Instrumentation） 是指在不修改原始源码的前提下，通过某种手段向目标程序中注入额外代码的技术。插桩的本质是代码增强：在某个方法执行前后、类加载时、或字段访问时，自动插入逻辑。

## 一、什么是插桩

**插桩（Instrumentation）** 是指在不修改原始源码的前提下，通过某种手段向目标程序中**注入额外代码** 的技术。

插桩的本质是**代码增强** ：在某个方法执行前后、类加载时、或字段访问时，自动插入逻辑。

```java
原始方法:
void onClick() { doSomething(); }

插桩后方法:
void onClick() {
    long start = System.currentTimeMillis();   // 注入：方法开始
    doSomething();
    long cost = System.currentTimeMillis() - start; // 注入：方法结束
    Logger.log("onClick cost: " + cost + "ms");
}
```

### 1.1 插桩 vs Hook

| 对比项 | 插桩 | Hook |
|---|---|---|
| 时机 | 编译期/类加载期（静态） | 运行时（动态） |
| 侵入性 | 无需改源码，修改字节码 | 修改运行时内存结构 |
| 稳定性 | 高，不依赖系统版本 | 低，Android 版本兼容问题多 |
| 典型工具 | ASM、Javassist、Transform | Xposed、epic、bhook |
| 典型用途 | 性能监控、埋点、AOP | 热修复、逆向分析 |

---

## 二、插桩的分类

### 2.1 按时机分类

```text
┌─────────────────────────────────────────────────────────┐
│                    Android 构建流程                       │
│                                                         │
│  .java/.kt  ──编译──>  .class  ──D8/R8──>  .dex         │
│                           ↑                             │
│                      字节码插桩                           │
│                    (Transform API)                       │
└─────────────────────────────────────────────────────────┘
```

| 分类 | 时机 | 工具 | 特点 |
|---|---|---|---|
| **源码插桩** | 编译前修改源码 | 注解处理器(APT) | 侵入性高，依赖源码 |
| **字节码插桩** | 编译后修改 .class | ASM、Javassist | 主流方案，无侵入 |
| **Dex 插桩** | 打包后修改 .dex | dexlib2 | 用于热修复/加固 |
| **运行时插桩** | 运行时动态修改 | 动态代理、Proxy | 只能代理接口 |

### 2.2 按粒度分类

- **方法级插桩** ：在方法入口/出口插入代码（最常用）

- **类级插桩** ：修改类的继承关系或接口实现

- **字段级插桩** ：监控字段的读写操作

- **调用点插桩** ：在方法调用处而非定义处插入代码

---

## 三、字节码基础

### 3.1 Java Class 文件结构

```text
ClassFile {
    magic               // 魔数 0xCAFEBABE
    minor_version
    major_version
    constant_pool[]     // 常量池
    access_flags        // 访问标志
    this_class          // 当前类
    super_class         // 父类
    interfaces[]        // 接口
    fields[]            // 字段
    methods[]           // 方法（含字节码指令）
    attributes[]        // 属性（含 SourceFile、LineNumber 等）
}
```

### 3.2 关键字节码指令

```text
方法调用相关:
  invokevirtual  - 调用实例方法（虚方法分派）
  invokespecial  - 调用构造方法/private 方法/super 方法
  invokestatic   - 调用静态方法
  invokeinterface- 调用接口方法
  invokedynamic  - Lambda / MethodHandle

变量操作:
  iload_0  - 加载 int 型局部变量 0（this）
  aload_1  - 加载引用型局部变量 1
  istore_2 - 存储到局部变量 2

数值操作:
  lsub  - long 减法
  lcmp  - long 比较
```

### 3.3 方法描述符

```text
// 源码：
long onClick(String name, int[] ids)

// 字节码描述符：
(Ljava/lang/String;[I)J
//  L...;  = 引用类型（类）
//  [      = 数组
//  I      = int
//  J      = long（返回值）
```

---

## 四、ASM 框架详解

ASM 是目前最主流的字节码操作库，Android Gradle 插件、ProGuard 等都基于它实现。

### 4.1 ASM 核心设计——访问者模式

```text
ClassReader（读取字节码）
    │
    ▼
ClassVisitor（访问类结构）
    ├── visitField()   → FieldVisitor
    └── visitMethod()  → MethodVisitor
                            ├── visitCode()        方法开始
                            ├── visitMethodInsn()  方法调用指令
                            ├── visitInsn()        普通指令
                            └── visitMaxs()        方法结束
    │
    ▼
ClassWriter（输出新字节码）
```

### 4.2 ASM 依赖引入

```gradle
// buildSrc/build.gradle 或 Gradle 插件模块
dependencies {
    implementation 'org.ow2.asm:asm:9.5'
    implementation 'org.ow2.asm:asm-commons:9.5'  // AdviceAdapter 等工具类
    implementation 'org.ow2.asm:asm-util:9.5'     // 调试用
}
```

### 4.3 核心 API

```text
// ClassReader：解析 .class 文件
ClassReader cr = new ClassReader(classBytes);

// ClassWriter：生成新的 .class 文件
// COMPUTE_FRAMES：自动计算栈帧，避免手动计算
ClassWriter cw = new ClassWriter(ClassWriter.COMPUTE_FRAMES);

// ClassVisitor：访问并修改类
ClassVisitor cv = new MyClassVisitor(Opcodes.ASM9, cw);

// 触发遍历（EXPAND_FRAMES：展开压缩栈帧）
cr.accept(cv, ClassReader.EXPAND_FRAMES);

// 获取修改后的字节码
byte[] newClassBytes = cw.toByteArray();
```

---

## 五、实战：方法耗时统计插桩

### 5.1 目标效果

```java
// 原始代码（开发者不需要改动）：
public void loadData() {
    // 网络请求...
}

// 插桩后自动变成：
public void loadData() {
    long __startTime = System.currentTimeMillis();
    try {
        // 网络请求...
    } finally {
        long __cost = System.currentTimeMillis() - __startTime;
        TimeTracker.record("loadData", __cost);
    }
}
```

### 5.2 实现 ClassVisitor

```java
public class TimingClassVisitor extends ClassVisitor {

    private String className;

    public TimingClassVisitor(ClassVisitor cv) {
        super(Opcodes.ASM9, cv);
    }

    @Override
    public void visit(int version, int access, String name,
                      String signature, String superName, String[] interfaces) {
        this.className = name;
        super.visit(version, access, name, signature, superName, interfaces);
    }

    @Override
    public MethodVisitor visitMethod(int access, String name, String descriptor,
                                     String signature, String[] exceptions) {
        MethodVisitor mv = super.visitMethod(access, name, descriptor, signature, exceptions);

        // 跳过构造方法、抽象方法、native 方法
        boolean isAbstract = (access & Opcodes.ACC_ABSTRACT) != 0;
        boolean isNative = (access & Opcodes.ACC_NATIVE) != 0;
        if ("<init>".equals(name) || isAbstract || isNative) {
            return mv;
        }

        // 返回我们的插桩 MethodVisitor
        return new TimingMethodVisitor(mv, access, name, descriptor);
    }
}
```

### 5.3 实现 MethodVisitor（使用 AdviceAdapter）

```java
// AdviceAdapter 是 ASM 提供的工具类，简化了方法入口/出口的处理
public class TimingMethodVisitor extends AdviceAdapter {

    private final String methodName;
    // 用于存储 startTime 的局部变量索引
    private int startTimeVarIndex;

    public TimingMethodVisitor(MethodVisitor mv, int access,
                               String name, String descriptor) {
        super(Opcodes.ASM9, mv, access, name, descriptor);
        this.methodName = name;
    }

    // 方法入口：插入 long startTime = System.currentTimeMillis();
    @Override
    protected void onMethodEnter() {
        // 调用 System.currentTimeMillis()，结果压栈
        mv.visitMethodInsn(
            INVOKESTATIC,
            "java/lang/System",
            "currentTimeMillis",
            "()J",
            false
        );
        // 分配新的局部变量存储 startTime（long 占 2 个槽位）
        startTimeVarIndex = newLocal(Type.LONG_TYPE);
        // 将栈顶 long 存储到局部变量
        mv.visitVarInsn(LSTORE, startTimeVarIndex);
    }

    // 方法出口（正常返回 + 异常返回都会触发）
    @Override
    protected void onMethodExit(int opcode) {
        // 再次获取当前时间
        mv.visitMethodInsn(INVOKESTATIC, "java/lang/System",
            "currentTimeMillis", "()J", false);
        // 加载 startTime
        mv.visitVarInsn(LLOAD, startTimeVarIndex);
        // currentTime - startTime
        mv.visitInsn(LSUB);
        // 加载方法名字符串
        mv.visitLdcInsn(methodName);
        // 交换栈顶两个元素（因为 record(String, long) 参数顺序）
        // 实际需要根据目标方法签名调整
        mv.visitMethodInsn(
            INVOKESTATIC,
            "com/example/tracker/TimeTracker",
            "record",
            "(Ljava/lang/String;J)V",
            false
        );
    }
}
```

---

## 六、Android Transform API（AGP 旧方案）

Transform API 是 Android Gradle Plugin 提供的字节码变换接口，允许在 .class → .dex 阶段介入。
> **注意** ：Transform API 在 AGP 7.0 已被标记为 @Deprecated，AGP 8.0 移除。新方案使用 **AsmClassVisitorFactory** 。

### 6.1 Transform 生命周期

```text
Kotlin/Java 源码
      │
      ▼ kotlinc / javac
  .class 文件
      │
      ▼ Transform 链（可注册多个）
  Transform 1 (你的插件)
  Transform 2 (...)
      │
      ▼ D8 / R8
   .dex 文件
```

### 6.2 旧方案：实现 Transform（AGP < 7.0）

```gradle
// Gradle 插件模块 build.gradle
apply plugin: 'java-gradle-plugin'
apply plugin: 'kotlin'

dependencies {
    implementation gradleApi()
    implementation 'com.android.tools.build:gradle:4.2.0'
    implementation 'org.ow2.asm:asm:9.5'
    implementation 'org.ow2.asm:asm-commons:9.5'
}

class TimingTransform : Transform() {

    override fun getName() = "TimingTransform"

    // 声明输入类型：CLASS（字节码）或 RESOURCES
    override fun getInputTypes(): Set<QualifiedContent.ContentType> =
        setOf(QualifiedContent.DefaultContentType.CLASSES)

    // 处理范围：PROJECT（仅自己项目）或 EXTERNAL_LIBRARIES（三方库）
    override fun getScopes(): MutableSet<QualifiedContent.Scope> =
        mutableSetOf(QualifiedContent.Scope.PROJECT)

    // 是否支持增量编译（重要！false = 每次全量处理，极慢）
    override fun isIncremental() = true

    override fun transform(transformInvocation: TransformInvocation) {
        val outputProvider = transformInvocation.outputProvider

        if (!transformInvocation.isIncremental) {
            outputProvider.deleteAll()
        }

        transformInvocation.inputs.forEach { input ->
            // 处理 jar 包
            input.jarInputs.forEach { jarInput ->
                val dest = outputProvider.getContentLocation(
                    jarInput.name, jarInput.contentTypes,
                    jarInput.scopes, Format.JAR
                )
                FileUtils.copyFile(jarInput.file, dest)
            }

            // 处理目录（项目自身编译出的 .class）
            input.directoryInputs.forEach { dirInput ->
                val dest = outputProvider.getContentLocation(
                    dirInput.name, dirInput.contentTypes,
                    dirInput.scopes, Format.DIRECTORY
                )
                transformDirectory(dirInput.file, dest)
            }
        }
    }

    private fun transformDirectory(src: File, dest: File) {
        src.walkTopDown().forEach { file ->
            val destFile = File(dest, file.relativeTo(src).path)
            if (file.isDirectory) {
                destFile.mkdirs()
            } else if (file.name.endsWith(".class")) {
                destFile.writeBytes(transformClass(file.readBytes()))
            } else {
                file.copyTo(destFile, overwrite = true)
            }
        }
    }

    private fun transformClass(classBytes: ByteArray): ByteArray {
        val cr = ClassReader(classBytes)
        val cw = ClassWriter(ClassWriter.COMPUTE_FRAMES)
        val cv = TimingClassVisitor(cw)
        cr.accept(cv, ClassReader.EXPAND_FRAMES)
        return cw.toByteArray()
    }
}

// 注册 Transform
class TimingPlugin : Plugin<Project> {
    override fun apply(project: Project) {
        val android = project.extensions.getByType(AppExtension::class.java)
        android.registerTransform(TimingTransform())
    }
}
```

---

## 七、新方案：AsmClassVisitorFactory（AGP 7.0+）

AGP 7.0 引入了基于 Instrumentation API 的新方案，性能更好，支持增量构建。

### 7.1 核心接口

```kotlin
// 定义你的 ClassVisitorFactory
@Suppress("UnstableApiUsage")
abstract class TimingClassVisitorFactory :
    AsmClassVisitorFactory<TimingParameters> {

    override fun createClassVisitor(
        classContext: ClassContext,
        nextClassVisitor: ClassVisitor
    ): ClassVisitor {
        return TimingClassVisitor(nextClassVisitor)
    }

    // 过滤：决定哪些类需要被处理
    override fun isInstrumentable(classData: ClassData): Boolean {
        // 只处理自己项目的类，排除三方库
        return classData.className.startsWith("com.example.myapp")
    }
}

// 参数接口（可选，用于向 factory 传递配置）
interface TimingParameters : InstrumentationParameters {
    @get:Input
    val enableTiming: Property<Boolean>
}
```

### 7.2 注册插件

```kotlin
class TimingPlugin : Plugin<Project> {
    override fun apply(project: Project) {
        val androidComponents = project.extensions
            .getByType(AndroidComponentsExtension::class.java)

        androidComponents.onVariants { variant ->
            variant.instrumentation.transformClassesWith(
                TimingClassVisitorFactory::class.java,
                InstrumentationScope.PROJECT  // 仅自己项目
            ) { params ->
                params.enableTiming.set(true)
            }
        }
    }
}
```

---

## 八、常见实战场景

### 8.1 无痕埋点（全量）

```text
目标：所有 Activity.onCreate() 自动上报页面访问
实现：
  - 在 ClassVisitor 中检测 superName == "android/app/Activity"
  - 在 visitMethod("onCreate") 中返回插桩 MethodVisitor
  - onMethodEnter 时调用 TrackManager.trackPageView(this.getClass().getSimpleName())
```

### 8.2 线程监控（替换调用点）

```java
// 目标：将所有 new Thread(...).start() 替换为线程池调用
// 方法：在 ClassVisitor 中 visitMethodInsn 拦截 INVOKESPECIAL Thread.<init>

@Override
public void visitMethodInsn(int opcode, String owner, String name,
                             String descriptor, boolean isInterface) {
    if (opcode == INVOKESPECIAL
            && "java/lang/Thread".equals(owner)
            && "<init>".equals(name)) {
        // 将 new Thread() 替换为 ThreadPoolManager.newThread()
        super.visitMethodInsn(INVOKESTATIC,
            "com/example/ThreadPoolManager", "newThread",
            descriptor, false);
        return;
    }
    super.visitMethodInsn(opcode, owner, name, descriptor, isInterface);
}
```

### 8.3 ANR/慢方法检测

```text
实现方案：
1. 注解 @SlowMethodCheck 标记需要监控的方法
2. ClassVisitor 中扫描带该注解的方法
3. 对这些方法执行 onMethodEnter/onMethodExit 插桩
4. 超过阈值（如 16ms）时上报告警
```

### 8.4 双亲委派监控（类加载插桩）

```text
// 对 ClassLoader.loadClass 进行插桩，监控类加载耗时
// 可用于发现冷启动期间类加载瓶颈
```

---

## 九、插桩与热修复的关系

插桩技术是很多热修复方案的基础：

```text
Tinker 热修复流程：

1. 基准包构建时：
   字节码插桩 → 每个方法插入 changeQuickRedirect 检测逻辑
   ↓
   if (changeQuickRedirect != null) {
       return PatchProxy.accessDispatch(...);  // 走补丁逻辑
   }
   // 原始逻辑

2. 补丁包下发时：
   加载补丁 Dex → 反射设置 changeQuickRedirect → 拦截生效
```

这种方案：

- **不依赖虚拟机实现** （不修改 ArtMethod），稳定性高

- **兼容性极强** ，全 Android 版本通用

- 代价是每个方法都有少量运行时开销（插桩代码检查）

---

## 十、调试与验证技巧

### 10.1 查看插桩结果

```text
# 反编译插桩后的 apk，查看字节码是否正确注入
./gradlew assembleDebug

# 方式 1：使用 jadx 反编译 apk
jadx app/build/outputs/apk/debug/app-debug.apk

# 方式 2：使用 javap 查看 .class 字节码
javap -c -verbose app/build/intermediates/javac/debug/classes/com/example/MainActivity.class

# 方式 3：在 Transform 中打印修改信息
println("Instrumented: $className#$methodName")
```

### 10.2 ASM Bytecode Viewer 插件

IntelliJ/Android Studio 可安装 **ASM Bytecode Viewer** 插件，直接在 IDE 中查看源码对应的字节码，是编写 ASM 插桩代码的必备工具。

### 10.3 ClassWriter 常见坑

```java
// 坑：COMPUTE_FRAMES 需要 ClassWriter 能加载类以计算栈帧
// 解决：重写 getClassLoader，指定正确的 ClassLoader
ClassWriter cw = new ClassWriter(ClassWriter.COMPUTE_FRAMES) {
    @Override
    protected ClassLoader getClassLoader() {
        return Thread.currentThread().getContextClassLoader();
    }
};
```

---

## 十一、性能与注意事项

| 注意项 | 说明 |
|---|---|
| **增量编译** | 务必实现增量逻辑，避免每次全量处理导致编译极慢 |
| **排除三方库** | 默认不处理三方库（jar），避免修改未知代码引发崩溃 |
| **栈帧计算** | 使用 COMPUTE_FRAMES，避免手动计算栈帧出错 |
| **异常处理** | 插入代码须考虑异常路径，AdviceAdapter.onMethodExit 已处理 |
| **混淆兼容** | 目标类名/方法名需在 proguard-rules.pro 中保持，或用描述符匹配 |
| **R8 兼容** | R8 会内联方法，可能导致插桩代码消失，需 keep 关键方法 |

---

## 十二、总结

```text
Android 插桩技术栈：

字节码层：  ASM / Javassist（操作 .class 字节码）
           │
构建集成层：Transform API（旧） / AsmClassVisitorFactory（新 AGP 7+）
           │
应用层：
  ├── 性能监控（方法耗时、ANR 检测）
  ├── 无痕埋点（页面/点击自动上报）
  ├── AOP（日志、权限、登录检查）
  ├── 线程监控（替换 new Thread）
  └── 热修复基础（Robust、Tinker 方法代理）
```

插桩的核心优势是**编译期确定、运行时零配置** ，相比运行时 Hook 更稳定、兼容性更好，是 Android 性能工程和框架开发的重要基础技能。
