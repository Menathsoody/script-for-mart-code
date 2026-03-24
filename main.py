import tkinter as tk
import re
SCHOOL_INFO = {
    "name": "Навигатор по школе",
    "blocks": {1: "Главный корпус", 2: "Спортивный корпус", 3: "Технический корпус"},
    "floors": {1: "Первый этаж", 2: "Второй этаж", 3: "Третий этаж", 4: "Четвёртый этаж"},
    "rooms": {
        (1, 1): {10: "Вахта / Охрана", 11: "Директор", 12: "Завуч", 13: "Бухгалтерия", 14: "Медпункт", 15: "Столовая"},
        (1, 2): {21: "Математика", 22: "Алгебра / Геометрия", 23: "Физика", 24: "Химия", 25: "Биология", 26: "Информатика"},
        (1, 3): {31: "Русский язык", 32: "Литература", 33: "История", 34: "Обществознание", 35: "География", 36: "Английский язык", 37: "Немецкий язык"},
        (1, 4): {41: "Актовый зал", 42: "Библиотека", 43: "Музыка", 44: "ИЗО / Рисование"},
        (2, 1): {11: "Раздевалки", 12: "Спортивный зал №1", 13: "Спортивный зал №2", 14: "Тренажёрный зал"},
        (2, 2): {21: "Бассейн", 22: "Зал хореографии"},
        (3, 1): {11: "Мастерская (труд)", 12: "Швейная мастерская"},
        (3, 2): {21: "Технология", 22: "ОБЖ", 23: "Психолог / Логопед"},
    },
}
BG = "#0f1923"
CARD = "#172232"
ACCENT = "#00d4ff"
TEXT = "#e8f4f8"
MUTED = "#6b8fa3"
SUCCESS = "#4ade80"
ERROR = "#f87171"
BORDER = "#1e3448"


def parse_code(code):
    digits = re.sub(r"\D", "", code.strip())
    if len(digits) < 3:
        return None
    return int(digits[0]), int(digits[1]), int(digits[2:])


def get_room_info(block, floor, room):
    rooms = SCHOOL_INFO["rooms"].get((block, floor), {})
    block_name = SCHOOL_INFO["blocks"].get(block, f"Блок {block}")
    floor_name = SCHOOL_INFO["floors"].get(floor, f"Этаж {floor}")
    return block_name, floor_name, rooms.get(room, None)


def clear_card():
    for w in result_card.winfo_children():
        w.destroy()


def sep_main():
    tk.Frame(window, bg=BORDER, height=1).pack(fill="x", padx=28, pady=12)


def sep_card():
    tk.Frame(result_card, bg=BORDER, height=1).pack(fill="x", padx=36, pady=6)


def show_placeholder():
    clear_card()
    tk.Label(result_card, text="Введи код выше\nи нажми ->", font=("Consolas",
             14), bg=CARD, fg=BORDER, justify="center").pack(expand=True)


def show_error(msg):
    clear_card()
    tk.Label(result_card, text="Ошибка ввода", font=("Consolas", 11, "bold"),
             bg=CARD, fg=ERROR).pack(anchor="w", padx=36, pady=(22, 4))
    tk.Label(result_card, text=msg, font=("Consolas", 11), bg=CARD,
             fg=TEXT, justify="left").pack(anchor="w", padx=36)


def show_result(block, floor, room, block_name, floor_name, room_name):
    clear_card()
    found = room_name is not None
    status_text = "Кабинет найден" if found else "Кабинет не найден"
    status_color = SUCCESS if found else ERROR
    tk.Label(result_card, text=status_text, font=("Consolas", 11, "bold"),
             bg=CARD, fg=status_color).pack(anchor="w", padx=36, pady=(22, 0))
    sep_card()
    code_frame = tk.Frame(result_card, bg=CARD, padx=36, pady=6)
    code_frame.pack(fill="x")
    tk.Label(code_frame, text="КОД", font=("Consolas", 9, "bold"),
             bg=CARD, fg=MUTED).grid(row=0, column=0, sticky="w")
    tk.Label(code_frame, text=f"{block}{floor}{room:02d}", font=(
        "Consolas", 42, "bold"), bg=CARD, fg=ACCENT).grid(row=1, column=0, sticky="w")
    sep_card()
    rows = [
        ("КОРПУС",   f"Блок {block} — {block_name}"),
        ("ЭТАЖ",     f"Этаж {floor} — {floor_name}"),
        ("КАБИНЕТ",  f"№{room:02d}"),
    ]
    if found:
        rows.append(("ПРЕДМЕТ", room_name))
    details = tk.Frame(result_card, bg=CARD, padx=36, pady=12)
    details.pack(fill="x")
    for label, value in rows:
        fg_value = SUCCESS if (found and label == "ПРЕДМЕТ") else TEXT
        tk.Label(details, text=label, font=("Consolas", 8, "bold"),
                 bg=CARD, fg=MUTED, anchor="w").pack(fill="x", pady=(8, 0))
        tk.Label(details, text=value, font=("Consolas", 13, "bold"),
                 bg=CARD, fg=fg_value, anchor="w").pack(fill="x")
    if not found:
        tk.Label(result_card, text="Такого кабинета нет в базе.\nПроверь код или спроси у учителя.", font=(
            "Consolas", 10), bg=CARD, fg=ERROR, justify="left").pack(anchor="w", padx=36, pady=(10, 0))
    tk.Frame(result_card, bg=CARD, height=20).pack()


