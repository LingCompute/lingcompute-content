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
