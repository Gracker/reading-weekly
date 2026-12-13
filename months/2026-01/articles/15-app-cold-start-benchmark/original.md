# 性能优化提效：App冷启动优化测试干货分享（一）

> 篇首总结：介绍用 logcat、am start -W 与高速摄像测量冷启动，并提供批量启动、重复采样和统计耗时的脚本及配置示例。

来源：https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg%3D%3D&mid=2247493306&idx=1&sn=46cab1550029a92ad4df67270aab7a64

---

## 背景：

大家做公司的性能优化部分工作时候，有一个非常关键的指标那就是和竞品对比系统各个app的冷启动优化时间，特别是针对一些主流的第三方App，因为他们Apk一般都是同一个，所以参考各个第三方app的冷启动时间，确实可以反映出手机的一个性能如何，一般情况下冷启动时间越短肯定就是性能越好。![](images/01.png)

原图转写：Startup Types；Hot、Warm、Cold；Process Init、Activity.onCreate、Activity.onStart。Cold 的横线覆盖三个阶段，Warm 覆盖后两个阶段，Hot 仅覆盖 Activity.onStart。图内未列 onResume 等后续回调。水印：公众号·千里马学框架。


## 冷启动时间测试方法：

**方法一：**   

直接冷启动看logcat中的输出时间 这里在App进行冷启动过程中会

    adb logcat -c;#清理日志
    adb shell killall  com.android.settings;#杀死App确保冷启动
    adb shell am start -n com.android.settings/.Settings;#启动app
    adb logcat | grep Displayed
    Starting: Intent { cmp=com.android.settings/.Settings }
    01-06 11:27:46.151   496   514 I ActivityTaskManager: Displayed com.android.settings/.Settings for user 0: +1s402ms

**方法二：**   

使用am start -W方法看输出

adb shell am start -n com.android.settings/.Settings -W

解释一下：

-W参数：列出启动过程中统计到的具体数据；

测试结果如下：

    adb shell killall  com.android.settings;#进行杀进程确保冷启动
    adb shell am start -n com.android.settings/.Settings -W
    Starting: Intent { cmp=com.android.settings/.Settings }
    Status: ok
    LaunchState: COLD
    Activity: com.android.settings/.homepage.SettingsHomepageActivity
    TotalTime: 1056
    WaitTime: 1125
    Complete

LaunchState表示冷、热、温启动；

TotalTime表示新应用启动的耗时，包括新进程的启动和Activity的启动耗时（包括创建进程 + Application初始化 + Activity初始化到界面显示的时间），但不包括前一个应用Activity pause的耗时；

WaitTime就是总的耗时，包括前一个应用Activity pause的时间和新应用启动的时间；因此，WaitTime比TotalTime稍大；

开发者一般只要关心TotalTime即可，这个时间才是自己应用真正启动的耗时。上面App冷启动耗时是1056ms。

**方法三：**   

这种方式是需要测试人员使用高速摄像机进行拍摄，整个过程需要人工进行。

大概就是针对手机上的App在桌面进行手动点击，到App完全展示画面，整个过程都有录像或者高速摄像机照片。冷启动时间就是人工观看点击时间点到画面完全展示时间点。![](images/02.png)

原图转写：Perfetto如何查看最准确的冷启动时间；公司测试人员冷启动方法；高速摄像机；手机；计算是从手指点击桌面图标开始计算到显示app第一帧画面之间的时间差。水印：公众号·千里马学框架。
对于我们开发人员来说，最常用的肯定是方法1，2，不太可能每次优化都用摄像机来拍摄的。但是对于方法1，2每次可以输入adb命令进测试，得到优化结果。 但是对于频繁修改验证，或者冷启动测试可能需要多次测试取出平均值来说每次手动进手动adb输入命令验证肯定是不现实的，方法过于低效。

那么有什么方法可以更加智能化测试这些冷启动时间及比较方便对比优化前后的成绩差异么？ 其实这个肯定是可以有的，方法大家应该也都可以想到，可以借助脚本进行测试，脚本进行测试结果报告对比分析等。

下面马哥分享相关的冷启动测试脚本，方便大家进行自动化冷启动相关的测试

## 分享干货脚本测试冷启动

