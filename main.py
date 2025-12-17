import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib import gridspec

font_name = 'Maple Mono NF CN' 

plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['figure.facecolor'] = '#f8f9fa'
plt.rcParams['axes.facecolor'] = 'white'
plt.rcParams['axes.edgecolor'] = '#dee2e6'
plt.rcParams['axes.linewidth'] = 1.2

plt.rcParams['font.family'] = [font_name] 
plt.rcParams['axes.unicode_minus'] = False

P = 22  # 周长固定为22米

# 周长固定：2(L + W) = 22，所以 L + W = 11
def GET_L(W):
    return 11 - W

def GET_A(W):
    return GET_L(W) * W

# 计算最值
# A(W) = (11 - W) * W = 11W - W²
# 求导：A'(W) = 11 - 2W = 0，所以 W = 5.5 时面积最大
W_max = 5.5
L_max = GET_L(W_max)
A_max = GET_A(W_max)

# 动画以宽度变化为准，步长1，从1到5
W_vals = np.arange(1, 6, 1)  # [1, 2, 3, 4, 5]
A_vals = GET_A(W_vals)

# 创建图形，使用更现代的配色
fig = plt.figure(figsize=(15, 7.5), facecolor='#f8f9fa')
fig.suptitle('长方形面积可视化', fontsize=16, fontweight='bold', y=0.98, color='#2c3e50')

# 使用4格布局：左侧占据全部左侧，右侧上下两格
gs = gridspec.GridSpec(2, 2, width_ratios=[2, 1], height_ratios=[1, 1], figure=fig)

# 左侧：动态长方形（占据全部左侧）
ax2 = fig.add_subplot(gs[:, 0])
# 创建带边框和阴影效果的长方形（初始颜色为黄色）
rect = plt.Rectangle((0, 0), 1, 1, fill=True, 
                     facecolor='#fff9c4', edgecolor='#f39c12', 
                     linewidth=3, alpha=0.8, zorder=2)
ax2.add_patch(rect)

# 添加中心点标记
center_point, = ax2.plot([], [], "o", markersize=8, color='#e74c3c', 
                         markeredgecolor='white', markeredgewidth=2, zorder=3)

# 添加周长标注线（用于显示周长）
perimeter_lines = []  # 存储四条边的标注线
perimeter_annotations = []  # 存储周长标注文字
for i in range(4):
    line, = ax2.plot([], [], linewidth=2, color='#f39c12', 
                     alpha=0.6, linestyle='--', zorder=1)
    perimeter_lines.append(line)
    # 为每条边添加标注
    annotation = ax2.text(0, 0, "", fontsize=12, color='#e67e22', 
                         fontweight='bold', ha='center', va='center',
                         bbox=dict(boxstyle='round,pad=0.3', facecolor='white', 
                                  edgecolor='#f39c12', alpha=0.8))
    perimeter_annotations.append(annotation)

ax2.set_xlim(-1, 12)
ax2.set_ylim(-2, 10)  # 往下移动绘图区域
# 设置右侧坐标轴刻度步长为1
ax2.set_xticks(np.arange(-1, 13, 1))
ax2.set_yticks(np.arange(-2, 11, 1))
ax2.set_aspect("equal")
ax2.set_title("长方形实时变化演示", fontsize=17, fontweight='bold', pad=15, color='#2c3e50')
ax2.set_xlabel("宽度方向", fontsize=14, fontweight='bold', color='#7f8c8d')
ax2.set_ylabel("长度方向", fontsize=14, fontweight='bold', color='#7f8c8d')

# 美化右侧坐标轴
ax2.grid(True, linestyle='--', linewidth=0.8, alpha=0.4, color='#ecf0f1')
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.spines['left'].set_color('#bdc3c7')
ax2.spines['bottom'].set_color('#bdc3c7')
ax2.set_facecolor('#fafafa')

# 显示动态文字，使用更美观的样式（字体缩小2码）
text_box = dict(boxstyle='round,pad=0.8', facecolor='white', edgecolor='#3498db', 
                linewidth=2, alpha=0.9)

text_W = ax2.text(0.1, 9.5, "", fontsize=13, fontweight='bold', 
                  color='#2c3e50', bbox=text_box, ha='left')

text_L = ax2.text(
    0.1,                    # 参数1: x - 文字在x轴的位置（坐标0.5）
    8.5,                    # 参数2: y - 文字在y轴的位置（坐标9.5）
    "",                     # 参数3: s - 文字内容（初始为空字符串，会在update函数中更新）
    fontsize=13,            # 参数4: fontsize - 字体大小（13号字体）
    fontweight='bold',      # 参数5: fontweight - 字体粗细（'bold'=粗体）
    color='#2c3e50',        # 参数6: color - 文字颜色（深灰色）
    bbox=text_box,          # 参数7: bbox - 文字周围的边框样式（白色背景，蓝色边框）
    ha='left'               # 参数8: ha - 水平对齐方式（'left'=左对齐）
)

area_box = dict(boxstyle='round,pad=0.8', facecolor='#fff9e6', edgecolor='#f1c40f', 
                linewidth=2, alpha=0.9)
text_A = ax2.text(0.1, 7.5, "", fontsize=13, fontweight='bold', 
                  color='#f39c12', bbox=area_box, ha='left')

# 右侧：面积曲线（点，右下角）
ax1 = fig.add_subplot(gs[1, 1])
# 绘制所有点（初始为灰色）
all_points, = ax1.plot(W_vals, A_vals, "o", markersize=10, color='#95a5a6', 
                       markeredgecolor='white', markeredgewidth=1.5, zorder=3, label='面积点')
# 动态点（当前点），使用更醒目的颜色和大小
point, = ax1.plot([], [], "o", markersize=12, color='red', 
                  markeredgecolor='white', markeredgewidth=2, zorder=5, label='当前点')
