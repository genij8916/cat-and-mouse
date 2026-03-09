import socket
import threading

# ---- настройки сервера ----
HOST = "0.0.0.0"  # слушать все интерфейсы
PORT = 5555       # порт сервера

clients = []  # список подключённых игроков

# функция для обработки одного клиента
def handle_client(conn, addr):
    print(f"[ПОДКЛЮЧЕН] {addr}")
    while True:
        try:
            data = conn.recv(1024).decode()  # получаем данные
            if not data:
                break
            print(f"[ОТ {addr}] {data}")

            # рассылаем всем остальным игрокам
            for client in clients:
                if client != conn:
                    client.send(data.encode())
        except:
            break

    # отключение клиента
    print(f"[ОТКЛЮЧЕН] {addr}")
    clients.remove(conn)
    conn.close()

# ---- запуск сервера ----
def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(2)  # максимум 2 игрока
    print(f"[СЕРВЕР ЗАПУЩЕН] Ожидание игроков на {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()
        if len(clients) >= 2:
            # если подключилось больше 2 игроков
            conn.send("Сервер переполнен".encode())
            conn.close()
            continue

        clients.append(conn)
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()

# запуск сервера
start_server()