（注意脚本大部分来自AI编写，进行了一些局部修改，所以AI在脚本编写方面比人工还是快很多） 先看看脚本的使用：

先看看使用帮助

    test@test:~/demos$ ./app_launch_benchmark.sh -help
    未知参数: -help
    App启动时间测试工具 v2.0

    用法: ./app_launch_benchmark.sh [选项]

    选项:
      -c, --config FILE     指定配置文件 (默认: app_config.cfg)
      -n, --iterations N    指定测试次数 (默认: 3)
      -t, --template        创建配置文件模板
      -T, --test            测试命令格式
      -h, --help            显示帮助信息

    示例:
      ./app_launch_benchmark.sh                     # 使用默认配置测试
      ./app_launch_benchmark.sh -c my_apps.cfg -n 5 # 自定义配置，测试5次
      ./app_launch_benchmark.sh -T                  # 测试命令格式

    报告文件:
      测试完成后会生成: launch_report_YYYYMMDD_HHMMSS.txt

这里可以看出大家也可以进行配置一些变量 看看配置文件app_config.cfg

    test@test:~/demos$ cat app_config.cfg 
    # App启动时间测试配置文件
    # 格式：包名|Activity类名|显示名称|启动类型|备注

    # 系统应用 - 冷启动测试，自己进行编写配置
    com.android.settings|com.android.settings.Settings|系统设置|cold|冷启动测试
    com.android.dialer|com.android.dialer.main.impl.MainActivity|拨号器|cold|冷启动测试

    # 第三方应用
    # com.tencent.mm|com.tencent.mm.ui.LauncherUI|微信|cold|社交应用冷启动
    # com.taobao.taobao|com.taobao.tao.homepage.MainActivity3|淘宝|warm|电商应用温启动

    # 测试参数
    WAIT_TIME=3
    COLD_WAIT_TIME=5
    FORCE_STOP=true
    CLEAR_DATA=false
    TEST_MODE=all

使用脚本进行测试：![](images/03.png)

原图转写：

```text
test@test:~/demos$ ./app_launch_benchmark.sh -c app_config.cfg -n 1
APP启动时间测试工具 v2.0
检查ADB连接...
ADB连接正常
加载了 2 个应用
测试次数: 3
等待时间: 3秒
开始测试...
总共 2 个应用，每个测试 3 次
[1/2] 测试应用: 系统设置|cold|冷启动测试
包名: com.android.settings
Activity: com.android.settings.Settings
第 1/3 次测试... 耗时: 1106ms
第 2/3 次测试... 耗时: 969ms
第 3/3 次测试... 耗时: 1066ms
统计结果:
成功次数: 3/3
平均时间: 1047ms
最短时间: 969ms
最长时间: 1106ms
标准差: 57ms
评价: 一般
[2/2] 测试应用: 拨号器|cold|冷启动测试
包名: com.android.dialer
Activity: com.android.dialer.main.impl.MainActivity
第 1/3 次测试... 耗时: 990ms
第 2/3 次测试... 耗时: 1012ms
第 3/3 次测试... 耗时: 894ms
统计结果:
成功次数: 3/3
平均时间: 965ms
最短时间: 894ms
最长时间: 1012ms
标准差: 51ms
评价: 良好
```

原图说明：截图命令参数为 `-n 1`，但输出显示测试 3 次，差异按原图保留，未改写作者示例。


上面就会展示出测试App冷启动优化的每次成绩，而且还会取出平均值，评估App冷启动的快慢。

