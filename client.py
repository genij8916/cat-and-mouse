import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---- функции ----
def create_field(size):
    global buttons, grid_state, ready, tank_limit, tanks_placed, btn_size

    ready = False
    tanks_placed = 0

    # лимит танков и размер кнопок (масштабируем под размер окна)
    if size == 5:
        tank_limit = 3
        btn_size = 80
    elif size == 7:
        tank_limit = 5
        btn_size = 60
    elif size == 10:
        tank_limit = 7
        btn_size = 50
    else:
        tank_limit = 3
        btn_size = 80

    # закрываем старое поле
    for widget in field_frame.winfo_children():
        widget.destroy()

    rows = cols = size
    grid_state = [[0]*cols for _ in range(rows)]
    buttons = []

    for i in range(rows):
        row_buttons = []
        for j in range(cols):
            btn = ctk.CTkButton(field_frame, text="", width=btn_size, height=btn_size,
                                 command=lambda i=i, j=j: place_tank(i, j))
            btn.grid(row=i, column=j, padx=5, pady=5)
            row_buttons.append(btn)
        buttons.append(row_buttons)

def place_tank(i, j):
    global tanks_placed
    if ready:
        print("Вы уже подтвердили готовность")
        return
    if grid_state[i][j] == 0:
        if tanks_placed < tank_limit:
            grid_state[i][j] = 1
            buttons[i][j].configure(text="T", fg_color="red")
            tanks_placed += 1
            print(f"Танк на {i},{j} ({tanks_placed}/{tank_limit})")
        else:
            print(f"Лимит танков достигнут ({tank_limit})")

def start_game():
    size = int(size_option.get().split('x')[0])
    create_field(size)

def confirm_ready():
    global ready
    if tanks_placed == 0:
        print("Сначала поставьте хотя бы один танк!")
        return
    ready = True
    print(f"Игрок готов! ({tanks_placed}/{tank_limit})")
    for row in buttons:
        for btn in row:
            btn.configure(state="disabled")

def exit_game():
    app.destroy()

# ---- главное окно ----
app = ctk.CTk()
app.title("Танковая битва")

# фиксированный размер окна
window_width = 1000
window_height = 800

# центрирование окна на экране
screen_width = app.winfo_screenwidth()
screen_height = app.winfo_screenheight()
x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)
app.geometry(f"{window_width}x{window_height}+{x}+{y}")
app.resizable(False, False)

# Заголовок
title = ctk.CTkLabel(app, text="ТАНКОВАЯ БИТВА", font=("Arial", 36))
title.pack(pady=20)

# Выбор размера поля
size_label = ctk.CTkLabel(app, text="Выберите размер поля:", font=("Arial", 18))
size_label.pack(pady=5)

size_option = ctk.CTkOptionMenu(app, values=["5x5", "7x7", "10x10"])
size_option.pack(pady=5)

start_button = ctk.CTkButton(app, text="Создать поле", command=start_game, width=200, height=50)
start_button.pack(pady=10)

# Фрейм для поля
field_frame = ctk.CTkFrame(app)
field_frame.pack(pady=20, padx=20)

# Кнопка "Готов к битве"
ready_button = ctk.CTkButton(app, text="Готов к битве", command=confirm_ready, width=200, height=50)
ready_button.pack(pady=10)

# Кнопка "Выход"
exit_button = ctk.CTkButton(app, text="Выход", command=exit_game, width=200, height=50, fg_color="gray")
exit_button.pack(pady=10)

# Списки и флаги
buttons = []
grid_state = []
ready = False
tank_limit = 3
tanks_placed = 0
btn_size = 80

app.mainloop()