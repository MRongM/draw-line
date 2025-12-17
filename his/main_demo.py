import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import matplotlib.font_manager as fm

font_name = 'Maple Mono NF CN' 

# 查找字体
try:
    font_path = fm.findfont(fm.FontProperties(family=font_name))
except:
    print(f"警告：Matplotlib 无法通过名称找到字体 '{font_name}'，请确保已安装。")

# 设置全局样式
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
L_max = 5.5
W_max = W(L_max)
A_max = A(L_max)

# 使用更少的点，便于课堂演示
L_vals = np.linspace(1, 10, 50)  # 减少到50个点，动画更流畅
A_vals = A(L_vals)

# 创建更大的图形，适合投影
fig = plt.figure(figsize=(16, 8), facecolor='#f8f9fa')
fig.suptitle('长方形面积可视化 - 课堂演示版', fontsize=20, fontweight='bold', y=0.98, color='#2c3e50')

# 左侧：面积曲线
ax1 = fig.add_subplot(121)
ax1.fill_between(L_vals, A_vals, alpha=0.3, color='#3498db', label='面积区域')
line, = ax1.plot(L_vals, A_vals, color='#2c3e50', linewidth=3, label='面积曲线', zorder=3)
point, = ax1.plot([], [], "o", markersize=15, color='#e74c3c', 
                  markeredgecolor='white', markeredgewidth=3, zorder=5, label='当前点')
vline, = ax1.plot([], [], "-", linewidth=3, color='#9b59b6', alpha=0.7, zorder=4, label='垂直线')

ax1.set_xlim(0, 11)
ax1.set_ylim(0, max(A_vals) * 1.1)
ax1.set_xlabel("长度 L (米)", fontsize=14, fontweight='bold', color='#34495e')
ax1.set_ylabel("面积 A (平方米)", fontsize=14, fontweight='bold', color='#34495e')
ax1.set_title(f"面积随长度变化曲线 (周长 P = {P}米)", fontsize=16, fontweight='bold', pad=15, color='#2c3e50')

# 美化网格和边框
ax1.grid(True, linestyle='--', linewidth=1, alpha=0.6, color='#bdc3c7')
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.spines['left'].set_color('#95a5a6')
ax1.spines['bottom'].set_color('#95a5a6')

# 标注最大值点
max_point, = ax1.plot([L_max], [A_max], "s", markersize=18, color='#27ae60', 
                      markeredgecolor='white', markeredgewidth=3, zorder=7, label='最大面积点')
max_vline, = ax1.plot([L_max, L_max], [0, A_max], "--", linewidth=2.5, 
                      color='#27ae60', alpha=0.6, zorder=2)
max_hline, = ax1.plot([0, L_max], [A_max, A_max], "--", linewidth=2.5, 
                      color='#27ae60', alpha=0.6, zorder=2)
max_annotation = ax1.annotate(f'最大值点\nL={L_max:.1f}m, A={A_max:.2f}m²', 
                              xy=(L_max, A_max), xytext=(L_max + 1.5, A_max + 2),
                              fontsize=12, fontweight='bold', color='#27ae60',
                              bbox=dict(boxstyle='round,pad=0.8', facecolor='#d5f4e6', 
                                       edgecolor='#27ae60', linewidth=2.5, alpha=0.95),
                              arrowprops=dict(arrowstyle='->', color='#27ae60', lw=2.5),
                              zorder=8)

# 添加图例
ax1.legend(loc='upper right', framealpha=0.95, fancybox=True, shadow=True, fontsize=11)

# 右侧：动态长方形
ax2 = fig.add_subplot(122)
rect = plt.Rectangle((0, 0), 1, 1, fill=True, 
                     facecolor='#3498db', edgecolor='#2980b9', 
                     linewidth=4, alpha=0.8, zorder=2)
ax2.add_patch(rect)

