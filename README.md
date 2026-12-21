# kryon-uml

用 Codex 把需求、代码或草图绘制成白底细线风格的 UML 图。默认输出独立 SVG，文字、节点和连线均可编辑。内置 25 张示例和 [24 种元素图鉴](references/elements.svg)，可离线使用。

![文件转换与导出活动图](assets/conversion.svg)

## 在 Codex 中使用

首次安装可将仓库克隆到个人技能目录。如果已通过软链接安装，直接在原仓库更新即可。

```sh
git clone https://github.com/xujiantong/kryon-uml.git "${CODEX_HOME:-$HOME/.codex}/skills/kryon-uml"
```

在新会话中输入 `$kryon-uml` 并描述希望讲清的场景。例如：

> $kryon-uml 画一张异步生成文件预览的时序图。界面提交文件后立即拿到任务编号，后台完成后发回预览地址。标出同步调用、返回和异步通知。

![异步生成文件预览时序图](assets/notify.svg)

## 选择模板

| 图组 | 示例 |
| --- | --- |
| 行为图 · 8 张 | [并行检查](assets/parallel.svg)、[泳道分工](assets/lanes.svg)、[用例关系](assets/use-case.svg)、[失败重试](assets/retry.svg) |
| 结构图 · 9 张 | [类之间的关系](assets/class-relations.svg)、[实例快照](assets/objects.svg)、[组件依赖](assets/components.svg)、[服务部署](assets/deployment.svg) |
| 交互图 · 8 张 | [条件片段](assets/alt.svg)、[消息编号](assets/communication.svg)、[交互概览](assets/overview.svg)、[超时对照](assets/timeout.svg) |

[完整模板索引](SKILL.md#从内容确定图种) · [绘图规范](references/Design.md) · [全部 SVG](assets/)

## 更新与检查

在本地仓库中运行 `git pull --ff-only` 获取更新。新增或修改模板后，使用 Python 3 检查 SVG 结构与内部引用。使用 `--preview` 时需要本机安装 Chrome 或 Chromium。

```sh
python3 scripts/check_svg.py assets/*.svg references/elements.svg
python3 scripts/check_svg.py assets/notify.svg --preview /tmp/kryon-uml-preview
```

打开两种尺寸的预览，核对分支条件、箭头方向、文字间距和边界。新增图种时同步更新 [SKILL.md](SKILL.md) 中的模板索引。
