# Android 系统自带机制的卸载更新都哪些实现方案

本文系统性地梳理**落地实现方案、代码落地、Android 16 适配策略**以及**反射在系统级应用中的安全边界**。

---

### 一、 “卸载更新”的 3 种技术实现路线

实现“卸载更新”的本质是：通知系统 `PackageManagerService (PMS)` 移除该包名在 `/data/app/` 下的更新目录，并重新激活 `/system` 或 `/vendor` 中的旧 base。

| 方案 | 原理 | 交互形式 | 权限要求 | 适用场景 |
| --- | --- | --- | --- | --- |
| **路线 1：PackageInstaller Session 卸载 (推荐)** | 调用现代 `PackageInstaller` 接口静默发起 `uninstall` | 完全静默 | 需系统签名 + `DELETE_PACKAGES` | 生产环境最佳实践，适配最新 Android |
| **路线 2：Runtime 执行 pm 命令** | 通过系统进程执行 `pm uninstall -k` shell | 完全静默 | 需 `android.uid.system` 共享系统进程 | 定制设备、工控机、车机快速实现 |
| **路线 3：原生系统 Intent 引导** | 唤起系统应用详情页由用户触发 | 有弹窗交互 | 无需特殊权限 | 普通 App 或无系统签名时的降级策略 |

下面重点讲解**纯代码静默回滚**的官方推荐实现（路线 1 和路线 2）。

---

### 二、 核心代码实现

#### 前提配置：`AndroidManifest.xml`

作为系统级应用，必须声明拥有系统权限，且必须用**系统平台签名 (Platform Key)** 进行签名：

```xml
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.systemapp"
    android:sharedUserId="android.uid.system"> <!-- 建议挂在系统进程下 -->

    <!-- 核心权限：静默卸载/删除应用 -->
    <uses-permission android:name="android.permission.DELETE_PACKAGES" />
    <!-- Android 11+ 必须声明包可见性查询 -->
    <uses-permission android:name="android.permission.QUERY_ALL_PACKAGES" />
    
    <application ...>
        <!-- 接收卸载结果的广播接收器 -->
        <receiver 
            android:name=".UninstallResultReceiver" 
            android:exported="true"
            android:permission="android.permission.INSTALL_PACKAGES" />
    </application>
</manifest>
```

#### 路线 1 代码：使用 PackageInstaller 进行现代标准卸载（推荐）

系统应用使用 `PackageInstaller.uninstall()` 时，只要传入标志位 `PackageManager.DELETE_KEEP_DATA`，系统就会自动识别为\*\*“仅卸载更新，保留系统内置版本和数据”\*\*。

```java
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInstaller;
import android.content.pm.PackageManager;
import android.os.Build;
import android.util.Log;

public class RollbackManager {
    private static final String TAG = "RollbackManager";

    /**
     * 触发卸载更新
     * @param context 上下文
     * @param packageName 需要回滚的包名
     */
    public static void rollbackToSystemVersion(Context context, String packageName) {
        PackageInstaller packageInstaller = context.getPackageManager().getPackageInstaller();

        // 配置卸载结果的回调广播
        Intent intent = new Intent(context, UninstallResultReceiver.class);
        intent.setAction("com.example.systemapp.ACTION_UNINSTALL_STATUS");
        
        int flags = PendingIntent.FLAG_UPDATE_CURRENT;
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            // Android 12+ 强制要求可变标志位
            flags |= PendingIntent.FLAG_MUTABLE;
        }
        
        PendingIntent sender = PendingIntent.getBroadcast(context, 0, intent, flags);

        // 关键标志位: DELETE_KEEP_DATA (值为 0x00000001)
        // 该标志位通知 PMS：保留用户数据，删除 /data 更新，恢复 /system 预置应用
        int uninstallFlags = 0x00000001; // 即 PackageManager.DELETE_KEEP_DATA

        try {
            // PackageInstaller 的系统级重载方法接收 flags
            // 若编译环境 hide API 受限，可通过下述 Method 反射调用隐藏重载：
            // packageInstaller.uninstall(VersionedPackage versionedPackage, int flags, IntentSender statusReceiver)
            java.lang.reflect.Method uninstallMethod = packageInstaller.getClass().getMethod(
                    "uninstall",
                    android.content.pm.VersionedPackage.class,
                    int.class,
                    android.content.IntentSender.class
            );
            
            android.content.pm.VersionedPackage versionedPackage = 
                    new android.content.pm.VersionedPackage(packageName, PackageManager.VERSION_CODE_HIGHEST);

            uninstallMethod.invoke(packageInstaller, versionedPackage, uninstallFlags, sender.getIntentSender());
            Log.i(TAG, "已向 PMS 发送卸载更新指令...");
        } catch (Exception e) {
            Log.e(TAG, "PackageInstaller 卸载失败，准备降级走底层命令行模式", e);
            fallbackCmdUninstall(packageName);
        }
    }

    /**
     * 兜底方案：如果当前是 system uid，直接执行底层进程命令
     */
    private static void fallbackCmdUninstall(String packageName) {
        try {
            // -k 参数即保留 /data/data 数据，仅移除 /data/app 升级包
            Process process = Runtime.getRuntime().exec("pm uninstall -k " + packageName);
            process.waitFor();
        } catch (Exception e) {
            Log.e(TAG, "Runtime 执行 pm 卸载失败", e);
        }
    }
}
```

#### 回调接收器：`UninstallResultReceiver.java`

