# Android 现代架构不需要事件总线

> EventBus 解决了当年的问题，但它带来的问题比解决的更多。本文用真实场景告诉你，现代 Android 架构已经不需要它了。

------------------------------------------------------------------------

## 前言

EventBus、Otto，这些曾经风靡 Android 社区的事件总线框架确实在某个时代解决了组件间通信的难题。但随着 Kotlin 协程、Flow、ViewModel 的成熟，事件总线的种种弊端越来越难以忽视：

**事件总线的问题：**

-   **隐式依赖**：订阅/发布关系散落各处，调用链根本无法追踪
-   **内存泄漏**：忘记 `unregister` 是家常便饭
-   **生命周期不感知**：在错误的时机收到事件，轻则界面异常，重则直接崩溃
-   **无类型安全**：早期版本依赖反射，IDE 无法静态检查，重构是噩梦

**本地广播也该退场：**

很多项目不用 EventBus，转而用 `LocalBroadcastManager` 做应用内通信，这同样是错误的：

-   `LocalBroadcastManager` 已在 **AndroidX 1.1.0 被官方废弃**
-   Intent 靠字符串 key 传数据，改个字段名编译不报错，运行直接 NPE
-   广播本为**跨进程/跨应用**设计，用于应用内是职责错位
-   无法与 ViewModel、生命周期自然集成

本文通过**真实业务场景 + 完整代码**，覆盖所有事件总线的使用场景，逐一给出现代替代方案。

------------------------------------------------------------------------

## 一、先看看我们要解决哪些场景

| 场景                           | 旧方案                                        |
|--------------------------------|-----------------------------------------------|
| Fragment 通知 Activity 更新 UI | `EventBus.post(UpdateEvent())`                |
| 列表页通知详情页数据变化       | `EventBus.post(DataChangedEvent())`           |
| 登录成功后刷新多个页面         | `LocalBroadcastManager.sendBroadcast(intent)` |
| Service 通知 UI 层进度更新     | `LocalBroadcastManager.sendBroadcast(intent)` |
| 一次性操作（Toast、导航跳转）  | `EventBus.post(NavEvent())`                   |

接下来逐一替换。

------------------------------------------------------------------------

## 二、UI 状态更新：StateFlow + ViewModel

### 旧方式

    kotlin 代码解读复制代码data class UserInfoUpdatedEvent(val user: User)

    // 发送方
    EventBus.getDefault().post(UserInfoUpdatedEvent(user))

    // 接收方 (Activity/Fragment)
    @Subscribe(threadMode = ThreadMode.MAIN)
    fun onUserInfoUpdated(event: UserInfoUpdatedEvent) {
        binding.tvName.text = event.user.name
    }

    override fun onStart() {
        super.onStart()
        EventBus.getDefault().register(this) // 经常忘记
    }

    override fun onStop() {
        super.onStop()
        EventBus.getDefault().unregister(this) // 经常忘记
    }

### 新方式

    kotlin 代码解读复制代码data class UserUiState(
        val user: User? = null,
        val isLoading: Boolean = false,
        val errorMessage: String? = null
    )

    class UserViewModel : ViewModel() {

        private val _uiState = MutableStateFlow(UserUiState())
        val uiState: StateFlow<UserUiState> = _uiState.asStateFlow()

        fun updateUser(user: User) {
            _uiState.update { it.copy(user = user) }
        }
    }

    class UserFragment : Fragment() {

        private val viewModel: UserViewModel by activityViewModels()

        override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
            super.onViewCreated(view, savedInstanceState)

            viewLifecycleOwner.lifecycleScope.launch {
                // repeatOnLifecycle: 后台自动停止，前台自动恢复，零泄漏
                viewLifecycleOwner.repeatOnLifecycle(Lifecycle.State.STARTED) {
                    viewModel.uiState.collect { state ->
                        state.user?.let { binding.tvName.text = it.name }
                        binding.progressBar.isVisible = state.isLoading
                    }
                }
            }
        }
    }

无需手动注册/注销，状态是**单一数据源**，UI 永远与状态同步。

------------------------------------------------------------------------

## 三、Fragment 间通信：共享 ViewModel

同一 Activity 下多个 Fragment 互相通知，是 EventBus 最高频的使用场景之一。

### 旧方式

    kotlin 代码解读复制代码// FragmentA 通知 FragmentB
    EventBus.getDefault().post(ItemSelectedEvent(itemId))

    @Subscribe(threadMode = ThreadMode.MAIN)
    fun onItemSelected(event: ItemSelectedEvent) {
        loadDetail(event.itemId)
    }

