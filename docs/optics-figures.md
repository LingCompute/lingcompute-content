# 光学文章制图工具

制图遵循[公众号版式规范](wechat-template.md#七配图)。这里只说明如何运行工具。沿用[仓库环境](../README.md)，从仓库根目录执行。可选的 Matplotlib 只用于制作，发布构建不需要它或原始仿真文件。

```sh
python -m pip install -r requirements-optics.txt
python tools/fonts.py
```

## 公式

独立公式在 Markdown 的 `p.eq` 里保存 LaTeX 源式和可读中文。使用 Mathtext 支持的语法，省略两端的美元符号。公式为衬线数学字形。简单行内量仍可用上下标。下面是已有稿件的例子。

```html
<p class="eq"><img src="figures/eq-bend-budget.svg" alt="独立且相同的弯道串联，累计插损约等于弯数乘以单弯插损，插损均以 dB 表示。" title="\mathrm{IL}_{N}\approx N\,\mathrm{IL}_{1}"></p>
```

```sh
python -m tools.render_equations content/photon/03-waveguide-routing --check
```

换成目标系列或单篇 Markdown 路径。首次制作或修改公式时去掉 `--check`，按 `figures/eq-名称.svg` 写入同系列源图。一个文件名对应一组原式和替代文字。再次加上 `--check` 可逐字节核对。公式过长先拆成有意义的步骤并复查手机字号。

## 结构、尺寸和曲线

下面的数值仅用于演示接口。请在自己的制作脚本中换成原例数据，给出真实单位并记录依据。示例输出只放本地 `build/`。确认图文后将选用的源图放进系列 `figures/`。

```python
from pathlib import Path
from matplotlib.patches import Rectangle
from tools.figure_style import panels, index_color, dimension, zoom, curves, save

Path("build").mkdir(exist_ok=True)
fig, (overview, detail) = panels(2, height=2.3)
for ax in (overview, detail):
    ax.set_aspect("equal")
    ax.axis("off")
    for y, n in [(0, 3.45), (1, 2.6)]:
        ax.add_patch(Rectangle((0, y), 8, 0.45, facecolor=index_color(n, 1, 3.45)))
overview.set(xlim=(-0.3, 8.3), ylim=(-0.4, 2.5))
dimension(overview, (0, 1.45), (8, 1.45), "8 μm", offset=0.35)
zoom(detail, (2, 6, -0.1, 1.55), overview=overview)
dimension(detail, (4, 0.45), (4, 1), "550 nm", pad=46, horizontal=True)
save(fig, "build/geometry.svg")

fig, (ax,) = panels(height=3.4)
curves(ax, [1500, 1550, 1600], {"方案 A": [0.20, 0.12, 0.14], "方案 B": [0.25, 0.20, 0.18]},
       xlabel="波长 (nm)", ylabel="插损 (dB)")
save(fig, "build/loss.svg")
```

- `panels` 默认纵排。需要并排时设 `columns=2`。同量纲谱线可用 `sharex=True`。同尺度结构对照还要锁定相同物理范围、比例和端口。总图与局部放大图使用独立坐标轴。
- `dimension` 两端与偏移量使用数据单位，正偏移沿起点指向终点的左法线，`pad` 为文字到线的点距。请给尺寸线留空白。若尺寸线太短，用 `horizontal=True` 横排文字，增大 `pad` 把标签移到外侧，或另画细节。
- `index_color` 接受可比的实折射率及统一上下限。图注标明对应波长、偏振和材料或局部等效值。仅展示分类时改用明确图例。
- `curves` 接受一至四条共用横轴的序列。输入前成对排序，保留采样。遇到不同分母或量纲，分面画并说明区别。检查长图例和刻度。
- `save` 使用本地 MiSans 字重。SVG 导出保留文本并通过仓库验证器，含栅格的场图导出 PNG。脚本里用普通文字和 Unicode 单位，独立公式用上面的公式工具。

## 局部场图与共用色标

以下函数接收两份已经读取的切面。每份为 `(x, y, values, outlines)`，平面坐标单位为 μm。先按监视器标签挑选频率和切面，若场分量采样位置不同，先共点插值。传入实标量数组，形状为 `(len(x), len(y))`。用命名维度确认轴序，即使数组是方阵也要检查。轮廓是一组来自同一切面的折线，每条由有序坐标对组成，闭合时重复起点。没有几何证据时留空，并说明原因。

```python
from matplotlib.colors import Normalize
from tools.figure_style import panels, field_panel, save

def compare_fields(first, second, bounds, maximum, output):
    fig, axes = panels(2, height=3.4, sharex=True, sharey=True)
    norm = Normalize(0, maximum)
    for ax, record, title in zip(axes, (first, second), ("参考结构", "修改结构")):
        x, y, values, outlines = record
        mesh = field_panel(ax, x, y, values, norm=norm, outlines=outlines, bounds=bounds)
        ax.set_title(title, fontsize=17)
        ax.set_ylabel("y (μm)", fontsize=15)
        ax.tick_params(labelsize=14)
    axes[-1].set_xlabel("x (μm)", fontsize=15)
    bar = fig.colorbar(mesh, ax=axes, orientation="horizontal", aspect=30)
    bar.set_label("电场幅值 |E|（任意单位）", fontsize=15)
    bar.ax.tick_params(labelsize=14)
    save(fig, output)
```

`bounds` 按 `(xmin, xmax, ymin, ymax)` 指定。选择能检验物理解释的范围，检查裁切和色标饱和。比较前确认场量定义、入射归一化与单位一致。相位或有符号量按版式规范另选 `cmap`、范围和图注，不能直接复用幅值示例。
