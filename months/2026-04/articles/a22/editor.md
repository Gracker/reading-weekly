# 编者说明

## 来源与版本

- 原文为微信公众号「机器之心」2026 年 4 月 17 日发布的 ACL 2026 论文导读。微信原文链接需人机验证无法直接抓取；RSS 存档只有摘要。本包按腾讯新闻（view.inews.qq.com）的同文页面提取全文与六张原图。
- 全文由脚本从网页正文区提取，未改动作者文字。

## AI 辅助范围

- 本篇为中文源，无译文。六张图均为英文信息图，由本书编者借助 AI 读图转写并翻译（见下文）；图中的论文作者名、机构名保留原文。转写中「Left panel」「Layout」一类英文小标题是读图模型标注的位置结构，不是图中文字。
- 篇首总结由本书编者（AI 辅助）撰写。

## 原文说明

- 正文中「性能明显下降 。」「是最主要的错误来源 。」等处标点前有空格，系原文排版，按原样保留。
- 正文称 GPT-4.1 下一步行为预测准确率「仅在 20% 左右」，图 5 表中对应数值为 21.51。
- 文末「作者介绍」中的院校、师生关系等信息为原文所述，未另行核实。

## 图中信息转写

### 图 1（`img_001.webp`）：OPeRA 数据采集与模拟任务总览图

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
## Left panel

**Title:** OPeRA Data Collection via ShoppingFlow Plugin

- **Shopping website illustration**
  - amazon
- **Icons, arranged left to right**
  - Persona
  - Action
  - Rationale
  - Observation
- **Action box**
  - Action:
  - Subscribe
- **Plugin icon**
  - Plugin
- **Upper speech bubble**
  - “What made you decide to click the subscription button?”
- **Lower speech bubble**
  - “I clicked the button because it is cheaper with subscription. ”

**Relationships and directions:**
- A person is shown using a laptop in front of the shopping website.
- A pointer points at **Subscribe** in the action box.
- The upper speech bubble has a tail toward the **Plugin** icon.
- The lower speech bubble has a tail toward the person.
- A large orange arrow points **right**, from the data-collection panel to the simulation-task panel.

## Right panel

**Title:** OPeRA-based User Behavior Simulation Task

**Left input box, top to bottom:**
- Persona
- Actions₍₁:ₜ₋₁₎
- Rationales₍₁:ₜ₋₁₎
- Observations₍₁:ₜ₎

**Center node:**
- LLM

**Right output box:**
- Gen. Rationale₍ₜ₎
- “I want to save money with the subscription discount. ”
- Gen. Action₍ₜ₎
- Type: Click
- Name: Subscribe button
- ...

**Relationships and directions:**
- Input box → **LLM** → output box, with both arrows pointing right.
- Four unlabeled logos appear beneath the LLM monitor.
```

中译：

**左栏：通过 ShoppingFlow 插件采集 OPeRA 数据**
- 购物网站示意：amazon
- 四个图标：Persona（画像）、Action（动作）、Rationale（理由）、Observation（观察）
- 动作框：Action: Subscribe（订阅）
- 插件图标：Plugin
- 上方气泡（插件）：「是什么让你决定点击订阅按钮？」
- 下方气泡（用户）：「我点这个按钮是因为订阅更便宜。」
- 一个大橙色箭头由左栏指向右栏。

**右栏：基于 OPeRA 的用户行为模拟任务**
- 左侧输入框：Persona；Actions₁:ₜ₋₁；Rationales₁:ₜ₋₁；Observations₁:ₜ
- 中间节点：LLM
- 右侧输出框：Gen. Rationaleₜ「我想用订阅折扣省钱。」；Gen. Actionₜ：Type: Click（类型：点击）；Name: Subscribe button（名称：订阅按钮）；…
- 输入框 → LLM → 输出框，箭头向右。

### 图 2（`img_002.webp`）：论文首页标题与作者栏

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
### Text transcription (top to bottom)

**Title**
> OPeRA: A Dataset of Observation, Persona, Rationale, and Action for
> Evaluating LLMs on Human Online Shopping Behavior Simulation

The initial **O** in “Observation,” **Pe** in “Persona,” **R** in “Rationale,” and **A** in “Action” are underlined.

**Authors**
> Ziyi Wang¹, Yuxuan Lu¹, Wenbo Li², Amirali Amini¹,
> Bo Sun¹, Yakov Bart¹, Weimin Lyu³, Jiri Gesi ⁴,
> Tian Wang⁴ Jing Huang⁴, Yu Su⁵, Upol Ehsan¹,
> Malihe Alikhani¹, Toby Jia-Jun Li⁶, Lydia Chilton⁷, Dakuo Wang¹,

**Affiliations**
> ¹Northeastern University, ²University of Southern California, ³Stony Brook University,
> ⁴Independent Researcher, ⁵Ohio State University, ⁶University of Notre Dame, ⁷Columbia University

**Correspondence**
> Correspondence: wang.ziyi19@northeastern.edu, d.wang@northeastern.edu

### Nodes, arrows, and relationships
There are no nodes, boxes, bullet items, or arrows. Superscript numbers associate authors with the numbered affiliations.
```

