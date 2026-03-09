import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Танковая битва")

# центрирование главного окна
window_width = 500
window_height = 450

screen_width = app.winfo_screenwidth()
screen_height = app.winfo_screenheight()

x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (window_height / 2))

app.geometry(f"{window_width}x{window_height}+{x}+{y}")

# функции
def start_game():
    play_window = ctk.CTkToplevel(app)
    play_window.title("Выбор режима")
    play_window.geometry("300x200")

    label = ctk.CTkLabel(play_window, text="Выберите режим игры", font=("Arial", 18))
    label.pack(pady=20)

    bot_button = ctk.CTkButton(play_window, text="Играть с ботом", command=lambda: print("Игра с ботом"))
    bot_button.pack(pady=10)

    friend_button = ctk.CTkButton(play_window, text="Играть с другом", command=lambda: print("Игра с другом"))
    friend_button.pack(pady=10)


def show_rules():
    rules_window = ctk.CTkToplevel(app)
    rules_window.title("Правила")
    rules_window.geometry("400x200+0+0")

    text = """
Игроки по очереди стреляют по клеткам поля.
Каждый игрок имеет танк.
Кто первым уничтожит танк противника — побеждает.
"""

    label = ctk.CTkLabel(rules_window, text=text, wraplength=350)
    label.pack(pady=20, padx=20)

# рамка меню
frame = ctk.CTkFrame(app)
frame.pack(pady=40, padx=40, fill="both", expand=True)

title = ctk.CTkLabel(frame, text="ТАНКОВАЯ БИТВА", font=("Arial", 30))
title.pack(pady=20)

size_label = ctk.CTkLabel(frame, text="Размер поля")
size_label.pack(pady=5)

size_option = ctk.CTkOptionMenu(frame, values=["5x5", "7x7", "10x10"])
size_option.pack(pady=5)

play_button = ctk.CTkButton(frame, text="Играть", command=start_game)
play_button.pack(pady=10)

rules_button = ctk.CTkButton(frame, text="Правила", command=show_rules)
rules_button.pack(pady=10)

exit_button = ctk.CTkButton(frame, text="Выход", command=app.destroy)
exit_button.pack(pady=10)

app.mainloop()
