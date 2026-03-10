import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, ax = plt.subplots(1, 1, figsize=(18, 22))
ax.set_xlim(0, 18)
ax.set_ylim(0, 24)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor('white')

ax.set_title('Диаграмма последовательностей: Бронирование рабочего места',
             fontsize=14, fontweight='bold', pad=20)

# Participants
participants = [
    (2, 'Клиент', '#E8F5E9', '#2E7D32'),
    (5.5, 'Веб-\nинтерфейс', '#E3F2FD', '#1565C0'),
    (9, 'Сервер\nбронирования', '#FFF3E0', '#E65100'),
    (12.5, 'База\nданных', '#F3E5F5', '#7B1FA2'),
    (16, 'Платёжная\nсистема', '#FFEBEE', '#C62828'),
]

top_y = 22.5
bottom_y = 1.5

for px, pname, fc, ec in participants:
    rect = mpatches.FancyBboxPatch((px - 0.9, top_y - 0.5), 1.8, 1.0,
                                     boxstyle="round,pad=0.1",
                                     facecolor=fc, edgecolor=ec, linewidth=2)
    ax.add_patch(rect)
    ax.text(px, top_y, pname, ha='center', va='center', fontsize=9,
            fontweight='bold', color=ec)
    # Lifeline
    ax.plot([px, px], [top_y - 0.5, bottom_y], color='gray', linewidth=1,
            linestyle='--')

def message(ax, x1, x2, y, text, dashed=False, color='#333'):
    style = 'dashed' if dashed else 'solid'
    ax.annotate('', xy=(x2, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle='->', lw=1.8, color=color, linestyle=style))
    mid = (x1 + x2) / 2
    offset = 0.15
    ax.text(mid, y + offset, text, ha='center', va='bottom', fontsize=8,
            color=color, fontweight='bold')

# Messages
y = 21.0
step = 1.3

# 1. Клиент -> Веб-интерфейс: Выбрать клуб и зону
message(ax, 2, 5.5, y, '1. Выбрать клуб и зону')
y -= step

# 2. Веб-интерфейс -> Сервер: Запрос свободных мест
message(ax, 5.5, 9, y, '2. Запросить свободные места')
y -= step

# 3. Сервер -> БД: Получить данные о местах
message(ax, 9, 12.5, y, '3. Запрос данных о местах')
y -= step * 0.8

# 4. БД -> Сервер: Данные о местах
message(ax, 12.5, 9, y, '4. Данные о свободных местах', dashed=True, color='#7B1FA2')
y -= step

# 5. Сервер -> Веб-интерфейс: Список свободных мест
message(ax, 9, 5.5, y, '5. Список свободных мест', dashed=True, color='#E65100')
y -= step

# 6. Веб-интерфейс -> Клиент: Отобразить свободные места
message(ax, 5.5, 2, y, '6. Показать доступные места', dashed=True, color='#1565C0')
y -= step

# 7. Клиент -> Веб-интерфейс: Подтвердить бронирование
message(ax, 2, 5.5, y, '7. Подтвердить бронирование')
y -= step

# 8. Веб-интерфейс -> Сервер: Создать бронирование
message(ax, 5.5, 9, y, '8. Создать бронирование')
y -= step

# 9. Сервер -> Платёжная система: Запрос оплаты
message(ax, 9, 16, y, '9. Запросить оплату')
y -= step

# ALT block
alt_top = y + 0.5
alt_bottom = y - step * 2.5

alt_rect = mpatches.FancyBboxPatch((1, alt_bottom - 0.3), 16, alt_top - alt_bottom + 0.6,
                                     boxstyle="round,pad=0.05",
                                     facecolor='#F5F5F5', edgecolor='#666',
                                     linewidth=1.5, linestyle='-', alpha=0.5)
ax.add_patch(alt_rect)
ax.text(1.3, alt_top + 0.15, 'ALT', fontsize=9, fontweight='bold',
        color='#666', va='bottom',
        bbox=dict(boxstyle='round,pad=0.2', facecolor='#E0E0E0', edgecolor='#666'))

# Main scenario label
ax.text(1.5, y + 0.3, '[Оплата успешна]', fontsize=8, fontstyle='italic', color='#2E7D32')

# 10. Платёжная -> Сервер: Оплата успешна
message(ax, 16, 9, y, '10. Оплата успешна', dashed=True, color='#C62828')
y -= step

# 11. Сервер -> БД: Сохранить бронирование
message(ax, 9, 12.5, y, '11. Сохранить бронирование')
y -= step * 0.8

# 12. Сервер -> Веб-интерфейс -> Клиент: Подтверждение
message(ax, 9, 5.5, y, '12. Бронирование подтверждено', dashed=True, color='#E65100')
y -= step * 0.7
message(ax, 5.5, 2, y, '13. Показать подтверждение', dashed=True, color='#1565C0')

# Divider for alt scenario
div_y = y + step * 0.7 + step * 0.8 + 0.1
ax.plot([1.2, 16.8], [alt_bottom + step * 1.5, alt_bottom + step * 1.5],
        'k--', linewidth=1, alpha=0.5)
ax.text(1.5, alt_bottom + step * 1.5 + 0.15, '[Оплата отклонена]',
        fontsize=8, fontstyle='italic', color='#C62828')

# Alt: Платёжная -> Сервер: Ошибка оплаты
message(ax, 16, 9, alt_bottom + step * 0.8, '10a. Ошибка оплаты',
        dashed=True, color='#C62828')
# Alt: Сервер -> Веб-интерфейс -> Клиент: Ошибка
message(ax, 9, 2, alt_bottom + 0.0, '11a. Уведомление об ошибке оплаты',
        dashed=True, color='#C62828')

plt.tight_layout()
plt.savefig('sequence_diagram.png', dpi=200, bbox_inches='tight', facecolor='white')
plt.close()
print("Sequence Diagram saved: sequence_diagram.png")