### 新方式

    kotlin 代码解读复制代码class SharedViewModel : ViewModel() {
        private val _selectedItem = MutableStateFlow<Item?>(null)
        val selectedItem: StateFlow<Item?> = _selectedItem.asStateFlow()

        fun selectItem(item: Item) {
            _selectedItem.value = item
        }
    }

    kotlin 代码解读复制代码// FragmentA: 触发
    class ListFragment : Fragment() {
        private val sharedViewModel: SharedViewModel by activityViewModels()

        private fun onItemClicked(item: Item) {
            sharedViewModel.selectItem(item)
        }
    }

    // FragmentB: 响应
    class DetailFragment : Fragment() {
        private val sharedViewModel: SharedViewModel by activityViewModels()

        override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
            super.onViewCreated(view, savedInstanceState)

            viewLifecycleOwner.lifecycleScope.launch {
                viewLifecycleOwner.repeatOnLifecycle(Lifecycle.State.STARTED) {
                    sharedViewModel.selectedItem.collect { item ->
                        item?.let { renderDetail(it) }
                    }
                }
            }
        }
    }

两个 Fragment 通过同一个 `SharedViewModel` 实例通信，依赖关系显式、可测试、无副作用。

------------------------------------------------------------------------

## 四、一次性事件（Toast、导航）：SharedFlow / Channel

`StateFlow` 新订阅者会收到**最新值**，这对持续状态很合适，但对一次性事件（弹 Toast、导航跳转）则不行——页面旋转重建后会重复触发。

### 方案一：SharedFlow

    kotlin 代码解读复制代码sealed class UiEvent {
        data class ShowToast(val message: String) : UiEvent()
        data class NavigateTo(val screen: Screen) : UiEvent()
        object ShowErrorDialog : UiEvent()
    }

    class LoginViewModel : ViewModel() {

        // replay = 0: 新订阅者不会收到历史事件
        private val _events = MutableSharedFlow<UiEvent>()
        val events: SharedFlow<UiEvent> = _events.asSharedFlow()

        fun login(username: String, password: String) {
            viewModelScope.launch {
                val result = repository.login(username, password)
                if (result.isSuccess) {
                    _events.emit(UiEvent.NavigateTo(Screen.Home))
                } else {
                    _events.emit(UiEvent.ShowToast("登录失败，请重试"))
                }
            }
        }
    }

    // Fragment 收集
    viewLifecycleOwner.lifecycleScope.launch {
        viewLifecycleOwner.repeatOnLifecycle(Lifecycle.State.STARTED) {
            viewModel.events.collect { event ->
                when (event) {
                    is UiEvent.ShowToast -> Toast.makeText(context, event.message, Toast.LENGTH_SHORT).show()
                    is UiEvent.NavigateTo -> findNavController().navigate(event.screen.route)
                    is UiEvent.ShowErrorDialog -> showErrorDialog()
                }
            }
        }
    }

## 五、全局状态与跨模块事件：Repository + Flow

**这是最容易被滥用的场景**，也是事件总线和本地广播的重灾区。

### 5.1 接口设计：Flow + suspend，而不是普通函数

很多项目把跨模块的能力抽成接口，但方法设计成了普通函数：

    kotlin 代码解读复制代码//  错误设计：普通函数只返回瞬时值，拿到后就断开，无法感知后续变化
    interface UserRepository {
        fun isLoggedIn(): Boolean // 调用方只能拿到某一刻的快照
        fun getCurrentUser(): User?
        fun getUserId(): String?
    }

这和 EventBus 传状态犯的是同一个错误——**拿到的是瞬时值，而不是响应式数据流**，调用方只能反复主动查询，完全丢失了响应式的优势。

根据语义正确设计接口：

    kotlin 代码解读复制代码interface UserRepository {

        /**
         * 响应式流：观察登录状态。
         * 当用户登录或登出时，所有订阅者会自动收到更新。
         */
        val isLoggedIn: Flow<Boolean>

        /**
         * 响应式流：观察当前用户信息。
         * 如果用户更新了个人资料，UI 会自动刷新。
         */
        val currentUser: Flow<User?>

        /**
         * 响应式流：观察当前用户 ID。
         */
        val userId: Flow<String?>
    }

调用方写法更自然，真正响应式：

    kotlin 代码解读复制代码@HiltViewModel
    class OrderViewModel @Inject constructor(
        private val userService: UserService,
        private val orderRepository: OrderRepository
    ) : ViewModel() {

        // 持续订阅登录状态，自动响应变化，不需要任何事件通知
        val isLoggedIn = userService.authState
            .map { it is AuthState.LoggedIn }
            .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), false)

        fun submitOrder(productId: String) {
            viewModelScope.launch {
                // 需要当前快照时，用 first() 取一次
                val user = userService.currentUser.first() ?: run {
                    navigateToLogin(); return@launch
                }
                orderRepository.createOrder(user.id, productId)
            }
        }
    }

