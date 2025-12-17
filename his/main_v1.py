import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib import font_manager
import matplotlib.pyplot as plt

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

font_name = 'Maple Mono NF CN' 

# -------------------- 步骤 1: 查找字体文件路径 --------------------
try:
    # 尝试根据名称查找字体路径
    font_path = fm.findfont(fm.FontProperties(family=font_name))
except:
    # 如果找不到，可能会使用 Matplotlib 默认字体并给出警告
    print(f"警告：Matplotlib 无法通过名称找到字体 '{font_name}'，请确保已安装。")
    # 可以手动指定路径，例如：font_path = '/path/to/your/MapleMonoNFCNDownload.ttf'

# -------------------- 步骤 2: 全局配置 Matplotlib --------------------

# 1. 设置中文字体系列
plt.rcParams['font.family'] = [font_name] 

# 2. 解决负号 '-' 显示为方块的问题
plt.rcParams['axes.unicode_minus'] = False

# 自动选取系统内的可用中文字体
zh_fonts = [f.name for f in font_manager.fontManager.ttflist if 'SC' in f.name or 'Hei' in f.name]
if zh_fonts:
    plt.rcParams['font.family'] = zh_fonts[0]
    plt.rcParams['axes.unicode_minus'] = False

# 周长固定
def W(L):
    return 11 - L

def A(L):
    return L * W(L)

L_vals = np.linspace(0.5, 10.5, 150)
A_vals = A(L_vals)

fig = plt.figure(figsize=(11, 5))

# 左侧：面积曲线
ax1 = fig.add_subplot(121)
ax1.plot(L_vals, A_vals, color="gray")
point, = ax1.plot([], [], "ro", markersize=8)
vline, = ax1.plot([], [], "b-", linewidth=3)

ax1.set_xlim(0, 11)
ax1.set_ylim(0, max(A_vals) * 1.1)
ax1.set_xlabel("长度 L")
ax1.set_ylabel("面积 A")
ax1.set_title("长方形面积随长的变化")

# 右侧：动态长方形
ax2 = fig.add_subplot(122)
rect = plt.Rectangle((0, 0), 1, 1, fill=True, color="gold")
ax2.add_patch(rect)
ax2.set_xlim(0, 12)
ax2.set_ylim(0, 12)
ax2.set_aspect("equal")
ax2.set_title("长方形实时变化演示")

# 显示动态文字
text_L = ax2.text(0, 11.2, "", fontsize=12)
text_W = ax2.text(0, 10.2, "", fontsize=12)
text_A = ax2.text(0, 9.2, "", fontsize=12)

def update(i):
    L = L_vals[i]
    width = W(L)
    area = A(L)

    # 更新曲线上的点
    point.set_data([L], [area])

    # 更新竖直蓝线（垂线）
    vline.set_data([L, L], [0, area])

    # 更新右侧长方形
    rect.set_width(L)
    rect.set_height(width)

    # 更新文字
    text_L.set_text(f"长度 L = {L:.2f}")
    text_W.set_text(f"宽度 W = {width:.2f}")
    text_A.set_text(f"面积 A = {area:.2f}")

    return point, vline, rect, text_L, text_W, text_A

ani = FuncAnimation(fig, update, frames=len(L_vals), interval=80, blit=True)

plt.tight_layout()
plt.show()
