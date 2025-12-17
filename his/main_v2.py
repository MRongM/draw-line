import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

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
def W(L):
    return 11 - L

def A(L):
    return L * W(L)

# 计算最值
# A(L) = L * (11 - L) = 11L - L²
# 求导：A'(L) = 11 - 2L = 0，所以 L = 5.5 时面积最大
L_max = 5.5
W_max = W(L_max)
A_max = A(L_max)

# 曲线用连续的点绘制（保持曲线平滑）
L_vals_curve = np.linspace(1, 6, 300)
A_vals_curve = A(L_vals_curve)

# 左侧：小数点从1到5.5，步长0.5
L_vals_left = np.arange(1, 6, 0.5)  # [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5]
# 右侧：整数从1到5，步长1
L_vals_right = np.arange(1, 6, 1)  # [1, 2, 3, 4, 5]
# 总帧数：左侧10帧
total_frames = len(L_vals_left)

# 创建图形，使用更现代的配色（全屏尺寸：16:9比例）
fig = plt.figure(figsize=(19.2, 10.8), facecolor='#f8f9fa')
fig.suptitle('长方形面积可视化', fontsize=17, fontweight='bold', y=0.98, color='#2c3e50')

# 左侧：动态长方形（和右侧一致）
ax1 = fig.add_subplot(121)
# 创建带边框和阴影效果的长方形（初始颜色为黄色）
rect1 = plt.Rectangle((0, 0), 1, 1, fill=True, 
                     facecolor='#fff9c4', edgecolor='#f39c12', 
                     linewidth=3, alpha=0.8, zorder=2)
ax1.add_patch(rect1)

# 预先创建网格线（最多6x6的网格）
grid_lines_v1 = []  # 垂直网格线
grid_lines_h1 = []  # 水平网格线
max_grid_size1 = 6
for i in range(max_grid_size1 + 1):
    line_v, = ax1.plot([], [], '-', linewidth=0.8, color='white', alpha=0.6, zorder=3, visible=False)
    grid_lines_v1.append(line_v)
for i in range(max_grid_size1 + 1):
    line_h, = ax1.plot([], [], '-', linewidth=0.8, color='white', alpha=0.6, zorder=3, visible=False)
    grid_lines_h1.append(line_h)

# 添加中心点标记
center_point1, = ax1.plot([], [], "o", markersize=8, color='#e74c3c', 
                         markeredgecolor='white', markeredgewidth=2, zorder=3)

# 添加周长标注线（用于显示周长）
perimeter_lines1 = []  # 存储四条边的标注线
perimeter_annotations1 = []  # 存储周长标注文字
for i in range(4):
    line, = ax1.plot([], [], linewidth=2, color='#f39c12', 
                     alpha=0.6, linestyle='--', zorder=1)
    perimeter_lines1.append(line)
    # 为每条边添加标注
    annotation = ax1.text(0, 0, "", fontsize=8, color='#e67e22', 
                         fontweight='bold', ha='center', va='center',
                         bbox=dict(boxstyle='round,pad=0.3', facecolor='white', 
                                  edgecolor='#f39c12', alpha=0.8))
    perimeter_annotations1.append(annotation)

ax1.set_xlim(-1, 16)
ax1.set_ylim(-2, 16)  # 往下移动绘图区域
# 设置左侧坐标轴刻度，x轴显示小数（步长为1），显示到15
ax1.set_xticks(np.arange(0, 16, 1))
ax1.set_yticks(np.arange(0, 16, 1))
# 移除坐标轴数字显示
ax1.set_xticklabels([])
ax1.set_yticklabels([])
ax1.set_aspect("equal")
ax1.set_title("长方形实时变化演示（小数）", fontsize=13, fontweight='bold', pad=15, color='#2c3e50')
ax1.set_xlabel("宽度方向", fontsize=11, color='#7f8c8d')
ax1.set_ylabel("长度方向", fontsize=11, color='#7f8c8d')

# 美化左侧坐标轴
ax1.grid(True, linestyle='--', linewidth=0.8, alpha=0.4, color='#ecf0f1')
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.spines['left'].set_color('#bdc3c7')
ax1.spines['bottom'].set_color('#bdc3c7')
ax1.set_facecolor('#fafafa')

# 显示动态文字
text_box1 = dict(boxstyle='round,pad=0.8', facecolor='white', edgecolor='#3498db', 
                linewidth=2, alpha=0.9)