### 5.2 全局状态同步：Repository 作为单一数据源

    kotlin 代码解读复制代码sealed class AuthState {
        object Idle : AuthState()
        data class LoggedIn(val user: User) : AuthState()
        object LoggedOut : AuthState()
    }

    @Singleton
    class AuthRepository @Inject constructor(
        private val dataStore: DataStore<Preferences>,
        private val userApi: UserApi
    ) : UserService {

        // 从 DataStore 派生状态，冷启动后自动恢复
        override val authState: Flow<AuthState> = dataStore.data
            .map { prefs ->
                val token = prefs[TOKEN_KEY]
                val userId = prefs[USER_ID_KEY]
                if (token != null && userId != null) {
                    AuthState.LoggedIn(User(id = userId, token = token))
                } else {
                    AuthState.LoggedOut
                }
            }

        override val currentUser: Flow<User?> = authState
            .map { (it as? AuthState.LoggedIn)?.user }

        override suspend fun login(username: String, password: String): Result<User> {
            return runCatching {
                val user = userApi.login(username, password)
                dataStore.edit { prefs ->
                    prefs[TOKEN_KEY] = user.token
                    prefs[USER_ID_KEY] = user.id
                    // DataStore 写入后 authState 自动发出新值
                    // 所有订阅方同步收到 AuthState.LoggedIn，无需任何广播
                }
                user
            }
        }

        override suspend fun logout() {
            dataStore.edit { it.clear() }
            // 所有订阅方自动收到 AuthState.LoggedOut
        }
    }

    // 任意 ViewModel 注入并订阅，完全独立
    @HiltViewModel
    class HomeViewModel @Inject constructor(userService: UserService) : ViewModel() {
        val authState = userService.authState
            .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), AuthState.Idle)
    }

    @HiltViewModel
    class ProfileViewModel @Inject constructor(userService: UserService) : ViewModel() {
        val authState = userService.authState
            .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), AuthState.Idle)
    }

登录成功后所有页面**自动响应**，退出登录同理。零广播，零事件总线。

### 5.3 跨模块一次性事件：SharedFlow

持续状态用 `StateFlow`，命令型动作信号用 `SharedFlow`：

    kotlin 代码解读复制代码@Singleton
    class CartRepository @Inject constructor() {

        // 持续状态：购物车数量
        private val _cartCount = MutableStateFlow(0)
        val cartCount: StateFlow<Int> = _cartCount.asStateFlow()

        // 一次性事件：加购/移除动作信号
        private val _cartEvents = MutableSharedFlow<CartEvent>()
        val cartEvents: SharedFlow<CartEvent> = _cartEvents.asSharedFlow()

        suspend fun addToCart(productId: String) {
            // ... 网络请求/数据库 ...
            _cartCount.update { it + 1 }
            _cartEvents.emit(CartEvent.ItemAdded(productId))
        }
    }

    sealed class CartEvent {
        data class ItemAdded(val productId: String) : CartEvent()
        data class ItemRemoved(val productId: String) : CartEvent()
    }

    // 首页更新购物车角标
    @HiltViewModel
    class HomeViewModel @Inject constructor(cartRepository: CartRepository) : ViewModel() {
        val cartCount = cartRepository.cartCount
    }

    // 商品页监听加购事件，触发加购动画
    @HiltViewModel
    class ProductViewModel @Inject constructor(
        private val cartRepository: CartRepository
    ) : ViewModel() {

        private val _uiEvent = MutableSharedFlow<UiEvent>()
        val uiEvent: SharedFlow<UiEvent> = _uiEvent.asSharedFlow()

        init {
            viewModelScope.launch {
                cartRepository.cartEvents.collect { event ->
                    if (event is CartEvent.ItemAdded) {
                        _uiEvent.emit(UiEvent.ShowAddCartAnimation)
                    }
                }
            }
        }
    }

