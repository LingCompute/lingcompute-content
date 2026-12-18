<img src="assets/brand/lingcompute-horizontal.svg" alt="灵算科技 LingCompute" width="300">

# 灵算技术内容库

面向工程师、科研人员和学习者的灵算官方技术内容。按产品和系列阅读，每篇说明读者前提、原理、证据和适用条件。

**[打开 HTML 阅读版](https://lingcompute.github.io/lingcompute-content/)** · [查看待审 PR 预览](https://lingcompute.github.io/lingcompute-content/previews/)

## 按产品阅读

<!-- BEGIN GENERATED CATALOG -->

| 产品 | 系列 | 产品入口 |
| --- | --- | --- |
| 灵算光子 | [图解无源光子器件 · 功率分配](#series-photon-01-power-splitters)、[图解无源光子器件 · 光栅耦合器](#series-photon-02-grating-couplers)、[图解无源光子器件 · 片上布线](#series-photon-03-waveguide-routing)、[图解无源光子器件 · 光纤端面耦合器](#series-photon-04-edge-couplers) | [产品介绍](https://www.lingcompute.com/products/photon) |
| 灵算流体 | 待首篇审核后收录 | [产品介绍](https://www.lingcompute.com/products/fluid) |
| 灵算射频 | 待首篇审核后收录 | [产品介绍](https://www.lingcompute.com/products/rf) |
| 灵算洞察 | 待首篇审核后收录 | [产品介绍](https://www.lingcompute.com/products/insight) |

<a id="series-photon-01-power-splitters"></a>

### 图解无源光子器件 · 功率分配

适合：具有光学基础、需要理解和选择集成光子器件的工程师与科研人员。

1. [一束光，怎么被“掰”成两路？](content/photon/01-power-splitters/01-y-junction.md) — 区分分光比和总透射，理解对称Y分支如何实现宽带等分。

   预计阅读 **6–11 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/01-power-splitters/SOURCES.md)。

2. [两条波导靠得够近，光就自己换手](content/photon/01-power-splitters/02-directional-coupler.md) — 从超模相位和耦合模模型出发，理解功率交换及长度、失配和几何参数的取舍。

   预计阅读 **14–26 分钟**，实操另计。 **长文提示：超过10参考屏，建议先扫描小标题，再按问题细读。** [来源、定量口径与素材说明](content/photon/01-power-splitters/SOURCES.md)。

3. [让一束光，在宽波导里自己干涉成像](content/photon/01-power-splitters/03-mmi.md) — 先求真实截面模式，再用固定器件的逐模 FDTD 看场型与输出，校准拍长并区分均分与高透射。

   预计阅读 **9–17 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/01-power-splitters/SOURCES.md)。

4. [三种分光器，到底怎么选](content/photon/01-power-splitters/04-comparison.md) — 图解三种分光结构的机制与基线光谱，结合端口定义，明确带宽、容差和损耗的评估方法。

   预计阅读 **8–14 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/01-power-splitters/SOURCES.md)。


<a id="series-photon-02-grating-couplers"></a>

### 图解无源光子器件 · 光栅耦合器

适合：具有光学基础、需要理解和选择集成光子器件的工程师与科研人员。

1. [光怎么进芯片？看懂三类光栅耦合器](content/photon/02-grating-couplers/01-overview.md) — 光进芯片有四条路，光栅赢在接口在表面、位置随便放。四个指标、三条路线，先把地图铺开。

   预计阅读 **9–17 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/02-grating-couplers/SOURCES.md)。

2. [一排齿，怎么把光拐进波导？](content/photon/02-grating-couplers/02-uniform.md) — 2D 扫描定周期，3D 动图从硅层内看光场沿锥形收进窄波导，再追踪 −4.2 dB 背后的功率去路。

   预计阅读 **8–15 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/02-grating-couplers/SOURCES.md)。

