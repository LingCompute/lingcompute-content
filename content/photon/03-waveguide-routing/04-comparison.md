# 片上布线怎么选？一个交叉，值得绕四个弯吗？

假设要在芯片上把一束 1310 nm 的光从左端送到右端。直走会遇到一个十字交叉，绕过旁边的器件要多走一段直线、多转四个 90° 弯。哪条路能把更多光送到出口？如果出口前还有一根波导贴着它走，邻路又会收到多少光？

![图 1：两图按相同比例绘制，输入和输出对齐。上图圆圈标出主路与器件引线的交叉，下图四段橙色圆弧各转 90°。两条路线在出口前与邻路并行的长度相同。](figures/01-application.svg)

前三篇的四份 Notebook 恰好能回答这个问题的不同部分。先看主路的插入损耗（插损），它衡量从输入到指定输出损失了多少功率。再看串扰，它衡量另一个端口收到多少光。两项都用 dB 表示，读数时却要找不同的端口。

## 一个交叉能换几个弯

余弦交叉的四条臂在路口附近逐渐展宽，让入射光穿过侧壁中断的区域后仍能接入对面的波导。1310 nm 时，直行端的净通量约为入射功率的 96.0%，对应 **0.176 dB 插损**。对图 1 的绕行路线来说，这就是省下一个交叉后可用的预算。[余弦交叉 Notebook](https://www.lingcompute.com/photon/learning-center/examples/notebooks/WaveguideCrossing)

把两条路线共有的部分扣掉。假设四个新增弯道相同、彼此独立，直段每单位长度的损耗为 α，器件参考面以外新增的直段总长为 ΔL。用相同的端口模式和参考面取数，绕行路线的插损更小，需要满足

<p class="eq"><img src="figures/eq-routing-detour.svg" alt="附加直段的传播损耗与四个弯的插损之和，小于单个交叉的插损。" title="\alpha\,\Delta L+4\,\mathrm{IL}_{90}<\mathrm{IL}_{\times}"></p>

**每个弯最多能花多少？** 即使多出的直段损耗可以忽略，单弯也要低于约 **0.044 dB**。直段越长，留给每个弯的余量越小。要决定是否绕行，还得查同一工艺、同一截面在 **1310 nm** 的单弯插损。如果出口只接收基模，交叉和弯道都应按出口基模功率重取。

弯道 Notebook 演示了怎样取这个数。它让两个 90° 弯占用相同的 4 μm 有效半径，比较出口基模。**在 1550 nm**，圆弧弯和 Euler 弯的单弯插损分别约为 0.0200 dB 和 0.0081 dB。Euler 弯让曲率在入口逐渐增大、出口逐渐减小，最紧处半径为 2.95 μm。选用它时，版图既要放得下，也要满足工艺对局部弯曲半径的要求。[弯道 Notebook](https://www.lingcompute.com/photon/learning-center/examples/notebooks/EulerWaveguideBend)

<p class="eq"><img src="figures/eq-bend-budget.svg" alt="独立且相同的弯道串联，累计插损约等于弯数乘以单弯插损，插损均以 dB 表示。" title="\mathrm{IL}_{N}\approx N\,\mathrm{IL}_{1}"></p>

![图 2：按 1550 nm 的未取整读数估算，100 个独立的圆弧弯损耗约 2.00 dB，换成 Euler 弯约 0.81 dB。两条路线只计弯道。](figures/20-loss-budget.svg)

## 邻路会收到哪些光

在十字交叉处，先看从侧臂出去的功率。余弦交叉在 1310 nm 的单侧串扰为 −27.89 dB，分子是一个侧臂的净通量，分母是直行端的净通量。第二份交叉 Notebook 用长方孔和方孔排成的亚波长阵列引导光穿过路口，输出波导可以支持多个模式。要给这个交叉定串扰指标，还得说明接收端能收哪些模式。[余弦交叉 Notebook](https://www.lingcompute.com/photon/learning-center/examples/notebooks/WaveguideCrossing) · [孔阵交叉 Notebook](https://www.lingcompute.com/photon/learning-center/examples/notebooks/SWGWaveguideCrossing)

以 1950 nm 的孔阵为例，送入 TE₀ 基模，直行 TE₀ 插损为 0.461 dB。假设单侧串扰上限是 −40 dB，只取侧臂和直行端各自的 TE₀，算得 **−42.66 dB**，在限值以内。若两端都先把记录到的三个模式功率相加，再求侧臂与直行端的比值，得到 **−39.92 dB**，略高于限值。同一次仿真，仅改变接收模式的范围，判断就变了。

图 1 右侧的风险又不同。两条波导即使没有相交，延伸到芯外的场也能沿并行段持续耦合。第三篇固定芯间净距 550 nm、并行长度 100 μm，在出口取邻路与主路的基模功率比。1550 nm 时，裸波导为 −11.06 dB，加入细栅包层后降到 **−63.84 dB**。如果要求整个 1500–1600 nm 波段都低于 −40 dB，细栅在 1600 nm 的读数 **−35.83 dB** 已经超限。设计允许时，可把两条线提前分开，再按新的并行长度检查全带串扰。[并行串扰 Notebook](https://www.lingcompute.com/photon/learning-center/examples/notebooks/ZeroCrossTalkTE)

## 工艺库和实测能补上哪些数

**先查长度的代价。** AIM Photonics 公布的 Spark 元件库列有直波导、90° 弯和 S 弯。在 1000–1300 nm 波段，目录给出的传播损耗为 0.2–0.5 dB/cm。按这个范围估算，2 mm 直段就要分去 **0.04–0.10 dB**。回到开头的 1310 nm 选线，已经超出这组数据的适用范围，需要另查目标工艺的传播损耗和单弯模型。[Spark 元件库](https://www.aimphotonics.com/spark-photonics-component-library)

**再查交叉的占位。** Chandran 等人在 GlobalFoundries 45 CLO 硅光平台做了两种尺寸的余弦交叉。较大版型的锥长为 5.3 μm，接入中心方块处全宽为 1.1 μm，与本期余弦 Notebook 的这两项尺寸一致。论文给出了两种版型的芯片实测结果。[原论文表 1、表 2](https://opg.optica.org/ol/abstract.cfm?uri=ol-45-22-6230)

| 交叉占位 | 实测插损 | 实测串扰 |
| --- | --- | --- |
| 4.7 × 4.7 μm² | 0.197 ± 0.017 dB | < −35 dB |
| 11.7 × 11.7 μm² | 0.138 ± 0.058 dB | < −40 dB |

较大版型用了约 **6.2 倍面积**，平均插损少了约 **0.06 dB**。若交叉周围已经排满波导，这多出的空间可能迫使邻线改道。若一条主路串了很多个交叉，每处省下的插损又会累积。图纸上要留多少面积，可以和链路里能省多少 dB 放在一起权衡。[Chandran 等，Optics Letters](https://opg.optica.org/ol/abstract.cfm?uri=ol-45-22-6230)

最后查图形能否加工。孔阵周期有 250 nm，孔的短边却只有 75 nm。并行波导之间的硅栅更窄，栅条和缝隙各为 50 nm。把这些尺寸分别对照目标工艺设计套件（PDK）的层定义、最小线宽和间距规则，才能判断原例的版图能否直接画进去。[AIM Photonics PDK 说明](https://www.aimphotonics.com/pdk)

回到开头，在 1310 nm 取得同一工艺下的弯道和直段损耗，就能用 **0.176 dB** 这笔预算判断四个弯值不值得绕。随后沿候选路线走到每个邻路接收端，按实际接收模式核对工作波段里最差的串扰。有多处漏光进入同一个端口时，还要考虑各路光的相位，直接相加串扰的 dB 值会算错。