text_L1 = ax1.text(0.1, 9.5, "", fontsize=9, fontweight='bold', 
                  color='#2c3e50', bbox=text_box1, ha='left')
text_W1 = ax1.text(0.1, 8.5, "", fontsize=9, fontweight='bold', 
                  color='#2c3e50', bbox=text_box1, ha='left')
area_box1 = dict(boxstyle='round,pad=0.8', facecolor='#fff9e6', edgecolor='#f1c40f', 
                linewidth=2, alpha=0.9)
text_A1 = ax1.text(0.1, 7.5, "", fontsize=9, fontweight='bold', 
                  color='#f39c12', bbox=area_box1, ha='left')

# 右侧：动态长方形
ax2 = fig.add_subplot(122)
# 创建带边框和阴影效果的长方形（初始颜色为黄色）
rect = plt.Rectangle((0, 0), 1, 1, fill=True, 
                     facecolor='#fff9c4', edgecolor='#f39c12', 
                     linewidth=3, alpha=0.8, zorder=2)
ax2.add_patch(rect)

# 预先创建网格线（最多10x10的网格）
grid_lines_v = []  # 垂直网格线
grid_lines_h = []  # 水平网格线
max_grid_size = 10
for i in range(max_grid_size + 1):
    line_v, = ax2.plot([], [], '-', linewidth=0.8, color='white', alpha=0.6, zorder=3, visible=False)
    grid_lines_v.append(line_v)
for i in range(max_grid_size + 1):
    line_h, = ax2.plot([], [], '-', linewidth=0.8, color='white', alpha=0.6, zorder=3, visible=False)
    grid_lines_h.append(line_h)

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
    annotation = ax2.text(0, 0, "", fontsize=8, color='#e67e22', 
                         fontweight='bold', ha='center', va='center',
                         bbox=dict(boxstyle='round,pad=0.3', facecolor='white', 
                                  edgecolor='#f39c12', alpha=0.8))
    perimeter_annotations.append(annotation)

ax2.set_xlim(-1, 16)
ax2.set_ylim(-2, 16)  # 往下移动绘图区域
# 设置右侧坐标轴刻度步长为1，显示到15
ax2.set_xticks(np.arange(0, 16, 1))
ax2.set_yticks(np.arange(0, 16, 1))
# 移除坐标轴数字显示
ax2.set_xticklabels([])
ax2.set_yticklabels([])
ax2.set_aspect("equal")
ax2.set_title("长方形实时变化演示（整数）", fontsize=12, fontweight='bold', pad=15, color='#2c3e50')
ax2.set_xlabel("宽度方向", fontsize=9, color='#7f8c8d')
ax2.set_ylabel("长度方向", fontsize=9, color='#7f8c8d')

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
text_L = ax2.text(
    0.1,                    # 参数1: x - 文字在x轴的位置（坐标0.5）
    9.5,                    # 参数2: y - 文字在y轴的位置（坐标9.5）
    "",                     # 参数3: s - 文字内容（初始为空字符串，会在update函数中更新）
    fontsize=9,             # 参数4: fontsize - 字体大小（9号字体）
    fontweight='bold',      # 参数5: fontweight - 字体粗细（'bold'=粗体）
    color='#2c3e50',        # 参数6: color - 文字颜色（深灰色）
    bbox=text_box,          # 参数7: bbox - 文字周围的边框样式（白色背景，蓝色边框）
    ha='left'               # 参数8: ha - 水平对齐方式（'left'=左对齐）
)
# 这个text_L对象用于显示"长度 L = X 米"，会在动画中动态更新
text_W = ax2.text(0.1, 8.5, "", fontsize=9, fontweight='bold', 
                  color='#2c3e50', bbox=text_box, ha='left')
# 面积文本框，使用黄色
area_box = dict(boxstyle='round,pad=0.8', facecolor='#fff9e6', edgecolor='#f1c40f', 
                linewidth=2, alpha=0.9)
text_A = ax2.text(0.1, 7.5, "", fontsize=9, fontweight='bold', 
                  color='#f39c12', bbox=area_box, ha='left')