中译：

标题：OPeRA：一个包含 Observation、Persona、Rationale 与 Action 的数据集，用于评估 LLM 对人类在线购物行为的模拟（Observation 的 O、Persona 的 Pe、Rationale 的 R、Action 的 A 加下划线，构成 OPeRA）。作者与机构为原文所列，通讯邮箱见转写。

### 图 3（`img_003.webp`）：浏览器插件采集架构图

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
## Transcription and spatial grouping

### Left: **Amazon**
A person icon appears at the upper-left of this panel.

Inside the browser screenshot:

- **amazon**
- **.com**
- Search field: **cat food**
- **Shopping Flow**
  - **This is a log of currently being recorded**
  - Remaining small text: **[unclear]**
- **Cart**

Left sidebar:
- **Brands**
  - **Purina Pro Plan**
  - **Blue Buffalo**
  - **Royal Canin**
  - **IAMS**
  - **Fancy Feast**
  - **Meow Mix**
  - **Wellness**
  - **See more**
- **Top Brands**
  - **Top Brands**
- **Deals & Discounts**
  - **All Discounts**
  - **Today's Deals**
- **Price**
  - **$0 – $40+**
  - Slider and **Go** button
  - **Up to $15**
  - **$15 to $25**
  - **$25 to $50**
  - **$50 to $100**
  - **$100 & Above**
- **Customer Review**
  - Star symbols and **& Up**
- **Customer Type**
  - **Cat**
  - **Dog**
  - Remaining text: **[unclear]**

Main results area:
- **Results**
- **Check each product page for other buying options.**
- Four product columns with product images, star ratings, prices, and small descriptive text.
  - First product title begins **Meow Mix Original Choice Dry Cat Food**; remaining text **[unclear]**
  - Second product title begins **Purina Cat Chow Gentle Dry Cat Food**; remaining text **[unclear]**
  - Third product title begins **Purina Friskies**; remaining text **[unclear]**
  - Fourth product title begins **IAMS Proactive Health Adult**; remaining text **[unclear]**
  - Yellow buttons: **Add to cart**
  - Other product details: **[unclear]**

### Upper middle: **Content Script**
Three vertically stacked rounded boxes:
- **Click Listener**
- **Scroll Listener**
- **Input Listener**

### Lower middle: **Background Script**
Two side-by-side rounded boxes:
- **New Page Listener**
- **Save Data**

### Upper right: **Rationale Pop-up**
A person icon appears at the upper-left of this panel.

Inside the pop-up:
- **You clicked on this product. Why did you click on this product?**
- Text-entry placeholder:
  - **E.g.: This product is on sale;**
  - **I like the look of this product;**
  - **I want to compare with other options ...**
- Buttons:
  - **Skip**
  - **Submit**

### Lower right: **Database**
- Database cylinder icon beneath the title.

### Bottom-left legend
- Dashed dark-blue line: **Message Flow**
- Solid blue line: **Event Flow**
- Solid pink line: **Data Flow**

## Arrows and node relationships

**Message Flow — dashed dark blue**
- **Amazon ↔ Content Script**
- **Background Script → Content Script** (upward arrow)

**Event Flow — solid blue**
- **Amazon → Content Script**
- **Amazon → Background Script**
- **Click Listener**, **Scroll Listener**, and **Input Listener** connect through blue lines to a shared route pointing right into **Rationale Pop-up**.
- **New Page Listener → Rationale Pop-up**, following a route downward, across the bottom, and upward along the right edge.