```java
public class UninstallResultReceiver extends BroadcastReceiver {
    @Override
    public void onReceive(Context context, Intent intent) {
        int status = intent.getIntExtra(PackageInstaller.EXTRA_STATUS, PackageInstaller.STATUS_FAILURE);
        if (status == PackageInstaller.STATUS_SUCCESS) {
            Log.i("Rollback", "卸载更新成功！系统已自动切换回内置出厂版本。");
            // 注意：若回滚的是当前 App 自身，当前进程此时已被 kill，此代码不会被执行。
            // 若回滚的是其他系统组件，此处可执行拉起动作。
        } else {
            String message = intent.getStringExtra(PackageInstaller.EXTRA_STATUS_MESSAGE);
            Log.e("Rollback", "回滚失败: " + message);
        }
    }
}
```

---

### 三、 反射能否被系统识别导致失败？

**结论：如果你的 App 拥有系统签名并且声明了 `sharedUserId="android.uid.system"`，反射【完全不会】被拦截失败；但如果是普通应用或未正确提权的 App，【一定会】被拦截。**

#### 深度原理解释（Hidden API Restriction 机制）：

自 Android 9 (Pie) 引入 Hidden API Restriction（暗号深灰/黑名单限制）以来，系统通过调用栈追溯判断反射发起方的\*\*“豁免凭证 (Exemption)”\*\*：

1. **豁免名单与 Domain 判定：**
   Android 内部通过 `art::hiddenapi::AccessMethod` 检查类调用。系统预设了几个运行域：
   - `kCorePlatform` / `kPlatform`：平台域（系统进程、`/system/framework` 代码）。
   - `kApplication`：普通应用域。
2. **为什么系统 App 反射不会被拦截？**
   - 如果你在 `AndroidManifest.xml` 中配置了 `android:sharedUserId="android.uid.system"`，你的 App 进程将被 zygote 判定为 `Platform` 域（与 SystemServer 同级信用），**Android 系统的 Hidden API 拦截机制对其直接放行（豁免）**。
   - 即使没有 `sharedUserId`，如果你的 App 安装在 `/system/priv-app` 目录下，在 Android 机制中同样享有 API 访问白名单特权。

#### 保险方案（双保险）：

如果厂商的魔改 ROM 极端严格，导致反射仍然抛出 `NoSuchMethodException`，有两种系统级手段破除限制：

1. **通过系统属性豁免限制（最推荐的系统级操作）：**
   在设备构建或 Init 脚本中，配置系统豁免策略：

   ```bash
   setprop persist.sys.hiddenapi.policy 1
   ```

   *值为 `1` 代表针对所有 API 都不阻断，仅打印 Log。*
2. **使用“元反射 (Double Reflection / FreeReflection)”技术：**
   利用 Java `Unsafe` 或 Native 内存指针修改 ArtMethod 的 `access_flags_`，在内存中消除反射限制。

---

### 四、 针对 Android 16 (Baklava) 的专项适配

Android 15 和 2025 年即将推出的 Android 16 对底层安全机制做出了更加激进的收紧。适配 Android 16 时回滚方案需重点关注以下 4 点：

#### 1. 16KB Page Size (16KB 内存页面适配)

- **影响：** Android 15/16 开始全面转向支持 16KB 页大小。回滚时，从高版本跳回老版本系统 APK，老版本系统 APK 内打包的 Native `.so` 动态库可能还是基于 4KB 页对齐编译的。
- **对策：** 确保固化在 `/system` 原始镜像里的旧版本 App 的 SO 库已经过 `max-page-size=16384` 重新编译链接，否则在 Android 16 设备上降级激活老版本瞬间，App 会因 `ELF alignment` 检查失败直接崩溃（SIGSEGV）。

#### 2. 私有与内部 Intent 的严格封锁

- 在 Android 14/15/16 中，隐式广播和无特定目标的 `PendingIntent` 会受到极其严苛的运行时封锁。
- **对策：** 回滚时注册的 `UninstallResultReceiver`，必须显式调用 `intent.setPackage(context.getPackageName())` 明确指定接收者包名，并且必须使用 `PendingIntent.FLAG_MUTABLE`。

#### 3. 包停止状态 (Stopped State) 与拉起限制

- Android 16 进一步强化了应用在卸载更新后进入 `FLAG_STOPPED`（停止状态）的安全策略。
- **对策：** 当卸载 `/data` 更新后，App 会重置回系统的初始状态，此时它处于冻结（Stopped）状态，系统的静态广播（如 `BOOT_COMPLETED`）无法唤醒它。必须由系统框架层（或另一个守护进程服务）通过携带 `Intent.FLAG_INCLUDE_STOPPED_PACKAGES` 标志显式 `startService` 或 `startActivity` 重新“激活”它。

#### 4. Shared User ID 的废弃演进

- Google 从 Android 10 开始就弃用 `sharedUserId`，但由于历史系统兼容原因一直未强行移除。在 Android 15/16 中，声明了 `android.uid.system` 的应用会收到来自编译器和运行时的 Deprecation 告警。
- **对策：** 如果你的设备完全由你们自主开发定义，建议逐步迁移至 **SELinux Domain 绑定 + 特权权限白名单配置 (`/system/etc/permissions/privapp-permissions-xxx.xml`)**，替代直接粗暴依赖 `sharedUserId`。授予应用专属的 `DELETE_PACKAGES` 权限，以适应 Android 未来的沙盒演进架构。
