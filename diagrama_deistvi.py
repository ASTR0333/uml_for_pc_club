import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.lines as mlines

fig, ax = plt.subplots(1, 1, figsize=(20, 26))
ax.set_xlim(0, 21)
ax.set_ylim(0, 28)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor('#1a1a1a')

# ============== SWIMLANES ==============
lane_borders = [0.5, 7, 14, 20.5]
lane_centers = [3.75, 10.5, 17.25]
lane_names = ['КЛИЕНТ', 'ВЕБ-ИНТЕРФЕЙС', 'СЕРВЕР БРОНИРОВАНИЯ']

# Vertical dashed lines for swimlanes
for bx in lane_borders[1:-1]:
    ax.plot([bx, bx], [0.5, 27], color='#555555', linewidth=1.5, linestyle='--')

# Left and right borders
ax.plot([lane_borders[0], lane_borders[0]], [0.5, 27], color='#555555', linewidth=2)
ax.plot([lane_borders[-1], lane_borders[-1]], [0.5, 27], color='#555555', linewidth=2)

# Top border
ax.plot([lane_borders[0], lane_borders[-1]], [27, 27], color='#555555', linewidth=2)
ax.plot([lane_borders[0], lane_borders[-1]], [25.8, 25.8], color='#555555', linewidth=1)

# Lane headers
for cx, name in zip(lane_centers, lane_names):
    ax.text(cx, 26.4, name, ha='center', va='center', fontsize=13,
            fontweight='bold', color='white', family='sans-serif')


# ============== DRAWING HELPERS ==============
def draw_start(ax, x, y):
    circle = plt.Circle((x, y), 0.3, fill=True, facecolor='white', edgecolor='white')
    ax.add_patch(circle)
    ax.text(x - 0.6, y, 'старт', ha='right', va='center', fontsize=9, color='white')

def draw_end(ax, x, y):
    outer = plt.Circle((x, y), 0.35, fill=False, edgecolor='white', linewidth=2.5)
    inner = plt.Circle((x, y), 0.2, fill=True, facecolor='white', edgecolor='white')
    ax.add_patch(outer)
    ax.add_patch(inner)
    ax.text(x - 0.7, y, 'конец', ha='right', va='center', fontsize=9, color='white')

def draw_action(ax, x, y, text, w=4.5, h=1.0):
    rect = mpatches.FancyBboxPatch((x - w/2, y - h/2), w, h,
                                     boxstyle="round,pad=0.15",
                                     facecolor='#2a2a2a', edgecolor='white', linewidth=1.8)
    ax.add_patch(rect)
    ax.text(x, y, text, ha='center', va='center', fontsize=9,
            fontweight='bold', color='white', wrap=True)

def draw_decision(ax, x, y, size=0.7):
    diamond = plt.Polygon([(x, y + size), (x + size, y), (x, y - size), (x - size, y)],
                           fill=True, facecolor='#2a2a2a', edgecolor='white', linewidth=1.8)
    ax.add_patch(diamond)

def arrow(ax, x1, y1, x2, y2, color='white'):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', lw=1.5, color=color))

def line(ax, points, color='white'):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    ax.plot(xs, ys, color=color, linewidth=1.5)

def label(ax, x, y, text, color='white', fontsize=8):
    ax.text(x, y, text, ha='center', va='center', fontsize=fontsize,
            color=color, fontstyle='italic')


# ============== DIAGRAM FLOW ==============
# Swimlane centers
CL = lane_centers[0]   # Клиент: 3.75
WEB = lane_centers[1]  # Веб-интерфейс: 10.5
SRV = lane_centers[2]  # Сервер: 17.25

# --- 1. START (Клиент) ---
draw_start(ax, CL, 25.0)
arrow(ax, CL, 24.7, CL, 24.1)

# --- 2. Авторизоваться в системе (Клиент) ---
draw_action(ax, CL, 23.5, 'Авторизоваться\nв системе', w=4.5, h=1.0)
arrow(ax, CL + 2.25, 23.5, WEB - 2.25, 23.5)  # horizontal to WEB

