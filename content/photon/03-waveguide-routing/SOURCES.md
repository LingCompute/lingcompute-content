# 片上布线 · 来源与取数说明

## 平行波导串扰

本篇解读 [ZeroCrossTalkTE Notebook](https://www.lingcompute.com/photon/learning-center/examples/notebooks/ZeroCrossTalkTE)。制作时核对的原始 Notebook SHA256 为 `cadc2cee692b6b0795b87924b5cfdcba6a70fbe42984f62a831fbaad379b3971`。单元号从 0 开始，计入 Markdown 单元。倏逝场耦合的背景引用分光系列[《两条波导靠得够近，光就自己换手》](https://mp.weixin.qq.com/s/ZJJI_X8RcEMO1EbkPC_olQ)。不同场分量的耦合贡献在特定波长接近抵消，是 [Mia 等发表于 Optica 的原论文](https://doi.org/10.1364/OPTICA.394987) 对各向异性包层的解释。

- 单元 7–13 建立裸波导和细栅版图。两者均用 450 × 220 nm 硅芯，净距 550 nm、中心距 1.00 μm、平行段长 100 μm。三组硅栅各有五条，条宽 50 nm，周期 100 nm。
- 单元 15–19 放置 TE 基模光源、`I1` 和 `I2` 监视器并检查网格。单元 25、29、33 比较完整器件的出口。分别取 `I2` 负向和 `I1` 正向基模振幅的模平方，计算邻路与主路功率比的 10 倍常用对数。
- 两份本地结果 `xtalk-ref.hdf5` 和 `xtalk-eskid.hdf5` 均保留引出弯道。按 1500–1600 nm 的 101 个等间隔波长采样直接取数，1550 nm 的串扰分别为 −11.06、−63.84 dB。细栅模型的最低采样值为 1547 nm 的 −85.56 dB，带内最差值为 1600 nm 的 −35.83 dB。本文未新增云端求解，也未做网格、时长与加工偏差扫描。

## 随文素材

| 素材 | 制作与依据 |
| --- | --- |
| `figures/17-cladding-geometry.svg` | 依据两份版图自绘端口俯视图和横截面，标注波导及细栅尺寸。截面按材料折射率区分硅 3.43、二氧化硅 1.444 和空气 1。 |
| `figures/18-cladding-fields.png` | 用 Tidy3D 按两份 HDF5 场监视器的实际坐标绘制 1550 nm 电场幅值，截取 x = 46–53 μm、y = −1.7 至 +1.7 μm 的 z = 0 中面。两图横纵等比例，共用 0–80 的 jet 线性色标（任意单位）。白线取自各自模型的硅结构与该平面的相交轮廓。 |
| `figures/19-cladding-spectra.svg` | 用两份结果的全部波长采样绘制单侧串扰谱，标出 1550 nm 处的读数及细栅模型的最低和最差采样点。 |
| `figures/eq-crosstalk.svg` | 由 Markdown 图片 title 内的 LaTeX 源式生成可编辑公式图。 |
| `video/xtalk-ref-GUI-3D-crop.gif`、`video/xtalk-eskid-GUI-3D-crop.gif` | 取自两份仿真结果的 Tidy3D GUI 导出，展示 1550 nm、z = 0 的 Re(Ey) 单频相位动画。裁边后保留原帧序和色标。 |
| `qr/03-crosstalk.png` | 复用制作稿中本案例的学习中心二维码，目标见 series.json 的 case.url。 |

本篇原创解读、示意和自制图表按本库 CC BY-NC 4.0 使用。案例几何、第三方数据和软件界面沿用各自权利条件。图内文字使用 MiSans，公式使用衬线数学字形，字体和品牌件的条件见[授权说明](../../../docs/rights.md)。
