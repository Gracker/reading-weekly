# FrameMetrics  |  API reference

-   [Android Developers](https://developer.android.com/)
-   [Develop](https://developer.android.com/develop)
-   [API reference](https://developer.android.com/reference)

该内容对您有帮助吗？

-   本页内容
-   
    -   
    -   
    -   
    -   
-   
    -   
    -   
    -   
    -   
    -   
    -   
    -   
    -   
    -   
    -   
    -   
    -   
    -   
    -   
    -   
-   
    -   )
-   
    -   )

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

Summary:  |  |  | 

# FrameMetrics Stay organized with collections Save and categorize content based on your preferences.

* * *

[Kotlin](https://developer.android.com/reference/kotlin/android/view/FrameMetrics) |Java

`public final class FrameMetrics`
`extends [Object](https://developer.android.com/reference/java/lang/Object)`

<table class="jd-inheritance-table"><tbody><tr><td colspan="2" class="jd-inheritance-class-cell"><a href="https://developer.android.com/reference/java/lang/Object">java.lang.Object</a></td></tr><tr><td class="jd-inheritance-space">&nbsp;&nbsp;&nbsp;↳</td><td colspan="1" class="jd-inheritance-class-cell">android.view.FrameMetrics</td></tr></tbody></table>

* * *

Class containing timing data for various milestones in a frame lifecycle reported by the rendering subsystem.

Supported metrics can be queried via their corresponding identifier.

## Summary

|
### Constants

 |
| --- |
| `int` | `[ANIMATION_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#ANIMATION_DURATION)`

Metric identifier for animation callback duration.

 |
| `int` | `[COMMAND_ISSUE_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#COMMAND_ISSUE_DURATION)`

Metric identifier for command issue duration.

 |
| `int` | `[DEADLINE](https://developer.android.com/reference/android/view/FrameMetrics#DEADLINE)`

Metric identifier for the total duration that was available to the app to produce a frame.

 |
| `int` | `[DRAW_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#DRAW_DURATION)`

Metric identifier for draw duration.

 |
| `int` | `[FIRST_DRAW_FRAME](https://developer.android.com/reference/android/view/FrameMetrics#FIRST_DRAW_FRAME)`

Metric identifier for a boolean value determining whether this frame was the first to draw in a new Window layout.

 |
| `int` | `[FRAME_TIMELINE_VSYNC_ID](https://developer.android.com/reference/android/view/FrameMetrics#FRAME_TIMELINE_VSYNC_ID)`

Metric identifier for the frame's VSync identifier.

 |
| `int` | `[GPU_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#GPU_DURATION)`

Metric identifier for GPU duration.

 |
| `int` | `[INPUT_HANDLING_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#INPUT_HANDLING_DURATION)`

Metric identifier for input handling duration.

 |
| `int` | `[INTENDED_VSYNC_TIMESTAMP](https://developer.android.com/reference/android/view/FrameMetrics#INTENDED_VSYNC_TIMESTAMP)`

Metric identifier for the timestamp of the intended vsync for this frame.

 |
| `int` | `[LAYOUT_MEASURE_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#LAYOUT_MEASURE_DURATION)`

Metric identifier for layout/measure duration.

 |
| `int` | `[SWAP_BUFFERS_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#SWAP_BUFFERS_DURATION)`

Metric identifier for swap buffers duration.

 |
| `int` | `[SYNC_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#SYNC_DURATION)`

Metric identifier for sync duration.

 |
| `int` | `[TOTAL_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#TOTAL_DURATION)`

Metric identifier for total frame duration.

 |
| `int` | `[UNKNOWN_DELAY_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#UNKNOWN_DELAY_DURATION)`

Metric identifier for unknown delay.

 |
| `int` | `[VSYNC_TIMESTAMP](https://developer.android.com/reference/android/view/FrameMetrics#VSYNC_TIMESTAMP)`

Metric identifier for the timestamp of the actual vsync for this frame.

 |

|
### Public constructors

 |
| --- |
| `[FrameMetrics](https://developer.android.com/reference/android/view/FrameMetrics#FrameMetrics\(android.view.FrameMetrics\))([FrameMetrics](https://developer.android.com/reference/android/view/FrameMetrics) other)`

Constructs a FrameMetrics object as a copy.

 |

|
### Public methods

 |
| --- |
| `long` | `[getMetric](https://developer.android.com/reference/android/view/FrameMetrics#getMetric\(int\))(int id)`

Retrieves the value associated with Metric identifier `id` for this frame.

 |

|
### Inherited methods

 |
| --- |
| From class `[java.lang.Object](https://developer.android.com/reference/java/lang/Object)`

<table class="responsive"><tbody><tr data-version-added="1"><td><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/Object">Object</a></code></td><td width="100%"><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/Object#clone()">clone</a>()</code><p>Creates and returns a copy of this object.</p></td></tr><tr data-version-added="1"><td><code translate="no" dir="ltr">boolean</code></td><td width="100%"><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/Object#equals(java.lang.Object)">equals</a>(<a href="https://developer.android.com/reference/java/lang/Object">Object</a> obj)</code><p>Indicates whether some other object is "equal to" this one.</p></td></tr><tr data-version-added="1"><td><code translate="no" dir="ltr">void</code></td><td width="100%"><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/Object#finalize()">finalize</a>()</code><p>Called by the garbage collector on an object when garbage collection determines that there are no more references to the object.</p></td></tr><tr data-version-added="1"><td><code translate="no" dir="ltr">final <a href="https://developer.android.com/reference/java/lang/Class">Class</a>&lt;?&gt;</code></td><td width="100%"><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/Object#getClass()">getClass</a>()</code><p>Returns the runtime class of this <code translate="no" dir="ltr">Object</code>.</p></td></tr><tr data-version-added="1"><td><code translate="no" dir="ltr">int</code></td><td width="100%"><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/Object#hashCode()">hashCode</a>()</code><p>Returns a hash code value for the object.</p></td></tr><tr data-version-added="1"><td><code translate="no" dir="ltr">final void</code></td><td width="100%"><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/Object#notify()">notify</a>()</code><p>Wakes up a single thread that is waiting on this object's monitor.</p></td></tr><tr data-version-added="1"><td><code translate="no" dir="ltr">final void</code></td><td width="100%"><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/Object#notifyAll()">notifyAll</a>()</code><p>Wakes up all threads that are waiting on this object's monitor.</p></td></tr><tr data-version-added="1"><td><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/String">String</a></code></td><td width="100%"><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/Object#toString()">toString</a>()</code><p>Returns a string representation of the object.</p></td></tr><tr data-version-added="1"><td><code translate="no" dir="ltr">final void</code></td><td width="100%"><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/Object#wait(long,%20int)">wait</a>(long timeoutMillis, int nanos)</code><p>Causes the current thread to wait until it is awakened, typically by being <em>notified</em> or <em>interrupted</em>, or until a certain amount of real time has elapsed.</p></td></tr><tr data-version-added="1"><td><code translate="no" dir="ltr">final void</code></td><td width="100%"><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/Object#wait(long)">wait</a>(long timeoutMillis)</code><p>Causes the current thread to wait until it is awakened, typically by being <em>notified</em> or <em>interrupted</em>, or until a certain amount of real time has elapsed.</p></td></tr><tr data-version-added="1"><td><code translate="no" dir="ltr">final void</code></td><td width="100%"><code translate="no" dir="ltr"><a href="https://developer.android.com/reference/java/lang/Object#wait()">wait</a>()</code><p>Causes the current thread to wait until it is awakened, typically by being <em>notified</em> or <em>interrupted</em>.</p></td></tr></tbody></table>

 |

## Constants

### ANIMATION\_DURATION

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int ANIMATION\_DURATION

Metric identifier for animation callback duration.

Represents the number of nanoseconds elapsed issuing animation callbacks.

Constant Value: 2 (0x00000002)

### COMMAND\_ISSUE\_DURATION

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int COMMAND\_ISSUE\_DURATION

Metric identifier for command issue duration.

Represents the number of nanoseconds elapsed issuing draw commands to the GPU.

Constant Value: 6 (0x00000006)

### DEADLINE

Added in [API level 31](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int DEADLINE

Metric identifier for the total duration that was available to the app to produce a frame.

Represents the total time in nanoseconds the system allocated for the app to produce its frame. If FrameMetrics.TOTAL\_DURATION < FrameMetrics.DEADLINE, the app hit its intended deadline and there was no jank visible to the user.

Constant Value: 13 (0x0000000d)

### DRAW\_DURATION

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int DRAW\_DURATION

Metric identifier for draw duration.

Represents the number of nanoseconds elapsed computing DisplayLists for transformations applied to the view hierarchy.

Constant Value: 4 (0x00000004)

### FIRST\_DRAW\_FRAME

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int FIRST\_DRAW\_FRAME

Metric identifier for a boolean value determining whether this frame was the first to draw in a new Window layout.

`[getMetric(int)](https://developer.android.com/reference/android/view/FrameMetrics#getMetric\(int\))` will return 0 for false, 1 for true.

First draw frames are expected to be slow and should usually be exempt from display jank calculations as they do not cause skips in animations and are usually hidden by window animations or other tricks.

Constant Value: 9 (0x00000009)

### FRAME\_TIMELINE\_VSYNC\_ID

Added in [API level 36](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int FRAME\_TIMELINE\_VSYNC\_ID

Metric identifier for the frame's VSync identifier.

The id that corresponds to the chosen frame timeline, used to correlate a frame produced by HWUI with the timeline data from the compositor.

Constant Value: 14 (0x0000000e)

### GPU\_DURATION

Added in [API level 31](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int GPU\_DURATION

Metric identifier for GPU duration.

Represents the total time in nanoseconds this frame took to complete on the GPU.

Constant Value: 12 (0x0000000c)

### INPUT\_HANDLING\_DURATION

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int INPUT\_HANDLING\_DURATION

Metric identifier for input handling duration.

Represents the number of nanoseconds elapsed issuing input handling callbacks.

Constant Value: 1 (0x00000001)

### INTENDED\_VSYNC\_TIMESTAMP

Added in [API level 26](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int INTENDED\_VSYNC\_TIMESTAMP

Metric identifier for the timestamp of the intended vsync for this frame.

The intended start point for the frame. If this value is different from `[VSYNC_TIMESTAMP](https://developer.android.com/reference/android/view/FrameMetrics#VSYNC_TIMESTAMP)`, there was work occurring on the UI thread that prevented it from responding to the vsync signal in a timely fashion.

Constant Value: 10 (0x0000000a)

### LAYOUT\_MEASURE\_DURATION

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int LAYOUT\_MEASURE\_DURATION

Metric identifier for layout/measure duration.

Represents the number of nanoseconds elapsed measuring and laying out the invalidated pieces of the view hierarchy.

Constant Value: 3 (0x00000003)

### SWAP\_BUFFERS\_DURATION

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int SWAP\_BUFFERS\_DURATION

Metric identifier for swap buffers duration.

Represents the number of nanoseconds elapsed issuing the frame buffer for this frame to the display subsystem.

Constant Value: 7 (0x00000007)

### SYNC\_DURATION

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int SYNC\_DURATION

Metric identifier for sync duration.

Represents the number of nanoseconds elapsed synchronizing the computed display lists with the render thread.

Constant Value: 5 (0x00000005)

### TOTAL\_DURATION

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int TOTAL\_DURATION

Metric identifier for total frame duration.

Represents the total time in nanoseconds this frame took to render and be issued to the display subsystem.

The total duration is the difference in time between when the frame began and when it ended. This value may not be exactly equal to the sum of the values of all other time-valued metric identifiers because some stages may happen concurrently.

Constant Value: 8 (0x00000008)

### UNKNOWN\_DELAY\_DURATION

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int UNKNOWN\_DELAY\_DURATION

Metric identifier for unknown delay.

Represents the number of nanoseconds elapsed waiting for the UI thread to become responsive and process the frame. This should be 0 most of the time.

Constant Value: 0 (0x00000000)

### VSYNC\_TIMESTAMP

Added in [API level 26](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public static final int VSYNC\_TIMESTAMP

Metric identifier for the timestamp of the actual vsync for this frame.

The time value that was used in all the vsync listeners and drawing for the frame (Choreographer frame callbacks, animations, `[View.getDrawingTime()](https://developer.android.com/reference/android/view/View#getDrawingTime\(\))`, etc.)

Constant Value: 11 (0x0000000b)

## Public constructors

### FrameMetrics

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public FrameMetrics ([FrameMetrics](https://developer.android.com/reference/android/view/FrameMetrics) other)

Constructs a FrameMetrics object as a copy.

Use this method to copy out metrics reported by `[Window.OnFrameMetricsAvailableListener.onFrameMetricsAvailable(Window,FrameMetrics,int)](https://developer.android.com/reference/android/view/Window.OnFrameMetricsAvailableListener#onFrameMetricsAvailable\(android.view.Window,%20android.view.FrameMetrics,%20int\))`

| Parameters |
| --- |
| `other` | `FrameMetrics`: the FrameMetrics object to copy.
 |

## Public methods

### getMetric

Added in [API level 24](https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels)

public long getMetric (int id)

Retrieves the value associated with Metric identifier `id` for this frame.

Boolean metrics are represented in \[0,1\], with 0 corresponding to false, and 1 corresponding to true.

| Parameters |
| --- |
| `id` | `int`: the metric to retrieve.
Value is one of the following:
-   `[UNKNOWN_DELAY_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#UNKNOWN_DELAY_DURATION)`
-   `[INPUT_HANDLING_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#INPUT_HANDLING_DURATION)`
-   `[ANIMATION_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#ANIMATION_DURATION)`
-   `[LAYOUT_MEASURE_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#LAYOUT_MEASURE_DURATION)`
-   `[DRAW_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#DRAW_DURATION)`
-   `[SYNC_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#SYNC_DURATION)`
-   `[COMMAND_ISSUE_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#COMMAND_ISSUE_DURATION)`
-   `[SWAP_BUFFERS_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#SWAP_BUFFERS_DURATION)`
-   `[TOTAL_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#TOTAL_DURATION)`
-   `[FIRST_DRAW_FRAME](https://developer.android.com/reference/android/view/FrameMetrics#FIRST_DRAW_FRAME)`
-   `[INTENDED_VSYNC_TIMESTAMP](https://developer.android.com/reference/android/view/FrameMetrics#INTENDED_VSYNC_TIMESTAMP)`
-   `[VSYNC_TIMESTAMP](https://developer.android.com/reference/android/view/FrameMetrics#VSYNC_TIMESTAMP)`
-   `[GPU_DURATION](https://developer.android.com/reference/android/view/FrameMetrics#GPU_DURATION)`
-   `[DEADLINE](https://developer.android.com/reference/android/view/FrameMetrics#DEADLINE)`

 |

| Returns |
| --- |
| `long` | the value of the metric or -1 if it is not available.
 |

该内容对您有帮助吗？