# --- 3. Проверить учётные данные (Веб-интерфейс) ---
draw_action(ax, WEB, 23.5, 'Проверить\nучётные данные', w=4.5, h=1.0)
arrow(ax, WEB, 23.0, WEB, 22.1)

# --- 4. Decision: Авторизация пройдена? (Веб-интерфейс) ---
draw_decision(ax, WEB, 21.4)
label(ax, WEB, 21.4, '?', fontsize=10)
label(ax, WEB + 0.2, 22.0, 'Авторизация\nпройдена', fontsize=8)

# YES -> вниз
label(ax, WEB + 0.9, 20.5, 'да', color='#66BB6A')
arrow(ax, WEB, 20.7, WEB, 20.0)

# NO -> влево к клиенту (ошибка)
label(ax, WEB - 1.5, 21.6, 'нет', color='#EF5350')
line(ax, [(WEB - 0.7, 21.4), (CL + 2.25, 21.4)])
arrow(ax, CL + 2.25, 21.4, CL + 2.25, 20.7)

# --- 4a. Вывод ошибки авторизации (Клиент) ---
draw_action(ax, CL, 20.2, 'Вывод ошибки\nавторизации', w=4.5, h=0.9)
# Loop back up to авторизация
line(ax, [(CL - 2.25, 20.2), (CL - 2.8, 20.2), (CL - 2.8, 25.0), (CL, 25.0)])

# --- 5. Выбрать клуб и зону (Веб-интерфейс -> Клиент видит) ---
draw_action(ax, WEB, 19.4, 'Отобразить\nклубы и зоны', w=4.5, h=1.0)
arrow(ax, WEB - 2.25, 19.4, CL + 2.25, 19.4)

# --- 5a. Клиент выбирает клуб и зону ---
draw_action(ax, CL, 19.4, 'Выбрать клуб\nи зону', w=4.5, h=1.0)
arrow(ax, CL, 18.9, CL, 18.2)

# --- 6. Выбрать время и дату (Клиент) ---
draw_action(ax, CL, 17.7, 'Выбрать время\nи дату сессии', w=4.5, h=1.0)
arrow(ax, CL + 2.25, 17.7, WEB - 2.25, 17.7)

# --- 7. Отправить запрос бронирования (Веб-интерфейс) ---
draw_action(ax, WEB, 17.7, 'Отправить запрос\nбронирования', w=4.5, h=1.0)
arrow(ax, WEB + 2.25, 17.7, SRV - 2.25, 17.7)

# --- 8. Проверить наличие свободных мест (Сервер) ---
draw_action(ax, SRV, 17.7, 'Проверить наличие\nсвободных мест', w=4.5, h=1.0)
arrow(ax, SRV, 17.2, SRV, 16.3)

# --- 9. Decision: Есть свободные места? (Сервер) ---
draw_decision(ax, SRV, 15.6)
label(ax, SRV, 15.6, '?', fontsize=10)
label(ax, SRV + 0.2, 16.2, 'Места\nнайдены', fontsize=8)

# YES -> вниз
label(ax, SRV + 0.9, 14.8, 'да', color='#66BB6A')
arrow(ax, SRV, 14.9, SRV, 14.2)

# --- 10. Рассчитать стоимость (Сервер) ---
draw_action(ax, SRV, 13.6, 'Рассчитать\nстоимость', w=4.5, h=1.0)
arrow(ax, SRV - 2.25, 13.6, WEB + 2.25, 13.6)

# --- 11. Показать стоимость и подтверждение (Веб-интерфейс) ---
draw_action(ax, WEB, 13.6, 'Показать стоимость\nи запросить оплату', w=4.5, h=1.0)
arrow(ax, WEB - 2.25, 13.6, CL + 2.25, 13.6)

# --- 12. Клиент подтверждает оплату ---
draw_action(ax, CL, 13.6, 'Подтвердить\nоплату', w=4.5, h=1.0)
arrow(ax, CL, 13.1, CL, 12.3)