def search():
    code = entry_var.get().strip()
    if not code:
        show_placeholder()
        return
    parsed = parse_code(code)
    if parsed is None:
        show_error(
            "Введи минимум 3 цифры.\nНапример: 1236 — это блок 1, этаж 2, кабинет 36")
        return
    block, floor, room = parsed
    if block not in SCHOOL_INFO["blocks"]:
        show_error(
            f"Блока {block} не существует.\nДоступные блоки: {list(SCHOOL_INFO['blocks'].keys())}")
        return
    if floor not in SCHOOL_INFO["floors"]:
        show_error(
            f"Этажа {floor} не существует.\nДоступные этажи: {list(SCHOOL_INFO['floors'].keys())}")
        return
    block_name, floor_name, room_name = get_room_info(block, floor, room)
    show_result(block, floor, room, block_name, floor_name, room_name)


window = tk.Tk()
window.title("Навигатор по школе")
window.geometry("620x700")
window.resizable(False, False)
window.configure(bg=BG)
window.update_idletasks()
x = (window.winfo_screenwidth() - 620) // 2
y = (window.winfo_screenheight() - 700) // 2
window.geometry(f"620x700+{x}+{y}")
header = tk.Frame(window, bg=BG, pady=24)
header.pack(fill="x")
tk.Label(header, text="НАВИГАТОР ПО ШКОЛЕ", font=(
    "Consolas", 18, "bold"), bg=BG, fg=TEXT).pack()
tk.Label(header, text="Введи код кабинета — узнай где он",
         font=("Consolas", 10), bg=BG, fg=MUTED).pack(pady=(4, 0))
sep_main()
input_frame = tk.Frame(window, bg=CARD, pady=28, padx=36)
input_frame.pack(fill="x", padx=28, pady=(0, 4))
tk.Label(input_frame, text="КОД КАБИНЕТА", font=(
    "Consolas", 9, "bold"), bg=CARD, fg=MUTED).pack(anchor="w")
entry_row = tk.Frame(input_frame, bg=CARD)
entry_row.pack(fill="x", pady=(6, 0))
entry_var = tk.StringVar()
entry = tk.Entry(entry_row, textvariable=entry_var, font=("Consolas", 32, "bold"), bg="#0f2233",
                 fg=ACCENT, insertbackground=ACCENT, relief="flat", bd=0, width=8, justify="center")
entry.pack(side="left", ipady=10, ipadx=10)
entry.bind("<Return>", lambda e: search())
entry.focus()
btn = tk.Button(entry_row, text="->", font=("Consolas", 26, "bold"), bg=ACCENT, fg=BG, activebackground="#00aacc",
                activeforeground=BG, relief="flat", bd=0, padx=18, pady=8, cursor="hand2", command=search)
btn.pack(side="left", padx=(12, 0))
tk.Label(input_frame, text="Формат: [блок][этаж][кабинет]   Пример: 1236 — блок 1, этаж 2, каб. 36", font=(
    "Consolas", 9), bg=CARD, fg=MUTED).pack(anchor="w", pady=(10, 0))
sep_main()
result_outer = tk.Frame(window, bg=BG, padx=28)
result_outer.pack(fill="both", expand=True, pady=(0, 16))
result_card = tk.Frame(result_outer, bg=CARD,
                       highlightbackground=BORDER, highlightthickness=1)
result_card.pack(fill="both", expand=True, pady=(0, 8))
show_placeholder()
tk.Label(window, text="Нажми Enter или кнопку -> для поиска",
         font=("Consolas", 9), bg=BG, fg=MUTED).pack(pady=(0, 14))
window.mainloop()
