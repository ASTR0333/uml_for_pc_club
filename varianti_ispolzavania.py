import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

fig, ax = plt.subplots(1, 1, figsize=(18, 14))
ax.set_xlim(0, 18)
ax.set_ylim(0, 14)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor('white')


def draw_actor(ax, x, y, name):
    head = plt.Circle((x, y + 0.6), 0.2, fill=False, edgecolor='black', linewidth=2)
    ax.add_patch(head)
    ax.plot([x, x], [y + 0.4, y - 0.1], 'k-', linewidth=2)
    ax.plot([x - 0.3, x + 0.3], [y + 0.2, y + 0.2], 'k-', linewidth=2)
    ax.plot([x, x - 0.25], [y - 0.1, y - 0.5], 'k-', linewidth=2)
    ax.plot([x, x + 0.25], [y - 0.1, y - 0.5], 'k-', linewidth=2)
    ax.text(x, y - 0.8, name, ha='center', va='top', fontsize=10, fontweight='bold')


def draw_usecase(ax, x, y, text, w=2.8, h=0.7):
    ellipse = mpatches.Ellipse((x, y), w, h, fill=True, facecolor='#E8F4FD',
                               edgecolor='#2196F3', linewidth=2)
    ax.add_patch(ellipse)
    ax.text(x, y, text, ha='center', va='center', fontsize=8, wrap=True,
            fontweight='bold', color='#1565C0')
    return (x, y)


# System boundary
rect = mpatches.FancyBboxPatch((3.5, 0.8), 11, 12.5, boxstyle="round,pad=0.3",
                               fill=True, facecolor='#FAFAFA', edgecolor='#666666',
                               linewidth=2, linestyle='--')
ax.add_patch(rect)
ax.text(9, 13.0, 'Система «Сеть компьютерных клубов»', ha='center', va='center',
        fontsize=13, fontweight='bold', color='#333333')

# Actors
draw_actor(ax, 1.5, 10.5, 'Клиент')
draw_actor(ax, 1.5, 5.5, 'Администратор\nклуба')
draw_actor(ax, 16.5, 7.5, 'Менеджер\nсети')

# Use cases
uc1 = draw_usecase(ax, 7, 11.8, 'Зарегистрироваться\nв системе')
uc2 = draw_usecase(ax, 7, 10.3, 'Забронировать\nрабочее место')
uc3 = draw_usecase(ax, 7, 8.8, 'Оплатить сессию')
uc4 = draw_usecase(ax, 7, 7.3, 'Просмотреть историю\nпосещений')
uc5 = draw_usecase(ax, 11, 5.5, 'Управлять\nбронированиями')
uc6 = draw_usecase(ax, 7, 5.5, 'Зарегистрировать\nклиента')
uc7 = draw_usecase(ax, 11, 10.3, 'Настроить тарифы')
uc8 = draw_usecase(ax, 11, 8.8, 'Просмотреть\nаналитику')

# Include/Extend use cases
uc_calc = draw_usecase(ax, 11, 7.3, 'Рассчитать\nстоимость', w=2.5, h=0.65)
uc_bonus = draw_usecase(ax, 11, 11.8, 'Применить\nбонусную скидку', w=2.5, h=0.65)


# Connections: actor -> use case
def connect(ax, x1, y1, x2, y2, style='k-', lw=1.5):
    ax.plot([x1, x2], [y1, y2], style, linewidth=lw)


# Client connections
connect(ax, 2.0, 11.0, 5.5, 11.8)
connect(ax, 2.0, 10.5, 5.5, 10.3)
connect(ax, 2.0, 10.0, 5.5, 8.8)
connect(ax, 2.0, 9.5, 5.5, 7.3)

# Admin connections
connect(ax, 2.0, 6.0, 5.5, 8.8)
connect(ax, 2.0, 5.5, 5.5, 5.5)
connect(ax, 2.0, 5.5, 9.5, 5.5)

# Manager connections
connect(ax, 16.0, 8.0, 12.5, 10.3)
connect(ax, 16.0, 7.5, 12.5, 8.8)

# Include: Оплатить сессию --include--> Рассчитать стоимость
ax.annotate('', xy=(9.7, 7.3), xytext=(8.4, 8.5),
            arrowprops=dict(arrowstyle='->', linestyle='dashed', color='#E65100', lw=1.5))
ax.text(9.3, 8.0, '<<include>>', ha='center', va='center', fontsize=7,
        color='#E65100', fontstyle='italic')

# Extend: Забронировать место <--extend-- Применить бонусную скидку
ax.annotate('', xy=(8.5, 10.6), xytext=(9.7, 11.5),
            arrowprops=dict(arrowstyle='->', linestyle='dashed', color='#2E7D32', lw=1.5))
ax.text(9.5, 11.15, '<<extend>>', ha='center', va='center', fontsize=7,
        color='#2E7D32', fontstyle='italic')

plt.tight_layout()
plt.savefig('use_case_diagram.png', dpi=200, bbox_inches='tight', facecolor='white')
plt.close()
print("Use Case Diagram saved: use_case_diagram.png")