3. [聚焦切趾光栅耦合器怎么设计？从逐齿计算到 3D 验证](content/photon/02-grating-couplers/03-apodized.md) — 给有波导或 FDTD 基础的读者：从 PDK 和相位匹配式算出逐齿尺寸，画成聚焦版图，再用 2D、3D 仿真检查效率与工艺余量。

   预计阅读 **6–11 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/02-grating-couplers/SOURCES.md)。

4. [SiN 效率低？在下面埋一面镜子](content/photon/02-grating-couplers/04-bilayer.md) — 按案例四步走：SiN 光栅扫描、硅反射光栅、层间距，最后伴随优化把效率压到 1 dB 以内。

   预计阅读 **7–13 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/02-grating-couplers/SOURCES.md)。

5. [光栅耦合器怎么选？从设计规格到工艺容差](content/photon/02-grating-couplers/05-comparison.md) — 均匀直栅、聚焦切趾和双层反射各要多做哪些仿真，哪些尺寸最值得检查？从带边插损超标的例子出发，按工艺条件筛选结构，定位损耗，再验证加工和封装容差。

   预计阅读 **6–11 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/02-grating-couplers/SOURCES.md)。


<a id="series-photon-03-waveguide-routing"></a>

### 图解无源光子器件 · 片上布线

适合：具有光学基础、需要理解和选择集成光子器件的工程师与科研人员。

1. [同样转 90°，Euler 弯为什么能少丢一点光？](content/photon/03-waveguide-routing/01-bends.md) — 从曲率的定义读懂两条弯道，分清圆弧半径、Euler 弯的占位和渐变参数，再用出口基模功率比较损耗。

   预计阅读 **6–12 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/03-waveguide-routing/SOURCES.md)。

2. [两条波导十字相交，怎样让光各走各的？](content/photon/03-waveguide-routing/02-crossings.md) — 十字路口的侧壁开了口，怎样让光进入对面的波导？从导模匹配和侧漏读懂余弦锥形与多模孔阵，再用端口谱检验。

   预计阅读 **9–18 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/03-waveguide-routing/SOURCES.md)。

3. [两根波导没有接触，光为什么也会串过去？](content/photon/03-waveguide-routing/03-crosstalk.md) — 固定 550 nm 的芯间净距和 100 μm 的并行长度，对照裸波导与细栅包层的端口读数，看串扰在谷底和带边相差多少。

   预计阅读 **5–9 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/03-waveguide-routing/SOURCES.md)。

4. [片上布线怎么选？一个交叉，值得绕四个弯吗？](content/photon/03-waveguide-routing/04-comparison.md) — 绕开一个交叉要多走四个弯，主路能省多少损耗，邻路会收到多少光？用四份 Notebook、工艺库和芯片实测核算两条走法。

   预计阅读 **6–10 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/03-waveguide-routing/SOURCES.md)。


<a id="series-photon-04-edge-couplers"></a>

### 图解无源光子器件 · 光纤端面耦合器

适合：具有光学基础、需要理解和选择集成光子器件的工程师与科研人员。

1. [50 μm 硅倒锥怎样把光送进基模？](content/photon/04-edge-couplers/01-inverse-taper.md) — 跟着 Notebook 比较三种轮廓和三种锥长，用出口基模插损选倒锥，再查光斑偏移带来的附加损耗。

   预计阅读 **9–17 分钟**，实操另计。 [来源、定量口径与素材说明](content/photon/04-edge-couplers/SOURCES.md)。

阅读时长为编辑模型估计；参考视口为390×844 CSS像素，不同设备会有差异。

<!-- END GENERATED CATALOG -->

两篇功率分配历史稿的当前版本已由项目负责人确认完成历史人审；审核者署名和实际日期未提供，记录见 [legacy.json](reviews/legacy.json)。后续篇目通过独立 PR 审核后逐篇收录。公开 PR 中的稿件仍是待审稿；分支目录用于预览该分支，正式目录以 `main` 为准，收录也不等于已经在公众号发送。

## 投稿与生成