# 已访问的点（红色）
visited_points, = ax1.plot([], [], "o", markersize=10, color='red', 
                           markeredgecolor='white', markeredgewidth=1.5, zorder=4, label='已访问点')
# 垂直线，使用渐变色
vline, = ax1.plot([], [], "-", linewidth=2.5, color='#e67e22', alpha=0.7, zorder=4, label='垂直线')
# 水平线（横轴），显示当前点的横坐标
hline, = ax1.plot([], [], "-", linewidth=2.5, color='#e67e22', alpha=0.7, zorder=4, label='横轴')

ax1.set_xlim(0, 7)
ax1.set_ylim(0, max(A_vals) * 1.1)
# 设置x轴（宽度W）刻度步长为1
ax1.set_xticks(np.arange(0, 8, 1))
ax1.set_xlabel("宽度 W (米)", fontsize=11, fontweight='bold', color='#34495e')
ax1.set_ylabel("面积 A (平方米)", fontsize=11, fontweight='bold', color='#34495e')
ax1.set_title(f"面积随宽度变化曲线 (周长 P = {P}米)", fontsize=13, fontweight='bold', pad=15, color='#2c3e50')

# 美化网格和边框
ax1.grid(True, linestyle='--', linewidth=0.8, alpha=0.6, color='#bdc3c7')
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.spines['left'].set_color('#95a5a6')
ax1.spines['bottom'].set_color('#95a5a6')

def update(i):
    width = W_vals[i]
    L = GET_L(width)
    area = GET_A(width)

    # 将当前点添加到已访问点列表（红色，包括当前点）
    visited_w = W_vals[:i+1].tolist()
    visited_a = A_vals[:i+1].tolist()
    visited_points.set_data(visited_w, visited_a)
    
    # 更新曲线上的点（当前点）
    point.set_data([width], [area])

    # 更新竖直蓝线（垂线）
    vline.set_data([width, width], [0, area])
    # 更新水平线（横轴）
    hline.set_data([0, width], [area, area])

    # 更新右侧长方形
    # 计算居中位置（往下移动）
    center_x = (12 - width) / 2
    center_y = (10 - L) / 2 - 1  # 往下移动1个单位
    rect.set_x(center_x)
    rect.set_y(center_y)
    rect.set_width(width)
    rect.set_height(L)
    
    max_area = max(A_vals)
    color_intensity = area / max_area
    r = int(255 - (255 - 249) * color_intensity)
    g = int(249 - (249 - 168) * color_intensity)
    b = int(196 - (196 - 37) * color_intensity)
    rect.set_facecolor(f'#{r:02x}{g:02x}{b:02x}')
    
    # 更新中心点
    center_point.set_data([center_x + width/2], [center_y + L/2])
    
    # 更新周长标注线（在长方形周围显示）
    # 上边
    perimeter_lines[0].set_data([center_x, center_x + width], [center_y + L + 0.3, center_y + L + 0.3])
    perimeter_annotations[0].set_position((center_x + width/2, center_y + L + 0.5))
    perimeter_annotations[0].set_text(f"W={width:.1f}")
    # 右边
    perimeter_lines[1].set_data([center_x + width + 0.3, center_x + width + 0.3], [center_y, center_y + L])
    perimeter_annotations[1].set_position((center_x + width + 0.5, center_y + L/2))
    perimeter_annotations[1].set_text(f"L={L:.1f}")
    # 下边
    perimeter_lines[2].set_data([center_x, center_x + width], [center_y - 0.3, center_y - 0.3])
    perimeter_annotations[2].set_position((center_x + width/2, center_y - 0.5))
    perimeter_annotations[2].set_text(f"W={width:.1f}")
    # 左边
    perimeter_lines[3].set_data([center_x - 0.3, center_x - 0.3], [center_y, center_y + L])
    perimeter_annotations[3].set_position((center_x - 0.5, center_y + L/2))
    perimeter_annotations[3].set_text(f"L={L:.1f}")

    # 更新文字，使用更美观的格式（显示整数）
    text_W.set_text(f"宽度 W = {width:.1f} 米")
    text_L.set_text(f"长度 L = {L:.1f} 米")
    text_A.set_text(f"面积 A = {area:.2f} 平方米")
    
    text_A.set_color('#f39c12')
    text_A.set_bbox(dict(boxstyle='round,pad=0.8', facecolor='#fff9e6', 
                        edgecolor='#f1c40f', linewidth=2, alpha=0.9))

    # 保存当前帧为图片（在blit模式下需要先完整绘制）
    fig.canvas.draw()
    plt.savefig(f'step_{i+1}_W{width:.0f}.png', dpi=200, bbox_inches='tight')

    return (point, vline, hline, rect, center_point, text_L, text_W, text_A, 
            *perimeter_lines, *perimeter_annotations, visited_points, all_points)

ani = FuncAnimation(
    fig,                    # 参数1: fig - 要绘制动画的图形对象
    update,                 # 参数2: func - 更新函数，每一帧都会调用这个函数
    frames=len(W_vals),     # 参数3: frames - 动画帧数，以宽度变化为准
    interval=2000,           # 参数4: interval - 每帧之间的时间间隔（毫秒），100ms = 0.1秒/帧
    blit=True,              # 参数5: blit - 是否使用blitting优化（True=更快，只重绘变化部分）
    repeat=True             # 参数6: repeat - 是否循环播放（True=无限循环，False=只播放一次）
)

plt.tight_layout(rect=[0, 0, 1, 0.96])
# 导出为MP4
plt.show()
# ani.save('长方形面积可视化.mp4', writer='ffmpeg', fps=0.5, bitrate=1500, dpi=200)
