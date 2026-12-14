# 片上布线 · 来源与取数说明

## 卷末总结 · 一个交叉，值得绕四个弯吗？

本篇从四份 Notebook 的已保存结果取数。单元编号按原始 Notebook 的 cells 数组从 0 开始，计入 Markdown 单元。图 1 中的两条完整路线用于说明预算，未对它们另行仿真。

| 案例 | 取数位置及口径 |
| --- | --- |
| [圆弧弯和 Euler 弯](https://www.lingcompute.com/photon/learning-center/examples/notebooks/EulerWaveguideBend) | 单元 3–10 给出占位和中心线，25、29、33 比较出口基模功率。对 100 点损耗谱按波长插值，两种弯在 1550 nm 的单弯插损分别为 0.019954、0.008142 dB。图 2 按各自未取整读数乘以 100，假设各弯独立。 |
| [余弦交叉](https://www.lingcompute.com/photon/learning-center/examples/notebooks/WaveguideCrossing) | 单元 3、6 定义截面与锥形，8、18 对应两个通量监视器和谱。1310 nm 以直行净通量与入射功率之比计算插损，得到 0.175595 dB。以 +y 单侧净通量除以直行净通量，串扰为 −27.89 dB。 |
| [孔阵交叉](https://www.lingcompute.com/photon/learning-center/examples/notebooks/SWGWaveguideCrossing) | 单元 10、20–25 给出孔阵参数，31–37、49–50 给出模式和激励。卷末取 TE₀ 入射，对 1950 nm 的 dB 谱插值，直行基模插损为 0.461 dB。单侧串扰取侧臂与直行端各自的前向基模功率比，得到 −42.66 dB。两端分别在功率域加总 TE₀、TE₁、TE₂ 再比，得到 −39.92 dB。 |
| [并行波导](https://www.lingcompute.com/photon/learning-center/examples/notebooks/ZeroCrossTalkTE) | 单元 7–13 定义几何，15–19、25、29、33 对应端口和后处理。取邻路 I2 负向与主路 I1 正向基模功率比，包含两端引线。1500–1600 nm 共 101 个波长样点，1550 nm 裸波导与细栅分别为 −11.06、−63.84 dB，细栅在 1600 nm 为 −35.83 dB。 |

绕行算例在新增直段损耗可忽略时，将 1310 nm 的余弦交叉插损除以 4，得到约 0.0439 dB 的单弯预算上限。1550 nm 的弯道读数只用于同波长的弯道对照。文中 −40 dB 为说明接收模式和带宽影响而设的串扰上限。

## 行业数据

- AIM Photonics 的 Spark 元件目录给出 1000–1300 nm 波导传播损耗 0.2–0.5 dB/cm。以 2 mm 直段为例，乘以 0.2 cm 得 0.04–0.10 dB。PDK 说明用于核对设计指南、设计规则检查文件和元件库的覆盖范围。资料核对日期为 2026-12-14。[Spark 元件目录](https://www.aimphotonics.com/spark-photonics-component-library) · [PDK 说明](https://www.aimphotonics.com/pdk)
- Chandran 等在 GlobalFoundries 45 CLO 平台的两种交叉几何见表 1，芯片实测见表 2。较大版型与较小版型的占位面积比为 (11.7/4.7)²，约 6.2，平均插损相差 0.059 dB。文中实测表格保留原文给出的散布及串扰上限。[Optics Letters 45, 6230–6233 (2020)](https://opg.optica.org/ol/abstract.cfm?uri=ol-45-22-6230)

## 随文素材

- `figures/01-application.svg` 为原创同尺度布线示意，复用器件、引线、并行段及端口位置，分别标出一个同层交叉与绕行新增的四个 90° 弯。
- `figures/20-loss-budget.svg` 按 1550 nm 的累计弯道损耗估算绘制，条长表示 dB。
- `figures/eq-routing-detour.svg`、`figures/eq-bend-budget.svg` 按正文图片 title 中的 LaTeX 源式生成可编辑公式。

本篇原创解读、示意和自制图表按本库 CC BY-NC 4.0 使用。第三方模型和数据沿用各自权利条件。论文和机构页面用于文献引用。图内使用 MiSans，公式使用衬线数学字形，字体及品牌件的条件见[授权说明](../../../docs/rights.md)。