**Data Flow — solid pink**
- **Click Listener**, **Scroll Listener**, and **Input Listener** connect through pink lines to a shared vertical route ending at **Save Data**.
- **Rationale Pop-up → Save Data**, via a line descending from the pop-up and running left into the shared route.
- **New Page Listener → Save Data**
- **Save Data → Database**
```

中译：

**左侧：Amazon**（浏览器截图，搜索词 cat food，侧栏为品牌、折扣、价格、评分、客户类型等筛选，主区为四件商品与「Add to cart」按钮；「Shopping Flow」面板提示「This is a log of currently being recorded」（正在记录日志））

**中上：Content Script（内容脚本）**：Click Listener（点击监听）、Scroll Listener（滚动监听）、Input Listener（输入监听）
**中下：Background Script（后台脚本）**：New Page Listener（新页面监听）、Save Data（保存数据）
**右上：Rationale Pop-up（理由弹窗）**：「你点击了这件商品。为什么点击这件商品？」输入框示例：「比如：这件商品在打折；我喜欢它的外观；我想和其他选项比较……」按钮：Skip（跳过）/ Submit（提交）
**右下：Database（数据库）**

**连线**：消息流（深蓝虚线）Amazon ↔ Content Script，Background Script → Content Script；事件流（蓝色实线）Amazon → Content Script / Background Script，三个监听器汇合后指向 Rationale Pop-up，New Page Listener → Rationale Pop-up；数据流（粉色实线）三个监听器 → Save Data，Rationale Pop-up → Save Data，New Page Listener → Save Data，Save Data → Database。

### 图 4（`img_004.webp`）：数据结构图：用户购物行为与用户画像

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
## Left group: User Shopping Behavior

### Left column — Action Traces

Stacked sheets are shown behind a foreground box titled:

**Session N:**

- **Event: Navigation**
  Timestamp: xxx.xxx
  URL: amazon.com
  ...

- **Event: Scroll**
  Timestamp: xxx.xxx
  Distance: 200 px
  ...

- A vertical ellipsis separates the Scroll and Click boxes.

- **Event: Click**
  Timestamp: xxx.xxx
  Target: check_out
  Context: xxx
  Rationale: xxx

**Label below:** Action Traces

### Middle column — Observations: HTML

**Upper box:**
HTML:
... <div> ... <div> ... <div>
<input name= ...
data-feature-id= ...
class= ...
type="submit"
value="Proceed to checkout"
data-clickable-id="check_out">
</div> ... </div> ... </div> ...
<script> ...
<style> ...

**Lower box:**
Simplified HTML:
... <div>
<input name="check_out"
type="submit"
value="Proceed to checkout">
</div> ...

**Label below:** Observations: HTML

### Right column — Rationale and Observations: Screenshot

**Upper box:**
Question: You clicked on the
checkout button. What made you
decide to checkout?

Answer: I’ve done a lot searching.
This one has nice reviews and
reasonable price.

**Label below:** Rationale

**Narrow box:**
Name: Wireless Mouse, Color: Black...

**Label below:** Observations: Purchase Info

**Below:** An embedded shopping-page screenshot. Its small text is [unclear].

**Label below screenshot:** Observations: Screenshot

### Arrows and relationships

- A horizontal arrow points right from the Action Traces area into the Simplified HTML box.
- A connector from the HTML-observation area branches toward the right:
  - An upper arrow points right into the Question/Answer box.
  - A middle arrow points right into the “Name: Wireless Mouse, Color: Black...” box.
  - A lower arrow points right into the shopping-page screenshot.

**Bottom group title, beside a shopping-cart icon:** User Shopping Behavior

## Right group: User Persona

### Left box — Persona: Survey

Demographics:

Age: 25-34
Gender: Female
Yearly Income: $50,000-74,999
Employment: Student ...

Personality:

MBTI: INFJ
Big Five: Extraversion Score 32;
Agreeableness Score 38; ...

Shopping Preferences:

Shopping Monthly Spending: $200
Brand Conscious: Strongly
Agree
Impulsiveness: Somewhat
disagree ...

**Label below:** Persona: Survey

### Right box — Persona: Interview

Demographics:

“I am a PhD student at xxx
University, currently living in xxx
with my cat ...”

Personality:

“I am normally goal-oriented at
work ... introverted person ... care
about others’ feelings ...”

Shopping Preferences:

“I made a purchase yesterday ...
ran out of windshield washer
fluid ... The one that I bought is
the top choice ... Normally care
about price and brand ... ignore
ads ...”

**Label below:** Persona: Interview

**Bottom group title, beside a person icon:** User Persona
```

中译：

**左组：用户购物行为**
- 动作轨迹（Action Traces）：Session N 下按时间戳记录 Navigation（URL: amazon.com）、Scroll（距离 200 px）、Click（Target: check_out，含 Context 与 Rationale）等事件
- 观察：HTML 与简化 HTML（`<input name="check_out" type="submit" value="Proceed to checkout">`）
- 理由（Rationale）：问「你点击了结账按钮，为什么决定结账？」答「我搜了很多，这个评价好、价格合理。」
- 观察：购买信息（Name: Wireless Mouse, Color: Black…）；观察：页面截图

**右组：用户画像（Persona）**
- 问卷：人口统计（年龄 25–34、性别女、年收入 $50,000–74,999、职业学生…）；性格（MBTI: INFJ；大五：外向性 32、宜人性 38…）；购物偏好（月消费 $200；重品牌：非常同意；冲动性：有些不同意…）
- 访谈：人口统计（「我是 xxx 大学的博士生，和我的猫住在 xxx……」）；性格（「我工作时目标导向……性格内向……在意别人的感受……」）；购物偏好（「昨天买了玻璃水……选的是销量第一的……平时看重价格和品牌……忽略广告……」）