def update(i):
    # 左侧：使用L_vals_left（小数）
    L_left = L_vals_left[i]
    width_left = W(L_left)
    area_left = A(L_left)
    
    # 右侧：只在特定帧更新（对应整数L值）
    right_idx = i // 2  # 每2帧更新一次右侧
    if right_idx < len(L_vals_right):
        L_right = L_vals_right[right_idx]
    else:
        L_right = L_vals_right[-1]  # 如果超出范围，使用最后一个值
    width_right = W(L_right)
    area_right = A(L_right)

    # 更新左侧长方形
    # 计算居中位置（在新的坐标系中居中，x范围-1到16，y范围-2到16）
    center_x1 = (-1 + 16 - L_left) / 2
    center_y1 = (-2 + 16 - width_left) / 2  # 在新的坐标系中居中
    rect1.set_x(center_x1)
    rect1.set_y(center_y1)
    rect1.set_width(L_left)
    rect1.set_height(width_left)
    
    # 根据面积动态改变颜色（面积越大，颜色越深）
    max_area = max(A_vals_curve)
    color_intensity1 = area_left / max_area
    # 从浅黄到深黄的渐变
    r = int(255 - (255 - 249) * color_intensity1)
    g = int(249 - (249 - 168) * color_intensity1)
    b = int(196 - (196 - 37) * color_intensity1)
    rect1.set_facecolor(f'#{r:02x}{g:02x}{b:02x}')
    
    # 绘制1x1的小方块网格（左侧）
    rows1 = int(width_left)  # 行数（宽度方向）
    cols1 = int(L_left)      # 列数（长度方向）
    
    # 更新垂直网格线（左侧）
    for j in range(len(grid_lines_v1)):
        if j <= cols1:
            x = center_x1 + j
            grid_lines_v1[j].set_data([x, x], [center_y1, center_y1 + width_left])
            grid_lines_v1[j].set_visible(True)
        else:
            grid_lines_v1[j].set_visible(False)
    
    # 更新水平网格线（左侧）
    for j in range(len(grid_lines_h1)):
        if j <= rows1:
            y = center_y1 + j
            grid_lines_h1[j].set_data([center_x1, center_x1 + L_left], [y, y])
            grid_lines_h1[j].set_visible(True)
        else:
            grid_lines_h1[j].set_visible(False)
    
    # 更新中心点（左侧）
    center_point1.set_data([center_x1 + L_left/2], [center_y1 + width_left/2])
    
    # 更新周长标注线（左侧）
    # 动态计算偏移量（基于坐标轴范围）
    x_range = 16 - (-1)  # 17
    y_range = 16 - (-2)  # 18
    offset_line = max(x_range, y_range) * 0.03  # 标注线偏移量：总范围的3%
    offset_label = max(x_range, y_range) * 0.08  # 标注文字偏移量：总范围的8%（上移更多）
    offset_label_horizontal = max(x_range, y_range) * 0.06  # 水平方向标注偏移量：总范围的6%
    
    # 上边（位置稍微偏左，避免与下边重叠）
    perimeter_lines1[0].set_data([center_x1, center_x1 + L_left], [center_y1 + width_left + offset_line, center_y1 + width_left + offset_line])
    perimeter_annotations1[0].set_position((center_x1 + L_left/2 - L_left*0.1, center_y1 + width_left + offset_label))
    perimeter_annotations1[0].set_text(f"L={L_left:.1f}")
    # 右边（位置稍微偏上，避免与左边重叠）
    perimeter_lines1[1].set_data([center_x1 + L_left + offset_line, center_x1 + L_left + offset_line], [center_y1, center_y1 + width_left])
    perimeter_annotations1[1].set_position((center_x1 + L_left + offset_label_horizontal, center_y1 + width_left/2 + width_left*0.1))
    perimeter_annotations1[1].set_text(f"W={width_left:.1f}")
    # 下边（位置稍微偏右，避免与上边重叠）
    perimeter_lines1[2].set_data([center_x1, center_x1 + L_left], [center_y1 - offset_line, center_y1 - offset_line])
    perimeter_annotations1[2].set_position((center_x1 + L_left/2 + L_left*0.1, center_y1 - offset_label))
    perimeter_annotations1[2].set_text(f"L={L_left:.1f}")
    # 左边（位置稍微偏下，避免与右边重叠）
    perimeter_lines1[3].set_data([center_x1 - offset_line, center_x1 - offset_line], [center_y1, center_y1 + width_left])
    perimeter_annotations1[3].set_position((center_x1 - offset_label_horizontal, center_y1 + width_left/2 - width_left*0.1))
    perimeter_annotations1[3].set_text(f"W={width_left:.1f}")

    # 更新文字（左侧，显示小数）
    text_L1.set_text(f"长度 L = {L_left:.1f} 米")
    text_W1.set_text(f"宽度 W = {width_left:.1f} 米")
    text_A1.set_text(f"面积 A = {area_left:.2f} 平方米")
    
    # 如果达到最大值，特别标注（左侧）
    if abs(L_left - L_max) < 0.05:
        text_A1.set_color('#d68910')
        text_A1.set_bbox(dict(boxstyle='round,pad=0.8', facecolor='#fff9e6', 
                            edgecolor='#f39c12', linewidth=2.5, alpha=0.9))
    else:
        text_A1.set_color('#f39c12')
        text_A1.set_bbox(dict(boxstyle='round,pad=0.8', facecolor='#fff9e6', 
                            edgecolor='#f1c40f', linewidth=2, alpha=0.9))

    # 更新右侧长方形（只在整数帧更新，每2帧更新一次）
    if right_idx < len(L_vals_right):
        # 计算居中位置（在新的坐标系中居中，x范围-1到16，y范围-2到16）
        center_x2 = (-1 + 16 - L_right) / 2
        center_y2 = (-2 + 16 - width_right) / 2  # 在新的坐标系中居中
        rect.set_x(center_x2)
        rect.set_y(center_y2)
        rect.set_width(L_right)
        rect.set_height(width_right)
        
        # 根据面积动态改变颜色（面积越大，颜色越深）
        color_intensity2 = area_right / max_area
        # 从浅黄到深黄的渐变
        r2 = int(255 - (255 - 249) * color_intensity2)
        g2 = int(249 - (249 - 168) * color_intensity2)
        b2 = int(196 - (196 - 37) * color_intensity2)
        rect.set_facecolor(f'#{r2:02x}{g2:02x}{b2:02x}')
        
        # 绘制1x1的小方块网格（右侧）
        rows2 = int(width_right)  # 行数（宽度方向）
        cols2 = int(L_right)      # 列数（长度方向）
        
        # 更新垂直网格线（右侧）
        for j in range(len(grid_lines_v)):
            if j <= cols2:
                x = center_x2 + j
                grid_lines_v[j].set_data([x, x], [center_y2, center_y2 + width_right])
                grid_lines_v[j].set_visible(True)
            else:
                grid_lines_v[j].set_visible(False)
        
        # 更新水平网格线（右侧）
        for j in range(len(grid_lines_h)):
            if j <= rows2:
                y = center_y2 + j
                grid_lines_h[j].set_data([center_x2, center_x2 + L_right], [y, y])
                grid_lines_h[j].set_visible(True)
            else:
                grid_lines_h[j].set_visible(False)
        
        # 更新中心点（右侧）
        center_point.set_data([center_x2 + L_right/2], [center_y2 + width_right/2])
        
        # 更新周长标注线（右侧）
        # 动态计算偏移量（基于坐标轴范围）
        x_range2 = 16 - (-1)  # 17
        y_range2 = 16 - (-2)  # 18
        offset_line2 = max(x_range2, y_range2) * 0.03  # 标注线偏移量：总范围的3%
        offset_label2 = max(x_range2, y_range2) * 0.08  # 标注文字偏移量：总范围的8%（上移更多）
        offset_label_horizontal2 = max(x_range2, y_range2) * 0.06  # 水平方向标注偏移量：总范围的6%
        
        # 上边（位置稍微偏左，避免与下边重叠）
        perimeter_lines[0].set_data([center_x2, center_x2 + L_right], [center_y2 + width_right + offset_line2, center_y2 + width_right + offset_line2])
        perimeter_annotations[0].set_position((center_x2 + L_right/2 - L_right*0.1, center_y2 + width_right + offset_label2))
        perimeter_annotations[0].set_text(f"L={L_right:.0f}")
        # 右边（位置稍微偏上，避免与左边重叠）
        perimeter_lines[1].set_data([center_x2 + L_right + offset_line2, center_x2 + L_right + offset_line2], [center_y2, center_y2 + width_right])
        perimeter_annotations[1].set_position((center_x2 + L_right + offset_label_horizontal2, center_y2 + width_right/2 + width_right*0.1))
        perimeter_annotations[1].set_text(f"W={width_right:.0f}")
        # 下边（位置稍微偏右，避免与上边重叠）
        perimeter_lines[2].set_data([center_x2, center_x2 + L_right], [center_y2 - offset_line2, center_y2 - offset_line2])
        perimeter_annotations[2].set_position((center_x2 + L_right/2 + L_right*0.1, center_y2 - offset_label2))
        perimeter_annotations[2].set_text(f"L={L_right:.0f}")
        # 左边（位置稍微偏下，避免与右边重叠）
        perimeter_lines[3].set_data([center_x2 - offset_line2, center_x2 - offset_line2], [center_y2, center_y2 + width_right])
        perimeter_annotations[3].set_position((center_x2 - offset_label_horizontal2, center_y2 + width_right/2 - width_right*0.1))
        perimeter_annotations[3].set_text(f"W={width_right:.0f}")

        # 更新文字（右侧，显示整数）
        text_L.set_text(f"长度 L = {L_right:.0f} 米")
        text_W.set_text(f"宽度 W = {width_right:.0f} 米")
        text_A.set_text(f"面积 A = {area_right:.0f} 平方米")
        
        # 如果达到最大值，特别标注（右侧）
        if abs(L_right - L_max) < 0.05:
            text_A.set_color('#d68910')
            text_A.set_bbox(dict(boxstyle='round,pad=0.8', facecolor='#fff9e6', 
                                edgecolor='#f39c12', linewidth=2.5, alpha=0.9))
        else:
            text_A.set_color('#f39c12')
            text_A.set_bbox(dict(boxstyle='round,pad=0.8', facecolor='#fff9e6', 
                                edgecolor='#f1c40f', linewidth=2, alpha=0.9))

    return (rect1, center_point1, text_L1, text_W1, text_A1, 
            *perimeter_lines1, *perimeter_annotations1, *grid_lines_v1, *grid_lines_h1,
            rect, center_point, text_L, text_W, text_A, 
            *perimeter_lines, *perimeter_annotations, *grid_lines_v, *grid_lines_h)

