<div align="center">

# kryon-uml

[![文件转换与导出活动图，展示文件校验、格式选择、预览和导出](assets/conversion.svg)](assets/conversion.svg)

</div>

**kryon-uml** 是为 Codex 设计的 UML 绘图技能。它能根据需求和源代码绘图，也能把截图或手绘草图重绘成白底细线风格的 SVG。导出的图可以独立打开，文字、节点和连线都能单独编辑。

[使用说明](#使用说明) · [25 个案例](#案例) · [元素图鉴](#元素图鉴) · [绘图规范](references/Design.md)

## 使用说明

### 安装

将仓库克隆到 Codex 的个人技能目录。

```sh
git clone https://github.com/xujiantong/kryon-uml.git "${CODEX_HOME:-$HOME/.codex}/skills/kryon-uml"
```

### 绘制第一张图

在 Codex 新会话中输入 `$kryon-uml`，说明要画的流程、分支条件和输出格式。试试用下面的提示词绘制首页的活动图。

> $kryon-uml 画一张从左到右的「文件转换与导出」活动图。每次选择一个文件，格式不支持时返回重选，文件损坏时提示并结束。校验通过后，在 PDF、图片和纯文本中选择一种格式转换。预览后可以保存、取消导出或更换文件。换文件后重新校验，取消时保留源文件。输出可编辑的 SVG。

也可以让 Codex 直接读取现有材料。

- **从代码绘图**　`$kryon-uml 读取当前项目的文件保存逻辑，按界面、服务和存储划分泳道，标出权限校验失败的路径。`
- **从截图重绘**　`$kryon-uml 将这张类图重绘为 SVG，保留类名、箭头方向和两端的多重性。`

<details>
<summary>更新技能与检查 SVG</summary>

在本地仓库目录运行 `git pull --ff-only` 获取更新。通过软链接安装时，在链接指向的仓库中运行即可。

用 Python 3 检查 SVG 结构和内部引用。第二条命令会调用本机的 Chrome 或 Chromium，生成原尺寸和缩略预览。

```sh
python3 scripts/check_svg.py assets/*.svg references/*.svg
python3 scripts/check_svg.py assets/conversion.svg --preview /tmp/kryon-uml-preview
```

对照[绘图规范](references/Design.md)检查文字间距、箭头方向与裁切。新增模板时同步更新 [SKILL.md](SKILL.md#从内容确定图种) 中的索引。

</details>

## 案例

下面的 25 个案例覆盖 14 种 UML 图，围绕文件保存、转换与预览展开。点击图片即可打开 SVG 原图。

**行为图 · 8 张**　流程怎么走，状态怎么变？<br>
[活动图](#活动图) · [用例图](#用例图) · [状态机图](#状态机图)

**结构图 · 9 张**　谁依赖谁，服务部署在哪里？<br>
[类图](#类图) · [对象图](#对象图) · [组件图](#组件图) · [包图](#包图) · [部署图](#部署图)<br>
[组合结构图](#组合结构图) · [剖面图](#剖面图)

**交互图 · 8 张**　谁先发消息，等待了多久？<br>
[时序图](#时序图) · [通信图](#通信图) · [交互概览图](#交互概览图) · [定时图](#定时图)

### 行为图

#### 活动图

**01　条件分支**　格式不支持时可以重选文件，文件损坏时流程直接结束。

[![文件转换与导出的分支、合并和重选回路](assets/conversion.svg)](assets/conversion.svg)

**02　并行检查**　内容、版式和引用同时检查，三项结果到齐后才能决定是否导出。

[![导出前的三项并行检查通过同步条分叉和汇合](assets/parallel.svg)](assets/parallel.svg)

**03　泳道分工**　沿箭头跨过三条泳道，追踪保存请求如何写入存储、返回版本号。

[![界面、保存服务和文件存储如何协作保存文件](assets/lanes.svg)](assets/lanes.svg)

**04　对象流**　圆角框表示处理动作，直角框记录源文件如何变成文档模型和预览图。

[![源文件经过解析和渲染生成预览图的对象流](assets/object-flow.svg)](assets/object-flow.svg)

#### 用例图

**05　包含与扩展**　保存和导出都要检查格式，加密只在用户选择时触发。比较 `«include»` 和 `«extend»` 的箭头方向。

[![文件工作台的使用者、系统边界和用例关系](assets/use-case.svg)](assets/use-case.svg)

#### 状态机图

**06　任务生命周期**　任务排队时可以取消，执行中可以暂停和恢复。看同一个任务在不同状态下能响应哪些事件。

[![文件转换任务从提交到完成、取消或失败的状态转换](assets/lifecycle.svg)](assets/lifecycle.svg)

**07　重试上限**　首次执行后最多再试两次。沿回路检查计数器何时加一、何时退出。

[![失败后等待两秒再次执行，达到上限后进入失败状态](assets/retry.svg)](assets/retry.svg)

**08　复合状态**　预览窗口内部可以加载、浏览和重试，清理完成后才回到外层的空闲状态。

[![预览窗口内部的子状态与外部退出路径](assets/composite-state.svg)](assets/composite-state.svg)

[返回案例目录 ↑](#案例)　·　[下一组 · 结构图 ↓](#结构图)

### 结构图

#### 类图

**09　六种类关系**　先找菱形所在的整体端，再看空心三角指向的父类或接口。

[![关联、依赖、泛化、聚合、组合和实现的符号对照](assets/class-relations.svg)](assets/class-relations.svg)

**10　聚合与组合**　移除收藏夹后文档仍然存在。删除文档时，它拥有的页面也随之删除。

[![收藏夹、文档、页面和作者之间的关系与多重性](assets/ownership.svg)](assets/ownership.svg)

**11　泛化与实现**　PDF 导出器继承基础类，同时和图片导出器实现同一个接口。

[![PDF 和图片导出器的继承关系与接口实现](assets/inheritance.svg)](assets/inheritance.svg)

#### 对象图

**12　实例快照**　把[第 10 张图](assets/ownership.svg)里的类型换成具体实例，检查文档 d1 与封面 p1、目录 p2 的关系。

[![文档 d1 及其作者、收藏夹和两个页面的实例快照](assets/objects.svg)](assets/objects.svg)

#### 组件图

**13　接口依赖**　界面通过接口读取文件、渲染页面。沿虚线分别找到接口的使用方和实现方。

[![预览界面与文件读取、页面渲染组件之间的依赖](assets/components.svg)](assets/components.svg)

#### 包图

**14　包间依赖**　对照界面包和转换包，区分公共类型的私有导入与公开导入。

[![界面、转换、格式和公共类型之间的包依赖](assets/packages.svg)](assets/packages.svg)

#### 部署图

**15　运行节点**　从客户端发出的 HTTPS 请求出发，追踪转换程序在哪里读文件、写状态。

[![客户端、转换程序、对象存储和数据库之间的通信路径](assets/deployment.svg)](assets/deployment.svg)

#### 组合结构图

**16　端口与部件**　从转换器的外部端口向内看，解析器、排版器和渲染器依次接手文档。

[![转换器内部各部件的连接及其与字体库的协作](assets/parts.svg)](assets/parts.svg)

#### 剖面图

**17　构造型扩展**　文件服务扩展 Component，文件制品扩展 Artifact，分别补充容量与加密属性。

[![文件服务和文件制品的构造型及其扩展的元类](assets/profile.svg)](assets/profile.svg)

[返回案例目录 ↑](#案例)　·　[下一组 · 交互图 ↓](#交互图)

### 交互图

#### 时序图

**18　异步通知**　界面先拿到任务编号，稍后按同一编号匹配后台发来的预览地址。

[![界面提交文件、队列异步派发任务、处理器通知预览完成](assets/notify.svg)](assets/notify.svg)

**19　对象的创建与销毁**　顺着生命线向下读，找出任务对象何时创建、何时销毁。[第 22 张图](#通信图)用相同编号展示对象之间的协作。

[![预览任务的创建、执行、嵌套调用和销毁](assets/request.svg)](assets/request.svg)

**20　条件片段**　缓存命中时直接返回，未命中时才请求渲染。两条路径在 `alt` 框里互斥。

[![时序图中的缓存命中与未命中两条分支](assets/alt.svg)](assets/alt.svg)

**21　循环片段**　将逐页读取的消息放进 `loop` 框，读完所有页面后只返回一次完整内容。

[![逐页读取文档的循环边界和最终返回](assets/loop.svg)](assets/loop.svg)

#### 通信图

**22　消息编号**　对照[第 19 张图](assets/request.svg)，按编号读出调用顺序，再通过嵌套编号找出执行期间的渲染与缓存操作。

[![预览任务各对象之间的通信链和嵌套消息编号](assets/communication.svg)](assets/communication.svg)

#### 交互概览图

**23　交互引用**　每个 `ref` 框引用一段独立交互。沿读取成功和失败两条路径，分别追踪预览、下载与错误处理。

[![读取文件后进入预览、下载或错误处理的交互路径](assets/overview.svg)](assets/overview.svg)

#### 定时图

**24　耗时约束**　用户等待了 5 秒，其中排队和交付各用 1 秒，处理本身占 3 秒。

[![排队、处理和交付阶段的时间刻度及处理时长约束](assets/timing.svg)](assets/timing.svg)

**25　超时对照**　界面在第 3 秒停止等待，处理器在第 4 秒完成。对齐两条轨迹就能看出结果晚了 1 秒。

[![界面超时与后台完成时间相差一秒的状态轨迹](assets/timeout.svg)](assets/timeout.svg)

[返回案例目录 ↑](#案例)　·　[查看元素图鉴 ↓](#元素图鉴)

### 元素图鉴

横向对照 24 种符号，留意决策与合并的连线方向、聚合与组合的菱形填充。

[![24 种 UML 元素总览，按活动与控制流、交互与时间、用例与类关系分组](references/elements.svg)](references/elements.svg)

[返回案例目录 ↑](#案例)　·　[查看全部模板](assets/)