app_launch_benchmark.sh 脚本源码如下：

    #!/bin/bash
    # 文件名：app_launch_benchmark.sh
    # 描述：安卓App启动时间测试工具

    # ============================================
    # 配置部分
    # ============================================
    DEFAULT_CONFIG="app_config.cfg"
    DEFAULT_ITERATIONS=3
    TIMESTAMP=$(date +%Y%m%d_%H%M%S)
    REPORT_FILE="launch_report_${TIMESTAMP}.txt"

    # ============================================
    # 颜色定义
    # ============================================
    RED='\033[0;31m'
    GREEN='\033[0;32m'
    YELLOW='\033[1;33m'
    BLUE='\033[0;34m'
    CYAN='\033[0;36m'
    PURPLE='\033[0;35m'
    NC='\033[0m'

    # ============================================
    # 工具函数
    # ============================================

    print_msg() {
        local msg="$1"
        local color="$2"
        echo -e "${color}${msg}${NC}"
        # 同时写入报告文件（去掉颜色代码）
        echo -e "$msg" | sed 's/\x1b\[[0-9;]*m//g' >> "$REPORT_FILE"
    }

    print_to_report() {
        echo "$1" >> "$REPORT_FILE"
    }

    print_to_both() {
        local msg="$1"
        local color="$2"
        echo -e "${color}${msg}${NC}"
        echo "$msg" >> "$REPORT_FILE"
    }

    # ============================================
    # 核心函数
    # ============================================

    init_report() {
        # 清空并初始化报告文件
        echo "==========================================" > "$REPORT_FILE"
        echo "          APP启动时间测试报告" >> "$REPORT_FILE"
        echo "==========================================" >> "$REPORT_FILE"
        echo "生成时间: $(date '+%Y-%m-%d %H:%M:%S')" >> "$REPORT_FILE"
        echo "配置文件: $CONFIG_FILE" >> "$REPORT_FILE"
        echo "测试次数: $ITERATIONS" >> "$REPORT_FILE"
        echo "设备信息: $(adb shell getprop ro.product.model 2>/dev/null || echo '未知')" >> "$REPORT_FILE"
        echo "" >> "$REPORT_FILE"
        echo "测试详情" >> "$REPORT_FILE"
        echo "--------" >> "$REPORT_FILE"
        echo "" >> "$REPORT_FILE"
    }

    check_adb() {
        print_msg "检查ADB连接..." "$BLUE"
        
        if ! adb devices | grep -q "device$"; then
            print_msg "错误：未找到已连接的Android设备" "$RED"
            exit 1
        fi
        
        print_msg "✓ ADB连接正常" "$GREEN"
    }

    create_config_template() {
        cat > app_config_template.cfg << 'EOF'
    # App启动时间测试配置文件
    # 格式：包名|Activity类名|显示名称

    # 系统应用
    com.android.deskclock|com.android.deskclock.DeskClock|时钟
    com.android.settings|com.android.settings.Settings|系统设置
    com.android.dialer|com.android.dialer.main.impl.MainActivity|拨号器

    # 第三方应用示例
    # com.tencent.mm|com.tencent.mm.ui.LauncherUI|微信
    # com.taobao.taobao|com.taobao.tao.homepage.MainActivity3|淘宝

    # 测试参数
    ITERATIONS=3
    WAIT_TIME=2
    EOF
        print_msg "配置文件模板已创建：app_config_template.cfg" "$GREEN"
    }

    parse_config() {
        local config_file=$1
        
        if [[ ! -f "$config_file" ]]; then
            print_msg "错误：配置文件不存在: $config_file" "$RED"
            exit 1
        fi
        
        APPS=()
        ITERATIONS=$DEFAULT_ITERATIONS
        WAIT_TIME=2
        
        # 读取参数
        while IFS='=' read -r key value; do
            key=$(echo "$key" | xargs)
            value=$(echo "$value" | xargs)
            
            case $key in
                ITERATIONS)
                    if [[ "$value" =~ ^[0-9]+$ ]] && [[ "$value" -gt 0 ]]; then
                        ITERATIONS=$value
                    fi
                    ;;
                WAIT_TIME)
                    if [[ "$value" =~ ^[0-9]+$ ]] && [[ "$value" -gt 0 ]]; then
                        WAIT_TIME=$value
                    fi
                    ;;
            esac
        done < "$config_file"
        
        # 读取App配置
        while IFS='|' read -r package activity name; do
            package=$(echo "$package" | xargs)
            activity=$(echo "$activity" | xargs)
            name=$(echo "$name" | xargs)
            
            [[ -z "$package" ]] && continue
            [[ "$package" == \#* ]] && continue
            [[ -z "$activity" ]] && continue
            [[ -z "$name" ]] && name="$package"
            
            APPS+=("$package|$activity|$name")
        done < <(grep -v -E "^(#|$|ITERATIONS|WAIT_TIME)" "$config_file")
        
        if [[ ${#APPS[@]} -eq 0 ]]; then
            print_msg "错误：配置文件中未找到有效的App配置" "$RED"
            exit 1
        fi
        
        print_msg "✓ 加载了 ${#APPS[@]} 个应用" "$GREEN"
        print_msg "测试次数: $ITERATIONS" "$CYAN"
        print_msg "等待时间: ${WAIT_TIME}秒" "$CYAN"
        
        # 记录到报告
        print_to_report "应用数量: ${#APPS[@]}"
        print_to_report "测试次数: $ITERATIONS"
        print_to_report "等待时间: ${WAIT_TIME}秒"
        print_to_report ""
    }

    stop_app() {
        local package=$1
        adb shell am force-stop "$package" > /dev/null 2>&1
        sleep 0.5
    }

    launch_and_measure() {
        local package=$1
        local activity=$2
        
        # 停止应用确保冷启动
        stop_app "$package"
        
        # 执行启动命令
        local output
        output=$(adb shell am start -n "$package/$activity" -W 2>&1)
        
        # 调试：输出原始结果
        # echo "DEBUG: $output"
        
        # 解析时间
        local total_time=0
        
        # 尝试多种方式提取TotalTime
        if echo "$output" | grep -q "TotalTime:"; then
            total_time=$(echo "$output" | grep "TotalTime:" | awk '{print $2}' | tr -d '\r')
        elif echo "$output" | grep -q "TotalTime"; then
            total_time=$(echo "$output" | tr ' ' '\n' | grep -A1 "TotalTime" | tail -1 | tr -d '\r')
        fi
        
        # 验证是否为数字
        if ! [[ "$total_time" =~ ^[0-9]+$ ]]; then
            total_time=0
        fi
        
        echo "$total_time"
    }

    test_single_app() {
        local package=$1
        local activity=$2
        local name=$3
        local app_num=$4
        local total_apps=$5
        
        print_to_both "" ""
        print_to_both "========================================" "$PURPLE"
        print_to_both "[$app_num/$total_apps] 测试应用: $name" "$YELLOW"
        print_to_both "包名: $package" "$CYAN"
        print_to_both "Activity: $activity" "$CYAN"
        print_to_both "----------------------------------------" "$PURPLE"
        
        local times=()
        local success_count=0
        
        for ((i=1; i<=ITERATIONS; i++)); do
            print_msg "  第 $i/$ITERATIONS 次测试..." "$BLUE"
            print_to_report "  第 $i 次测试:"
            
            local launch_time=$(launch_and_measure "$package" "$activity")
            
            if [[ "$launch_time" -gt 0 ]]; then
                times+=("$launch_time")
                success_count=$((success_count + 1))
                
                # 显示结果
                local status_msg="    耗时: ${launch_time}ms"
                if [[ "$launch_time" -lt 500 ]]; then
                    print_msg "${status_msg} 🚀" "$GREEN"
                elif [[ "$launch_time" -lt 1000 ]]; then
                    print_msg "${status_msg} ⚡" "$GREEN"
                elif [[ "$launch_time" -lt 2000 ]]; then
                    print_msg "${status_msg}" "$YELLOW"
                else
                    print_msg "${status_msg} 🐌" "$RED"
                fi
                
                # 记录到报告
                print_to_report "    结果: ${launch_time}ms"
            else
                print_msg "    ✗ 启动失败" "$RED"
                print_to_report "    结果: 启动失败"
            fi
            
            # 返回桌面，等待下一次测试
            adb shell input keyevent KEYCODE_HOME
            sleep "$WAIT_TIME"
        done
        
        # 显示和记录统计结果
        if [[ ${#times[@]} -gt 0 ]]; then
            calculate_and_record_stats "$name" times[@]
        else
            print_msg "  ✗ 所有测试均失败" "$RED"
            print_to_report "  统计结果: 所有测试均失败"
        fi
        
        print_to_both "========================================" "$PURPLE"
        print_to_both "" ""
    }

    calculate_and_record_stats() {
        local name=$1
        local times_array=("${!2}")
        
        local sum=0
        local count=${#times_array[@]}
        local min=999999
        local max=0
        
        for time in "${times_array[@]}"; do
            sum=$((sum + time))
            if [[ $time -lt $min ]]; then min=$time; fi
            if [[ $time -gt $max ]]; then max=$time; fi
        done
        
        local avg=$((sum / count))
        
        # 计算标准差
        local variance_sum=0
        for time in "${times_array[@]}"; do
            local diff=$((time - avg))
            variance_sum=$((variance_sum + diff * diff))
        done
        local std_dev=$(echo "scale=0; sqrt($variance_sum / $count)" | bc 2>/dev/null || echo 0)
        
        # 显示统计结果
        print_msg "  📊 统计结果:" "$CYAN"
        print_msg "    成功次数: $count/$ITERATIONS" "$CYAN"
        print_msg "    平均时间: ${avg}ms" "$CYAN"
        print_msg "    最短时间: ${min}ms" "$CYAN"
        print_msg "    最长时间: ${max}ms" "$CYAN"
        
        if [[ "$std_dev" -gt 0 ]]; then
            print_msg "    标准差: ${std_dev}ms" "$CYAN"
        fi
        
        # 评价
        local evaluation=""
        if [[ $avg -lt 300 ]]; then
            evaluation="🚀 极快"
        elif [[ $avg -lt 600 ]]; then
            evaluation="⚡ 快速"
        elif [[ $avg -lt 1000 ]]; then
            evaluation="✅ 良好"
        elif [[ $avg -lt 2000 ]]; then
            evaluation="⚠️ 一般"
        else
            evaluation="🐌 较慢"
        fi
        print_msg "    评价: $evaluation" "$GREEN"
        
        # 记录到报告
        print_to_report "  统计结果:"
        print_to_report "    成功次数: $count/$ITERATIONS"
        print_to_report "    平均时间: ${avg}ms"
        print_to_report "    最短时间: ${min}ms"
        print_to_report "    最长时间: ${max}ms"
        if [[ "$std_dev" -gt 0 ]]; then
            print_to_report "    标准差: ${std_dev}ms"
        fi
        print_to_report "    评价: $evaluation"
    }

    generate_summary() {
        print_to_both "" ""
        print_to_both "========================================" "$PURPLE"
        print_to_both "              测试总结" "$YELLOW"
        print_to_both "========================================" "$PURPLE"
        
        # 这里可以添加总结逻辑
        print_to_both "测试完成时间: $(date '+%Y-%m-%d %H:%M:%S')" "$CYAN"
        print_to_both "报告文件: $REPORT_FILE" "$GREEN"
        
        print_to_both "" ""
        print_to_both "提示: 查看详细结果请打开报告文件:" "$BLUE"
        print_to_both "  cat $REPORT_FILE" "$CYAN"
        print_to_both "  或" "$BLUE"
        print_to_both "  less $REPORT_FILE" "$CYAN"
    }

    run_all_tests() {
        print_msg "开始测试..." "$YELLOW"
        print_msg "总共 ${#APPS[@]} 个应用，每个测试 $ITERATIONS 次" "$BLUE"
        echo ""
        
        # 初始化报告
        init_report
        
        local app_index=1
        local total_apps=${#APPS[@]}
        
        for app_info in "${APPS[@]}"; do
            IFS='|' read -r package activity name <<< "$app_info"
            
            # 测试单个应用
            test_single_app "$package" "$activity" "$name" "$app_index" "$total_apps"
            
            app_index=$((app_index + 1))
        done
        
        # 生成总结
        generate_summary
        
        print_msg "" ""
        print_msg "✓ 测试完成！" "$GREEN"
        print_msg "详细报告已保存到: $REPORT_FILE" "$CYAN"
        
        # 显示报告最后几行
        echo ""
        print_msg "报告最后几行内容:" "$YELLOW"
        tail -10 "$REPORT_FILE" | while read line; do
            echo "  $line"
        done
    }

    test_command_format() {
        print_msg "测试命令格式..." "$CYAN"
        
        local test_package="com.android.deskclock"
        local test_activity="com.android.deskclock.DeskClock"
        
        print_msg "执行命令: adb shell am start -n $test_package/$test_activity -W" "$BLUE"
        
        local output
        output=$(adb shell am start -n "$test_package/$test_activity" -W 2>&1)
        
        echo "命令输出:"
        echo "$output"
        echo ""
        
        local total_time=$(echo "$output" | grep "TotalTime" | awk '{print $2}' 2>/dev/null)
        if [[ -n "$total_time" ]] && [[ "$total_time" =~ ^[0-9]+$ ]]; then
            print_msg "✓ 命令执行成功，获取到时间: ${total_time}ms" "$GREEN"
            return 0
        else
            print_msg "✗ 命令执行失败或格式不正确" "$RED"
            echo "建议:"
            echo "1. 检查包名和Activity是否正确"
            echo "2. 手动执行命令测试: adb shell am start -n com.android.deskclock/com.android.deskclock.DeskClock -W"
            return 1
        fi
    }

    # ============================================
    # 主程序
    # ============================================

    show_help() {
        cat << EOF
    App启动时间测试工具作者：AI+（千里马wx号：androidframework007） v2.0

    用法: $0 [选项]

    选项:
      -c, --config FILE     指定配置文件 (默认: app_config.cfg)
      -n, --iterations N    指定测试次数 (默认: 3)
      -t, --template        创建配置文件模板
      -T, --test            测试命令格式
      -h, --help            显示帮助信息

    示例:
      $0                     # 使用默认配置测试
      $0 -c my_apps.cfg -n 5 # 自定义配置，测试5次
      $0 -T                  # 测试命令格式

    报告文件:
      测试完成后会生成: launch_report_YYYYMMDD_HHMMSS.txt
    EOF
    }

    # 参数解析
    CONFIG_FILE="$DEFAULT_CONFIG"
    ITERATIONS="$DEFAULT_ITERATIONS"
    TEST_CMD=false

    while [[ $# -gt 0 ]]; do
        case $1 in
            -c|--config)
                CONFIG_FILE="$2"
                shift 2
                ;;
            -n|--iterations)
                if [[ "$2" =~ ^[0-9]+$ ]] && [[ "$2" -gt 0 ]]; then
                    ITERATIONS="$2"
                fi
                shift 2
                ;;
            -t|--template)
                create_config_template
                exit 0
                ;;
            -T|--test)
                TEST_CMD=true
                shift
                ;;
            -h|--help)
                show_help
                exit 0
                ;;
            *)
                print_msg "未知参数: $1" "$RED"
                show_help
                exit 1
                ;;
        esac
    done

    # 主函数
    main() {
        echo ""
        print_msg "========================================" "$PURPLE"
        print_msg "      APP启动时间测试工具 v2.0" "$YELLOW"
        print_msg "========================================" "$PURPLE"
        echo ""
        
        # 检查ADB
        check_adb
        
        if [[ "$TEST_CMD" == true ]]; then
            test_command_format
            exit 0
        fi
        
        # 解析配置
        parse_config "$CONFIG_FILE"
        
        # 运行测试
        run_all_tests
    }

    # 运行主函数
    main


其他framework实战技术车机手机开发课程资料：


[Android Framework开发rom实战合集课表/车载车机手机高级系统开发工程必会技能](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247484186&idx=1&sn=328a6efaf16b78b1029b3595be03268b&scene=21#wechat_redirect)

课程优惠购买成为vip学员，积极讨论各种行业难点痛点疑难问题，请联系马哥微信

![](images/04.webp)

原图说明：带公开水印「千里马学框架」的推广二维码，无正文表格。二维码编码内容未解码，不将其当成已核验的原文链接。


![](images/05.webp)

原图转写：Android Framework入门到精通系列课程-千里马。基础专题合集：入门专题、实战专题、跨进程通讯专题、Input专题。进阶专题合集：WMS/AMS深入开发专题、车载多屏互动实战专题、分屏pip自由窗口专题、Hal+Perfetto+SurfaceFlinger专题。新课专题：车载手机互联高性能投屏专题、WMS新特性ShellTransition专题。右侧：上到下依次变难。公开广告联系文字：马哥本人微信号：androidframework007。水印：千里马学框架。


[开学第一课：安卓音频框架Audio子系统实战专题--首发优惠活动](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247491623&idx=1&sn=02024a0adb7cec35f176dd6c70dd44f8&scene=21#wechat_redirect)