### 5.4 Service 与 UI 通信：也不需要广播

    kotlin 代码解读复制代码// 1. Repository 负责真正的下载逻辑 + 暴露进度流
    @Singleton
    class DownloadRepository @Inject constructor() {
        private val _progress = MutableStateFlow(0)
        val progress: StateFlow<Int> = _progress.asStateFlow()

        suspend fun download(url: String) {
            for (i in 0..100 step 20) {
                delay(300) // 替换为实际下载/IO逻辑
                _progress.value = i
            }
        }
    }

    // 2. Service 只负责调度和生命周期，不写具体下载细节
    @AndroidEntryPoint
    class DownloadService : Service() {

        @Inject lateinit var downloadRepository: DownloadRepository
        private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)

        override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
            val url = intent?.getStringExtra("EXTRA_URL") ?: return START_NOT_STICKY
            scope.launch {
                try {
                    downloadRepository.download(url)
                } finally {
                    stopSelf()
                }
            }
            return START_NOT_STICKY
        }

        override fun onDestroy() {
            super.onDestroy()
            scope.cancel()
        }

        override fun onBind(intent: Intent?): IBinder? = null
    }

    // 3. UI 收集 Repository 的进度流
    @AndroidEntryPoint
    class DownloadFragment : Fragment() {

        @Inject lateinit var downloadRepository: DownloadRepository

        override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
            super.onViewCreated(view, savedInstanceState)
            viewLifecycleOwner.lifecycleScope.launch {
                viewLifecycleOwner.repeatOnLifecycle(Lifecycle.State.STARTED) {
                    downloadRepository.progress.collect { value ->
                        binding.progressBar.progress = value
                    }
                }
            }
        }
    }

## 六、完整替代方案对照表

| 场景                     | 旧方案                                | 现代替代方案                               |
|--------------------------|---------------------------------------|--------------------------------------------|
| UI 状态更新              | `EventBus.post(StateEvent)`           | `StateFlow` + `collect`                    |
| Fragment 间通信          | `EventBus.post` / `@Subscribe`        | 共享 `ViewModel`（`activityViewModels()`） |
| 一次性事件（Toast/导航） | `EventBus.post(NavEvent)`             | `SharedFlow` 或 `Channel`                  |
| 全局登录/用户状态        | `LocalBroadcastManager.sendBroadcast` | `Repository` + `StateFlow`                 |
| 跨模块命令型事件         | `LocalBroadcastManager.sendBroadcast` | `Repository` + `SharedFlow`                |
| Service 通知 UI          | `LocalBroadcastManager.sendBroadcast` | `@Inject Repository` + `StateFlow`         |
| 跨模块能力调用           | 直接依赖实现类                        | 接口（`Flow` + `suspend`）+ Hilt 注入      |
| 跨进程/跨应用            | —                                     | 系统 `BroadcastReceiver`（广播的正确用途） |

## 七、迁移建议

### 7.1 渐进式迁移策略：从“物理拆除”到“逻辑重构”

**第一步：禁止新代码引入 EventBus 和 LocalBroadcastManager**，在代码规范或 lint 规则中明确禁止。

**第二步：找出所有存量使用点**

    bash 代码解读复制代码grep -r "EventBus.getDefault()" --include="*.kt" .
    grep -r "LocalBroadcastManager" --include="*.kt" .

**第三步：按场景逐一替换**

-   全局/跨模块状态 → 建立对应 Repository，迁移到 `StateFlow`
-   一次性事件 → 迁移到 `SharedFlow` 或 `Channel`
-   Service 通信 → 改用 `@AndroidEntryPoint` + `@Inject Repository`

**第四步：全部替换后**，移除 EventBus 依赖，删除所有 `@Subscribe` 注解代码。

### 7.2 架构陷阱告警：不要用 Flow/LiveData 强行“手造总线”

这是迁移过程中最容易犯的错误：创建一个全局单例，里面塞满 MutableSharedFlow 来模拟 EventBus。

警告： 如果你发现自己在写 GlobalEventBus.post(MyEvent())，哪怕底层用的是 Kotlin Flow，你依然在制造隐式耦合和不可追踪的代码。

------------------------------------------------------------------------

## 八、延伸：组件化场景

如果项目已经做了**组件化**，上述所有方案完全适用，只需遵守一个额外约定：

**接口、Repository、公共 Model 都定义在 `module_base`，业务模块之间不允许互相依赖。**

     代码解读复制代码 module_order → module_base（依赖 UserService 接口）
     module_user  → module_base（实现 UserService 接口）
     module_order → module_user（禁止！强耦合）

三板斧完全不变，只是把接口和 Repository 的定义位置从「项目内任意位置」收敛到 `module_base` 而已。

## 总结

现代 Android 架构已经完全具备替代事件总线的能力，并且在类型安全、生命周期感知、可测试性上全面胜出：

-   **持续状态** → `StateFlow`
-   **一次性广播事件** → `SharedFlow`
-   **点对点事件** → `Channel`
-   **全局/跨模块状态** → `@Singleton Repository` + `Flow`（接口方法返回 `Flow` 或 `suspend`）
-   **同级 Fragment 通信** → 共享 `ViewModel`
-   **Service ↔ UI** → `@Inject Repository` + `StateFlow`
-   **真正的跨进程/跨应用** → 系统 `BroadcastReceiver`
