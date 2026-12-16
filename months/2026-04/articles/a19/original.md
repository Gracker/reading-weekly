# Test Multi-Device Interactions with the Android Emulator

![Author avatar](articles/a19/images/a19-001.png)

_Posted by Steven Jenkins, Product Manager, Android Studio_

![Image 32](articles/a19/images/a19-002.png)

Testing multi-device interactions is now easier than ever with the Android Emulator. Whether you are building a multiplayer game, extending your mobile application across form factors, or launching virtual devices that require a device connection, the Android Emulator now natively supports these developer experiences.

Previously, interconnecting multiple Android Virtual Devices (AVDs) caused significant friction. It required manually managing complex port forwarding rules just to get two emulators to connect.

Now you can take advantage of a new networking stack for the Android Emulator which brings zero-configuration peer-to-peer connectivity across all your AVDs.

### Interconnecting emulator instances

The new networking stack for the Android Emulator transforms how emulators communicate. Previously, each virtual device operated on its own local area network (LAN), effectively isolating it from other AVDs. The new Wi-Fi network stack changes this by creating a shared virtual network backplane that bridges all running instances on the same host machine.

#### Key Benefits:

*   **Zero-configuration:**No more manual port forwarding or scripting adb commands. AVDs on the same host appear on the same virtual network.

*   **Peer-to-peer connectivity:**Critical protocols like Wi-Fi Direct and Network Service Discovery (NSD) work out of the box between emulators.

*   **Improved stability:**Resolves long-standing stability issues, such as data loss and connection drops found in the legacy stack.

*   **Cross-platform consistency:**Works the same across Windows, macOS and Linux.

### Use Cases

The enhanced emulator networking supports a wide range of multi-device development scenarios:

*   **Multi-device apps:**Test file sharing, local multiplayer gaming, or control flows between a phone and another Android device.

*   **Continuous Integration:**Create robust, automated multi-device test pipelines without flaky network scripts.

*   **Android XR & AI glasses:**Easily test companion app pairing and data streaming between a phone and glasses within Android Studio.

*   **Automotive & Wear OS:**Validate connectivity flows between a mobile device and a vehicle head unit or smartwatch.

![Image 33](articles/a19/images/a19-003.gif)

_The new emulator networking stack allows multiple AVDs to share a virtual network,_

_enabling direct peer-to-peer communication with zero configuration._

### Get Started

The new networking capability is enabled by default in the latest Android Emulator release (36.5), which is available via the [Android Studio SDK Manager](https://developer.android.com/studio/intro/update#sdk-manager). Just update your emulator and launch multiple devices!

If you need to disable this feature or want to learn more, please refer to our [documentation](https://developer.android.com/studio/run/emulator-networking-interconnect).

As always, we appreciate any feedback. If you find a bug or issue, please [file an issue](https://developer.android.com/studio/report-bugs). Also you can be part of our vibrant Android developer community on [LinkedIn](https://www.linkedin.com/showcase/androiddev/posts/?feedView=all), [Medium](https://medium.com/androiddevelopers), [Youtube](https://www.youtube.com/c/AndroidDevelopers/videos), or [X](https://x.com/androidstudio).