center_point, = ax2.plot([], [], "o", markersize=10, color='#e74c3c', 
                         markeredgecolor='white', markeredgewidth=3, zorder=3)

# 周长标注线
perimeter_lines = []
perimeter_annotations = []
for i in range(4):
    line, = ax2.plot([], [], "-", linewidth=2.5, color='#f39c12', 
                     alpha=0.7, linestyle='--', zorder=1)
    perimeter_lines.append(line)
    annotation = ax2.text(0, 0, "", fontsize=10, color='#e67e22', 
                         fontweight='bold', ha='center', va='center',
                         bbox=dict(boxstyle='round,pad=0.5', facecolor='white', 
                                  edgecolor='#f39c12', alpha=0.9))
    perimeter_annotations.append(annotation)

ax2.set_xlim(-1, 12)
ax2.set_ylim(-2, 10)
ax2.set_aspect("equal")
ax2.set_title("长方形实时变化演示", fontsize=16, fontweight='bold', pad=15, color='#2c3e50')
ax2.set_xlabel("宽度方向", fontsize=12, color='#7f8c8d')
ax2.set_ylabel("长度方向", fontsize=12, color='#7f8c8d')

ax2.grid(True, linestyle='--', linewidth=0.8, alpha=0.4, color='#ecf0f1')
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.spines['left'].set_color('#bdc3c7')
ax2.spines['bottom'].set_color('#bdc3c7')
ax2.set_facecolor('#fafafa')

# 显示动态文字 - 更大的字体
text_box = dict(boxstyle='round,pad=1.0', facecolor='white', edgecolor='#3498db', 
                linewidth=2.5, alpha=0.95)
text_L = ax2.text(0.5, 9.5, "", fontsize=12, fontweight='bold', 
                  color='#2c3e50', bbox=text_box, ha='left')
text_W = ax2.text(0.5, 8.5, "", fontsize=12, fontweight='bold', 
                  color='#2c3e50', bbox=text_box, ha='left')
perimeter_box = dict(boxstyle='round,pad=1.0', facecolor='#fff9e6', edgecolor='#f39c12', 
                     linewidth=2.5, alpha=0.95)
text_P = ax2.text(0.5, 7.5, "", fontsize=12, fontweight='bold', 
                  color='#e67e22', bbox=perimeter_box, ha='left')
area_box = dict(boxstyle='round,pad=1.0', facecolor='#fff9e6', edgecolor='#f1c40f', 
                linewidth=2.5, alpha=0.95)
text_A = ax2.text(0.5, 6.5, "", fontsize=14, fontweight='bold', 
                  color='#f39c12', bbox=area_box, ha='left')

# 添加操作提示
hint_text = ax2.text(0.5, 5.0, "操作提示：空格键暂停/继续，左右箭头键调整速度", 
                    fontsize=9, style='italic', color='#95a5a6', ha='left')

# 动画控制变量
is_paused = False
animation_speed = 100  # 毫秒

def on_key(event):
    """键盘事件处理"""
    global is_paused, animation_speed, ani
    
    if event.key == ' ':  # 空格键暂停/继续
        is_paused = not is_paused
        if is_paused:
            ani.event_source.stop()
            hint_text.set_text("已暂停 - 按空格键继续")
        else:
            ani.event_source.start()
            hint_text.set_text("操作提示：空格键暂停/继续，左右箭头键调整速度")
        fig.canvas.draw_idle()
    elif event.key == 'left':  # 左箭头减速
        animation_speed = min(500, animation_speed + 20)
        ani.event_source.interval = animation_speed
        hint_text.set_text(f"速度: {animation_speed}ms/帧 (左键减速，右键加速)")
        fig.canvas.draw_idle()
    elif event.key == 'right':  # 右箭头加速
        animation_speed = max(20, animation_speed - 20)
        ani.event_source.interval = animation_speed
        hint_text.set_text(f"速度: {animation_speed}ms/帧 (左键减速，右键加速)")
        fig.canvas.draw_idle()