# --- 13. Decision: Оплата успешна? (на уровне Веб-интерфейса) ---
# Стрелка от клиента к решению в вебе
arrow(ax, CL + 2.25, 12.0, WEB - 0.7, 12.0)

draw_decision(ax, WEB, 12.0)
label(ax, WEB, 12.0, '?', fontsize=10)
label(ax, WEB - 2.0, 12.8, 'Оплата\nуспешна', fontsize=8)

# YES -> вправо к серверу
label(ax, WEB + 1.5, 12.2, 'да', color='#66BB6A')
line(ax, [(WEB + 0.7, 12.0), (SRV - 2.25, 12.0)])
arrow(ax, SRV - 2.25, 12.0, SRV - 2.25, 11.4)

# --- 14. Сохранить бронирование (Сервер) ---
draw_action(ax, SRV, 10.8, 'Сохранить\nбронирование', w=4.5, h=1.0)
arrow(ax, SRV - 2.25, 10.8, WEB + 2.25, 10.8)

# --- 15. Показать подтверждение (Веб-интерфейс) ---
draw_action(ax, WEB, 10.8, 'Показать\nподтверждение', w=4.5, h=1.0)
arrow(ax, WEB - 2.25, 10.8, CL + 2.25, 10.8)

# --- 16. Получить подтверждение (Клиент) ---
draw_action(ax, CL, 10.8, 'Получить\nподтверждение', w=4.5, h=1.0)
arrow(ax, CL, 10.3, CL, 9.5)

# --- END ---
draw_end(ax, CL, 9.1)

# ============== ALTERNATIVE PATHS ==============

# ALT from Decision 9 (нет мест) -> влево к вебу
label(ax, SRV - 1.5, 15.8, 'нет', color='#EF5350')
line(ax, [(SRV - 0.7, 15.6), (WEB + 2.25, 15.6)])
arrow(ax, WEB + 2.25, 15.6, WEB + 2.25, 15.1)

# --- ALT: Предложить другой клуб (Веб-интерфейс) ---
draw_action(ax, WEB, 14.6, 'Уведомление:\nнет свободных мест', w=4.5, h=0.9)
arrow(ax, WEB - 2.25, 14.6, CL + 2.25, 14.6)

# Клиент видит уведомление и возвращается к выбору
draw_action(ax, CL, 14.6, 'Выбрать другой\nклуб/зону', w=4.5, h=0.9)
# Arrow back up to "Выбрать клуб и зону"
line(ax, [(CL - 2.25, 14.6), (CL - 3.0, 14.6), (CL - 3.0, 19.4), (CL - 2.25, 19.4)])

# ALT from Decision 13 (оплата не прошла) -> вниз
label(ax, WEB - 0.2, 11.1, 'нет', color='#EF5350')
arrow(ax, WEB, 11.3, WEB, 10.0)

# --- ALT: Ошибка оплаты (Веб-интерфейс) ---
draw_action(ax, WEB, 9.4, 'Вывод уведомления\nоб ошибке оплаты', w=4.5, h=1.0)
arrow(ax, WEB - 2.25, 9.4, CL + 2.25, 9.4)

# Клиент видит ошибку
draw_action(ax, CL, 8.0, 'Повторить оплату\nили отменить', w=4.5, h=1.0)
# Arrow loops back to подтвердить оплату
line(ax, [(CL - 2.25, 8.0), (CL - 3.0, 8.0), (CL - 3.0, 13.6), (CL - 2.25, 13.6)])

# ============== TITLE ==============
ax.text(10.5, 27.5, 'Диаграмма действий: Бронирование рабочего места в компьютерном клубе',
        ha='center', va='center', fontsize=15, fontweight='bold', color='white',
        family='sans-serif')

plt.tight_layout()
plt.savefig('activity_diagram.png', dpi=200, bbox_inches='tight', facecolor='#1a1a1a')
plt.close()
print("Activity Diagram saved: activity_diagram.png")