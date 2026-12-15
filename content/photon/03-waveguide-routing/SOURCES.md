# 片上布线 · 来源与取数说明

## 圆弧弯与 Euler 弯

原始案例为 [Euler waveguide bend](https://www.lingcompute.com/photon/learning-center/examples/notebooks/EulerWaveguideBend)。制作时核对了 `EulerWaveguideBend.ipynb`，SHA256 为 `50e1694fbe2ce1638c55240833bf2794ebb35b20e6b22fbc1ae9b32d92ff255e`。以下单元号从 0 开始，计入 Markdown 单元。

- 单元 3–10 给定有效半径 4 μm 和 Euler 曲线参数 A = 2.4 μm。按原例的 50 点渐变段与接点方程，单侧渐变段长约 1.9541 μm，最小半径约 2.9476 μm。
- 单元 13、15、17、21 定义截面、材料、几何、场与模式监视器。两种弯均为 90°，使用 400 × 210 nm 的硅芯和二氧化硅包层。场切片位于硅层中面 z = 105 nm。
- 单元 25、29、33 定义配对比较和损耗读数。本地证据文件为 `euler-circular.hdf5` 与 `euler-euler.hdf5`。以输出监视器前向基模振幅的模平方作为透过率，在 1500–1600 nm 的 100 个等间隔波长点分别计算正值损耗。对损耗谱按波长线性插值，1550 nm 处约为 0.01995 和 0.00814 dB。100 个独立转角的差值约 1.18 dB，按未取整的单弯损耗外推。原始 HDF5 留存供审核，本篇未新增求解或网格、时长收敛扫描。

## 随文素材

| 本篇素材 | 制作与依据 |
| --- | --- |
| `figures/04-curvature.svg`、`08-bend-geometry.svg` | 据原例中心线和渐变段参数自绘。曲率图按各自弯段总弧长归一化，共用纵轴。几何图按同一空间比例叠画两条中心线。 |
| `figures/09-bend-fields.png` | 用 Tidy3D 按两份 HDF5 监视器的实际坐标绘制 1550 nm 电场幅值，共用 jet 线性色标 0–75（任意单位）。 |
| `figures/10-bend-loss.svg` | 按两份结果的全部 100 个端口采样绘制基模损耗谱，保留矢量曲线和可编辑文字。 |
| `video/euler-circular-GUI-3D-crop.gif`、`euler-euler-GUI-3D-crop.gif` | Tidy3D GUI 导出 1550 nm、z = 105 nm 的 Re(Hz) 单频场相位动画，裁边后保留原帧序、色标与播放时长。 |
| `figures/eq-curvature-definition.svg`、`eq-bend-parameters.svg`、`eq-bend-curvature.svg`、`eq-bend-loss.svg` | LaTeX 源式在 Markdown 对应图片的 title 属性中。[公式导出脚本](../../../production/photon/waveguide-routing/render_equations.py)使用 Matplotlib Mathtext 生成可编辑的 SVG，公众号稿随构建生成 PNG。 |
| `qr/01-bends.png` | 取自本案例制作稿的学习中心二维码，目标与本篇 series.json 的 case.url 一致。 |

原创解读、示意与自制图表按本库 CC BY-NC 4.0 使用。案例几何、第三方数据与软件界面沿用各自权利条件。机制图与数据图使用 MiSans，公式使用衬线数学字形。字体和品牌载体的条件见[授权说明](../../../docs/rights.md)。

## 十字交叉

本篇合读两份 Notebook。下列单元号从 0 开始，含 Markdown 单元。

- [余弦锥形交叉](https://www.lingcompute.com/photon/learning-center/examples/notebooks/WaveguideCrossing) 对应 `WaveguideCrossing.ipynb`，SHA256 为 `ea53a6c515831f8a481294c7f2d91e6acfe69c698b13849c0748cfdf5f741cf0`。单元 3、6 以两端半宽约束余弦轮廓。单元 8 放置上臂和右臂通量监视器，单元 15–18 展示中心焦斑与端口谱。本地结果为 `crossing-cosine.hdf5`。1310 nm 直行净通量占入射功率 96.04%，正值插损为 0.176 dB，上臂与右臂的净通量之比为 −27.89 dB。
- [多模孔阵交叉](https://www.lingcompute.com/photon/learning-center/examples/notebooks/SWGWaveguideCrossing) 对应 `SWGWaveguideCrossing.ipynb`，SHA256 为 `ba46d79440e2bf83b8d3a7c56e376a3b31680980d3f4c2f0cf4e2cb357f459f7`。单元 10 估算水平入射 TE 光的局部等效折射率，单元 20–25 构造孔阵，单元 31–37 分别激励 TE0、TE1、TE2。正文表格取自单元 49–50，每种激励只读同阶输出，按 101 个等间隔频率点先平均归一化线性功率再转 dB。
- 本地孔阵数据 `swg-TE0.hdf5` 只包含 TE0 入射。1950 nm 的数值按波长在 dB 谱上插值。单侧串扰的分母为直行口功率。三模合计时，在两个端口分别求三个前向模式的线性功率和，再取比值。两份 HDF5 留存供审核，本文沿用原例的材料、网格和时长。

| 十字交叉随文素材 | 制作与依据 |
| --- | --- |
| `figures/crossing-principle.svg`、`11-cosine-geometry.svg` | 自绘普通交叉端口示意与余弦臂尺寸图。余弦轮廓取单元 6 的 30 个采样点，连续轮廓最大全宽约 1.50 μm，位于 x ≈ −2.45 μm。 |
| `figures/14-swg-geometry.svg` | 按单元 20、22、25 标注分区与孔形。上图对水平入射 TE 光按局部折射率从低到高加深蓝色。B、C、D 取单元 10 的估算，E 同 B。A、F 按实际八列占空比逐列代入同一公式，直臂取硅材料折射率 3.45。下图按相同空间比例绘制硅与二氧化硅孔。 |
| `figures/12-cosine-field.png`、`15-swg-field.png` | 从上述两份 HDF5 的中面监视器绘制电场幅值，两图分别取 1310 nm、约 1918 nm。使用 jet 线性色标，范围分别为 0–60、0–25（任意单位）。余弦原例展示幅值平方，本文重绘为幅值。 |
| `figures/13-cosine-spectra.svg`、`16-swg-spectra.svg` | 按 `spectra.npz` 中的全部端口采样绘图。余弦图用左右轴读出不同分母的插损和串扰。孔阵两幅谱图共用波长轴，右栏标出 1950 nm 的插值。 |
| `video/crossing-cosine-GUI-3D-crop.gif`、`swg-TE0-GUI-3D-crop.gif` | 从本地 Tidy3D 结果界面导出中面 Re(Ey) 相位动画，裁边保留原帧序与色标。 |
| `figures/eq-crossing-ports.svg`、`eq-cosine-profile.svg`、`eq-hole-width.svg` | LaTeX 原式保存在 Markdown 对应图片的 title 属性中，沿用本系列公式导出脚本。 |

本篇原创解读、示意与自制图表按本库 CC BY-NC 4.0 使用。案例数据、几何及软件界面沿用各自权利条件。图中文字使用 MiSans，公式使用衬线数学字形，授权见[说明](../../../docs/rights.md)。

## 平行波导串扰

本篇解读 [ZeroCrossTalkTE Notebook](https://www.lingcompute.com/photon/learning-center/examples/notebooks/ZeroCrossTalkTE)。制作时核对的原始 Notebook SHA256 为 `cadc2cee692b6b0795b87924b5cfdcba6a70fbe42984f62a831fbaad379b3971`。单元号从 0 开始，计入 Markdown 单元。倏逝场耦合的背景引用分光系列[《两条波导靠得够近，光就自己换手》](https://mp.weixin.qq.com/s/ZJJI_X8RcEMO1EbkPC_olQ)。不同场分量的耦合贡献在特定波长接近抵消，是 [Mia 等发表于 Optica 的原论文](https://doi.org/10.1364/OPTICA.394987) 对各向异性包层的解释。

- 单元 7–13 建立裸波导和细栅版图。两者均用 450 × 220 nm 硅芯，净距 550 nm、中心距 1.00 μm、平行段长 100 μm。三组硅栅各有五条，条宽 50 nm，周期 100 nm。
- 单元 15–19 放置 TE 基模光源、`I1` 和 `I2` 监视器并检查网格。单元 25、29、33 比较完整器件的出口。分别取 `I2` 负向和 `I1` 正向基模振幅的模平方，计算邻路与主路功率比的 10 倍常用对数。
- 两份本地结果 `xtalk-ref.hdf5` 和 `xtalk-eskid.hdf5` 均保留引出弯道。按 1500–1600 nm 的 101 个等间隔波长采样直接取数，1550 nm 的串扰分别为 −11.06、−63.84 dB。细栅模型的最低采样值为 1547 nm 的 −85.56 dB，带内最差值为 1600 nm 的 −35.83 dB。本文未新增云端求解，也未做网格、时长与加工偏差扫描。

### 随文素材

| 素材 | 制作与依据 |
| --- | --- |
| `figures/17-cladding-geometry.svg` | 依据两份版图自绘端口俯视图和横截面，标注波导及细栅尺寸。截面按材料折射率区分硅 3.43、二氧化硅 1.444 和空气 1。 |
| `figures/18-cladding-fields.png` | 用 Tidy3D 按两份 HDF5 场监视器的实际坐标绘制 1550 nm 电场幅值，截取 x = 46–53 μm、y = −1.7 至 +1.7 μm 的 z = 0 中面。两图横纵等比例，共用 0–80 的 jet 线性色标（任意单位）。白线取自各自模型的硅结构与该平面的相交轮廓。 |
| `figures/19-cladding-spectra.svg` | 用两份结果的全部波长采样绘制单侧串扰谱，标出 1550 nm 处的读数及细栅模型的最低和最差采样点。 |
| `figures/eq-crosstalk.svg` | 由 Markdown 图片 title 内的 LaTeX 源式生成可编辑公式图。 |
| `video/xtalk-ref-GUI-3D-crop.gif`、`video/xtalk-eskid-GUI-3D-crop.gif` | 取自两份仿真结果的 Tidy3D GUI 导出，展示 1550 nm、z = 0 的 Re(Ey) 单频相位动画。裁边后保留原帧序和色标。 |
| `qr/03-crosstalk.png` | 复用制作稿中本案例的学习中心二维码，目标见 series.json 的 case.url。 |

本篇原创解读、示意和自制图表按本库 CC BY-NC 4.0 使用。案例几何、第三方数据和软件界面沿用各自权利条件。图内文字使用 MiSans，公式使用衬线数学字形，字体和品牌件的条件见[授权说明](../../../docs/rights.md)。

## 卷末总结 · 一个交叉，值得绕四个弯吗？

本篇从四份 Notebook 的已保存结果取数。单元编号按原始 Notebook 的 cells 数组从 0 开始，计入 Markdown 单元。图 1 中的两条完整路线用于说明预算，未对它们另行仿真。

| 案例 | 取数位置及口径 |
| --- | --- |
| [圆弧弯和 Euler 弯](https://www.lingcompute.com/photon/learning-center/examples/notebooks/EulerWaveguideBend) | 单元 3–10 给出占位和中心线，25、29、33 比较出口基模功率。对 100 点损耗谱按波长插值，两种弯在 1550 nm 的单弯插损分别为 0.019954、0.008142 dB。图 2 按各自未取整读数乘以 100，假设各弯独立。 |
| [余弦交叉](https://www.lingcompute.com/photon/learning-center/examples/notebooks/WaveguideCrossing) | 单元 3、6 定义截面与锥形，8、18 对应两个通量监视器和谱。1310 nm 以直行净通量与入射功率之比计算插损，得到 0.175595 dB。以 +y 单侧净通量除以直行净通量，串扰为 −27.89 dB。 |
| [孔阵交叉](https://www.lingcompute.com/photon/learning-center/examples/notebooks/SWGWaveguideCrossing) | 单元 10、20–25 给出孔阵参数，31–37、49–50 给出模式和激励。卷末取 TE₀ 入射，对 1950 nm 的 dB 谱插值，直行基模插损为 0.461 dB。单侧串扰取侧臂与直行端各自的前向基模功率比，得到 −42.66 dB。两端分别在功率域加总 TE₀、TE₁、TE₂ 再比，得到 −39.92 dB。 |
| [并行波导](https://www.lingcompute.com/photon/learning-center/examples/notebooks/ZeroCrossTalkTE) | 单元 7–13 定义几何，15–19、25、29、33 对应端口和后处理。取邻路 I2 负向与主路 I1 正向基模功率比，包含两端引线。1500–1600 nm 共 101 个波长样点，1550 nm 裸波导与细栅分别为 −11.06、−63.84 dB，细栅在 1600 nm 为 −35.83 dB。 |

绕行算例在新增直段损耗可忽略时，将 1310 nm 的余弦交叉插损除以 4，得到约 0.0439 dB 的单弯预算上限。1550 nm 的弯道读数只用于同波长的弯道对照。文中 −40 dB 为说明接收模式和带宽影响而设的串扰上限。

### 行业数据

- AIM Photonics 的 Spark 元件目录给出 1000–1300 nm 波导传播损耗 0.2–0.5 dB/cm。以 2 mm 直段为例，乘以 0.2 cm 得 0.04–0.10 dB。PDK 说明用于核对设计指南、设计规则检查文件和元件库的覆盖范围。资料核对日期为 2026-12-14。[Spark 元件目录](https://www.aimphotonics.com/spark-photonics-component-library) · [PDK 说明](https://www.aimphotonics.com/pdk)
- Chandran 等在 GlobalFoundries 45 CLO 平台的两种交叉几何见表 1，芯片实测见表 2。较大版型与较小版型的占位面积比为 (11.7/4.7)²，约 6.2，平均插损相差 0.059 dB。文中实测表格保留原文给出的散布及串扰上限。[Optics Letters 45, 6230–6233 (2020)](https://opg.optica.org/ol/abstract.cfm?uri=ol-45-22-6230)

### 随文素材

- `figures/01-application.svg` 为原创同尺度布线示意，复用器件、引线、并行段及端口位置，分别标出一个同层交叉与绕行新增的四个 90° 弯。
- `figures/20-loss-budget.svg` 按 1550 nm 的累计弯道损耗估算绘制，条长表示 dB。
- `figures/eq-routing-detour.svg`、`figures/eq-bend-budget.svg` 按正文图片 title 中的 LaTeX 源式生成可编辑公式。

本篇原创解读、示意和自制图表按本库 CC BY-NC 4.0 使用。第三方模型和数据沿用各自权利条件。论文和机构页面用于文献引用。图内使用 MiSans，公式使用衬线数学字形，字体及品牌件的条件见[授权说明](../../../docs/rights.md)。