# 连接键盘事件
fig.canvas.mpl_connect('key_press_event', on_key)

def update(i):
    if is_paused:
        return (point, vline, rect, center_point, text_L, text_W, text_P, text_A, 
                *perimeter_lines, *perimeter_annotations)
    
    L = L_vals[i]
    width = W(L)
    area = A(L)
    perimeter = 2 * (L + width)

    point.set_data([L], [area])
    vline.set_data([L, L], [0, area])
    
    if abs(L - L_max) < 0.1:
        point.set_markersize(18)
        point.set_color('#27ae60')
    else:
        point.set_markersize(15)
        point.set_color('#e74c3c')

    center_x = (12 - L) / 2
    center_y = (10 - width) / 2 - 1
    rect.set_x(center_x)
    rect.set_y(center_y)
    rect.set_width(L)
    rect.set_height(width)
    
    max_area = max(A_vals)
    color_intensity = area / max_area
    r = int(52 + (41 - 52) * color_intensity)
    g = int(152 + (128 - 152) * color_intensity)
    b = int(219 + (189 - 219) * color_intensity)
    rect.set_facecolor(f'#{r:02x}{g:02x}{b:02x}')
    
    center_point.set_data([center_x + L/2], [center_y + width/2])
    
    # 更新周长标注
    perimeter_lines[0].set_data([center_x, center_x + L], [center_y + width + 0.3, center_y + width + 0.3])
    perimeter_annotations[0].set_position((center_x + L/2, center_y + width + 0.5))
    perimeter_annotations[0].set_text(f"L={L:.1f}")
    perimeter_lines[1].set_data([center_x + L + 0.3, center_x + L + 0.3], [center_y, center_y + width])
    perimeter_annotations[1].set_position((center_x + L + 0.5, center_y + width/2))
    perimeter_annotations[1].set_text(f"W={width:.1f}")
    perimeter_lines[2].set_data([center_x, center_x + L], [center_y - 0.3, center_y - 0.3])
    perimeter_annotations[2].set_position((center_x + L/2, center_y - 0.5))
    perimeter_annotations[2].set_text(f"L={L:.1f}")
    perimeter_lines[3].set_data([center_x - 0.3, center_x - 0.3], [center_y, center_y + width])
    perimeter_annotations[3].set_position((center_x - 0.5, center_y + width/2))
    perimeter_annotations[3].set_text(f"W={width:.1f}")

    text_L.set_text(f"长度 L = {L:.2f} 米")
    text_W.set_text(f"宽度 W = {width:.2f} 米")
    text_P.set_text(f"周长 P = {perimeter:.2f} 米")
    text_A.set_text(f"面积 A = {area:.2f} 平方米")
    
    if abs(L - L_max) < 0.05:
        text_A.set_color('#d68910')
        text_A.set_bbox(dict(boxstyle='round,pad=1.0', facecolor='#fff9e6', 
                            edgecolor='#f39c12', linewidth=3, alpha=0.95))
    else:
        text_A.set_color('#f39c12')
        text_A.set_bbox(dict(boxstyle='round,pad=1.0', facecolor='#fff9e6', 
                            edgecolor='#f1c40f', linewidth=2.5, alpha=0.95))

    return (point, vline, rect, center_point, text_L, text_W, text_P, text_A, 
            *perimeter_lines, *perimeter_annotations)

ani = FuncAnimation(fig, update, frames=len(L_vals), interval=animation_speed, blit=True, repeat=True)

plt.tight_layout(rect=[0, 0, 1, 0.96])

# 全屏显示提示
print("\n" + "="*60)
print("课堂演示模式")
print("="*60)
print("操作说明：")
print("  • 空格键：暂停/继续动画")
print("  • 左箭头：减慢动画速度")
print("  • 右箭头：加快动画速度")
print("  • 点击窗口标题栏可以全屏显示")
print("="*60 + "\n")

plt.show()