人维护 Markdown 和随文素材；工具生成 HTML、手机截图、阅读时长和上传清单。技术结论由指定业内审核者审批，微信公众号最终发送由人操作。

新制或重绘的技术插图以可编辑 SVG 随文维护，保留文字和矢量对象。HTML 预览直接显示 SVG，公众号构建自动导出 PNG 上传副本；源图规则见[可编辑图片](docs/editorial.md#可编辑图片)。

写作时运行 `python tools/dev.py`，打开终端输出的本地链接（默认 `http://127.0.0.1:8000/`）。保存正文、图片、来源、系列信息或 CSS 后自动重建并刷新；未提交和新增文件也会参与预览，无需 GitHub 登录。首次使用先完成下面的依赖、Chromium 与字体准备。完整命令和故障说明见 [实时预览](docs/previews.md#本地保存即预览)。

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
python -m unittest discover -s tests
python tools/build.py --check
python tools/fonts.py
python tools/build.py
python tools/catalog.py
```

在线审阅优先打开 PR 检查列表中的 **html-preview → Details**，直接查看当前提交的 HTML 与手机长图；主分支文章见 [HTML 阅读版](https://lingcompute.github.io/lingcompute-content/)。流程及版本边界见 [HTML 预览说明](docs/previews.md)。

本地可打开生成的 `build/index.html`。CI 的 `article-preview` 附件继续提供独立 HTML、公众号排版材料及清单；下载后可离线查看。生成物只由发布任务更新 `gh-pages`，不提交到源稿分支。投稿方式见 [CONTRIBUTING.md](CONTRIBUTING.md)，默认排版与篇幅见 [编辑规范](docs/editorial.md)，公众号版式与生成要求见 [版式规范](docs/wechat-template.md)，审核流程见 [审核规则](docs/review.md)。

首页标记区由 `series.json`、当前源稿和构建报告生成，提供读者前提、文章问题、预计阅读时长及长文提示。增删文章或修改正文、随文图后，重新构建并运行 `python tools/catalog.py`，将 README 更新随同一 PR 提交；CI 用 `python tools/catalog.py --check` 拦截遗漏或过期信息。

默认使用设备的系统字体：先匹配系统界面字体（`system-ui`、`-apple-system`、`BlinkMacSystemFont`），中文依次匹配苹方、冬青黑体、微软雅黑、Noto Sans CJK SC；随后回退到小米 MiSans，最后使用通用无衬线字体。正文采用常规字重（400）、小标题及表头采用中等字重（500）、标题及强调采用半粗字重（600）；MiSans 对应使用 Regular、Medium、Semibold。`tools/fonts.py` 首次从[小米官方](https://hyperos.mi.com/font/en/download/)下载约 228 MB 字体包，仅在本机缓存三份未经修改、经 SHA256 校验的原始 WOFF2；后续复用缓存。备用字体嵌入独立 HTML 预览，不单独随仓库或 CI 附件分发。GitHub Markdown 的字体由 GitHub 控制；公众号编辑器可能过滤字体设置，发送前需真机检查。详见[字体与授权](docs/rights.md#字体)。

| 目录 | 用途 |
| --- | --- |
| `content/<产品>/<系列>/` | Markdown、随文图与最小证据记录；主分支只收录已审内容 |
| `production/` | 投稿者可选择附带的制作材料，独立于文章审核 |
| `tools/`、`tests/` | 共享生成、检查与测试 |
| `assets/brand/` | 公司标识、公众号载体图（关注横幅、签名卡、阅读原文条）及商标说明 |
| `build/` | 自动生成的预览和公众号排版材料 |

自有工具代码采用 [MIT](LICENSE)，自有文章和插图采用 [CC BY-NC 4.0](LICENSE-CONTENT.md)，允许署名的非商业转载和改编，商业使用另行授权。商标、产品界面及另有标注的第三方材料按[各自权利说明](docs/rights.md)处理。来源页面和产品功能可能更新，请以当前官方文档为准。