### 图 5（`img_005.webp`）：主结果表：各模型在四项指标上的得分

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
| Model | Action Gen.<br>(Accuracy) | Action Type<br>(Macro F1) | Click Type<br>(Weighted F1) | Session Outcome<br>(Weighted F1) |
|---|---:|---:|---:|---:|
| GPT-4.1 | 21.51 | **48.78** | **44.47** | 47.54 |
| &nbsp; w/o persona | **22.06** | 45.55 | 43.45 | **58.47** |
| &nbsp;&nbsp; w/o rationale | 21.28 | 34.93 | 42.63 | 51.17 |
| DeepSeek-R1 | 14.75 | 27.37 | 35.12 | 46.36 |
| &nbsp; w/o persona | 15.52 | 27.43 | 33.86 | 48.86 |
| &nbsp;&nbsp; w/o rationale | 15.74 | 27.16 | 32.65 | 47.92 |
| Claude-3.7 | 10.75 | 31.58 | 27.27 | 43.52 |
| &nbsp; w/o persona | 10.75 | 25.33 | 22.76 | 43.10 |
| &nbsp;&nbsp; w/o rationale | 10.08 | 26.06 | 20.29 | 43.10 |
| Llama-3.3 | 8.31 | 24.29 | 19.99 | 36.64 |
| &nbsp; w/o persona | 8.31 | 23.69 | 18.59 | 33.21 |
| &nbsp;&nbsp; w/o rationale | 8.76 | 23.60 | 19.22 | 34.19 |
```

中译：

| 模型 | 动作生成（准确率） | 动作类型（宏平均 F1） | 点击类型（加权 F1） | 会话结果（加权 F1） |
|---|---:|---:|---:|---:|
| GPT-4.1 | 21.51 | **48.78** | **44.47** | 47.54 |
| 　去掉画像 | **22.06** | 45.55 | 43.45 | **58.47** |
| 　去掉理由 | 21.28 | 34.93 | 42.63 | 51.17 |
| DeepSeek-R1 | 14.75 | 27.37 | 35.12 | 46.36 |
| 　去掉画像 | 15.52 | 27.43 | 33.86 | 48.86 |
| 　去掉理由 | 15.74 | 27.16 | 32.65 | 47.92 |
| Claude-3.7 | 10.75 | 31.58 | 27.27 | 43.52 |
| 　去掉画像 | 10.75 | 25.33 | 22.76 | 43.10 |
| 　去掉理由 | 10.08 | 26.06 | 20.29 | 43.10 |
| Llama-3.3 | 8.31 | 24.29 | 19.99 | 36.64 |
| 　去掉画像 | 8.31 | 23.69 | 18.59 | 33.21 |
| 　去掉理由 | 8.76 | 23.60 | 19.22 | 34.19 |

### 图 6（`img_006.webp`）：错误类型分布表

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
| Error Type | GPT | R1 | Claude | LLaMA |
|---|---|---|---|---|
| Didn’t Terminate | 35 (3.9%) | 39 (4.3%) | 40 (4.4%) | 40 (4.4%) |
| Didn’t Click | 49 (5.4%) | 21 (2.3%) | 33 (3.7%) | 27 (3.0%) |
| Didn’t Input | 50 (5.5%) | 70 (7.8%) | 55 (6.1%) | 74 (8.2%) |
| Input Wrong Field | 0 (0.0%) | 0 (0.0%) | 1 (0.1%) | 0 (0.0%) |
| Input Wrong Text | 26 (2.9%) | 6 (0.7%) | 19 (2.1%) | 2 (0.2%) |
| Click Wrong Button | 548 (60.8%) | 633 (70.2%) | 657 (72.8%) | 684 (75.8%) |
```

中译：

| 错误类型 | GPT | R1 | Claude | LLaMA |
|---|---|---|---|---|
| 未终止 | 35（3.9%） | 39（4.3%） | 40（4.4%） | 40（4.4%） |
| 未点击 | 49（5.4%） | 21（2.3%） | 33（3.7%） | 27（3.0%） |
| 未输入 | 50（5.5%） | 70（7.8%） | 55（6.1%） | 74（8.2%） |
| 输入到错误字段 | 0（0.0%） | 0（0.0%） | 1（0.1%） | 0（0.0%） |
| 输入错误文本 | 26（2.9%） | 6（0.7%） | 19（2.1%） | 2（0.2%） |
| 点击错误按钮 | 548（60.8%） | 633（70.2%） | 657（72.8%） | 684（75.8%） |