ani = FuncAnimation(
    fig,                    # 参数1: fig - 要绘制动画的图形对象
    update,                 # 参数2: func - 更新函数，每一帧都会调用这个函数
    frames=total_frames,    # 参数3: frames - 动画帧数，这里是10帧（左侧L=1到5.5）
    interval=2000,           # 参数4: interval - 每帧之间的时间间隔（毫秒），2000ms = 2秒/帧
    blit=True,              # 参数5: blit - 是否使用blitting优化（True=更快，只重绘变化部分）
    repeat=True             # 参数6: repeat - 是否循环播放（True=无限循环，False=只播放一次）
)

plt.tight_layout(rect=[0, 0, 1, 0.96])

# 导出为MP4
print("正在导出MP4视频，请稍候...")
try:
    # fps参数说明：
    # - fps = frames per second（每秒帧数）
    # - 可以设置为小数，但通常使用整数（如 1, 2, 5, 10, 24, 30, 60）
    # - 当前设置：interval=2000ms（每帧2秒），所以fps = 1000/2000 = 0.5
    # - 但导出视频时，fps=0.5 表示每2秒播放1帧，这样10帧的视频总时长为20秒
    # 
    # dpi参数说明：
    # - DPI = Dots Per Inch（每英寸点数，分辨率）
    # - 数值越大，视频分辨率越高，文件也越大
    # - 常用值：
    #   * 72 dpi  - 低分辨率，适合网页预览，文件小
    #   * 100 dpi - 中等分辨率，适合一般演示，文件中等
    #   * 150 dpi - 高分辨率，适合打印或高质量演示
    #   * 300 dpi - 超高分辨率，适合打印，文件很大
    # - 注意：dpi越高，导出时间越长，文件越大
    # - 推荐：100-150 dpi 适合视频演示，300 dpi 适合高质量全屏视频
    ani.save('长方形面积可视化.mp4', writer='ffmpeg', fps=0.5, bitrate=1800, dpi=300)
    print("✓ 已成功导出为: 长方形面积可视化.mp4")
    print("   文件位置: " + __file__.replace('main.py', '长方形面积可视化.mp4'))
    print(f"   视频信息: {total_frames}帧, fps=0.5, 总时长={total_frames/0.5:.1f}秒")
except Exception as e:
    print(f"✗ 导出MP4失败: {e}")
    print("\n提示: 需要安装ffmpeg")
    print("  macOS: brew install ffmpeg")
    print("  Windows: 从 https://ffmpeg.org/download.html 下载")
    print("  Linux: sudo apt install ffmpeg")
    print("\n将显示动画窗口...")
    plt.show()
