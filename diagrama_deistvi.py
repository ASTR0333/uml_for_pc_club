import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, ax = plt.subplots(1, 1, figsize=(10, 20))
ax.set_xlim(0, 10)
ax.set_ylim(0, 22)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor('white')

ax.set_title('Диаграмма действий: Бронирование рабочего места', fontsize=14,
             fontweight='bold', pad=20)

def draw_start(ax, x, y):
    circle = plt.Circle((x, y), 0.25, fill=True, facecolor='black', edgecolor='black')
    ax.add_patch(circle)

def draw_end(ax, x, y):
    outer = plt.Circle((x, y), 0.3, fill=False, edgecolor='black', linewidth=2.5)
    inner = plt.Circle((x, y), 0.18, fill=True, facecolor='black', edgecolor='black')
    ax.add_patch(outer)
    ax.add_patch(inner)

def draw_action(ax, x, y, text, w=3.5, h=0.8):
    rect = mpatches.FancyBboxPatch((x - w/2, y - h/2), w, h,
                                     boxstyle="round,pad=0.15",
                                     facecolor='#E3F2FD', edgecolor='#1565C0', linewidth=2)
    ax.add_patch(rect)
    ax.text(x, y, text, ha='center', va='center', fontsize=9, fontweight='bold',
            color='#0D47A1')

def draw_decision(ax, x, y, size=0.5):
    diamond = plt.Polygon([(x, y + size), (x + size, y), (x, y - size), (x - size, y)],
                           fill=True, facecolor='#FFF9C4', edgecolor='#F57F17', linewidth=2)
    ax.add_patch(diamond)

def arrow(ax, x1, y1, x2, y2):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', lw=1.8, color='#333'))

cx = 5  # center x

# Start node
draw_start(ax, cx, 21)
arrow(ax, cx, 20.75, cx, 20.1)

# Action 1: Авторизоваться в системе
draw_action(ax, cx, 19.7, 'Авторизоваться в системе')
arrow(ax, cx, 19.3, cx, 18.6)

# Action 2: Выбрать клуб и зону
draw_action(ax, cx, 18.2, 'Выбрать клуб и зону')
arrow(ax, cx, 17.8, cx, 17.1)

# Action 3: Просмотреть доступные места
draw_action(ax, cx, 16.7, 'Просмотреть доступные места')
arrow(ax, cx, 16.3, cx, 15.5)

# Decision 1: Есть свободные места?
draw_decision(ax, cx, 15.0)
ax.text(cx + 0.7, 15.0, 'Есть свободные\nместа?', ha='left', va='center',
        fontsize=8, fontstyle='italic', color='#E65100')

# YES branch
ax.text(cx - 0.15, 14.35, 'Да', ha='right', va='center', fontsize=8,
        fontweight='bold', color='#2E7D32')
arrow(ax, cx, 14.5, cx, 13.9)

# Action 4: Выбрать время и дату сессии
draw_action(ax, cx, 13.5, 'Выбрать время и дату сессии')
arrow(ax, cx, 13.1, cx, 12.4)

# Action 5: Рассчитать стоимость
draw_action(ax, cx, 12.0, 'Рассчитать стоимость бронирования')
arrow(ax, cx, 11.6, cx, 10.8)

# Decision 2: Клиент подтверждает?
draw_decision(ax, cx, 10.3)
ax.text(cx + 0.7, 10.3, 'Клиент\nподтверждает?', ha='left', va='center',
        fontsize=8, fontstyle='italic', color='#E65100')

# YES -> Оплатить
ax.text(cx - 0.15, 9.65, 'Да', ha='right', va='center', fontsize=8,
        fontweight='bold', color='#2E7D32')
arrow(ax, cx, 9.8, cx, 9.2)

# Action 6: Оплатить бронирование
draw_action(ax, cx, 8.8, 'Оплатить бронирование')
arrow(ax, cx, 8.4, cx, 7.7)

# Action 7: Получить подтверждение
draw_action(ax, cx, 7.3, 'Получить подтверждение\nбронирования')
arrow(ax, cx, 6.9, cx, 6.2)

# End node
draw_end(ax, cx, 5.8)

# NO branch from Decision 1 (нет мест) -> alternative path
ax.text(7.2, 15.15, 'Нет', ha='left', va='center', fontsize=8,
        fontweight='bold', color='#C62828')
ax.plot([5.5, 8, 8], [15.0, 15.0, 13.5], 'k-', linewidth=1.5)
ax.annotate('', xy=(8, 13.5), xytext=(8, 13.55),
            arrowprops=dict(arrowstyle='->', lw=1.8, color='#333'))

# Alternative action: Предложить другой клуб
draw_action(ax, 8, 13.1, 'Предложить\nдругой клуб', w=2.5, h=0.8)

# Arrow back to "Выбрать клуб и зону"
ax.plot([8, 9, 9, cx + 1.75], [12.7, 12.7, 18.2, 18.2], 'k-', linewidth=1.5)
ax.annotate('', xy=(cx + 1.75, 18.2), xytext=(cx + 1.8, 18.2),
            arrowprops=dict(arrowstyle='->', lw=1.8, color='#333'))

# NO branch from Decision 2 (не подтверждает) -> cancel
ax.text(3.3, 10.45, 'Нет', ha='right', va='center', fontsize=8,
        fontweight='bold', color='#C62828')
ax.plot([4.5, 2.5, 2.5], [10.3, 10.3, 6.0], 'k-', linewidth=1.5)

# Action: Отменить бронирование
draw_action(ax, 2.5, 5.6, 'Отменить\nбронирование', w=2.5, h=0.8)
ax.plot([2.5, 2.5, cx - 0.3], [5.2, 4.8, 4.8], 'k-', linewidth=1.5)
ax.plot([cx - 0.3, cx], [4.8, 5.5], 'k-', linewidth=1.5)

plt.tight_layout()
plt.savefig('activity_diagram.png', dpi=200, bbox_inches='tight', facecolor='white')
plt.close()
print("Activity Diagram saved: activity_diagram.png")