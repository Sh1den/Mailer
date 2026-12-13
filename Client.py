import socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(('127.0.0.1', 3042))
    while True:
        print("Введите email-адрес: ",end ='')
        email = input()
        print("Введите сообщение: ",end ='')
        message = input()
        s.sendall(f"{email}:{message}".encode("UTF-8"))
        mes = s.recv(1024)
        if mes == b'OK':
            print("Сообщение отправлено")
            break
        else:
            print("Ошибка отправки сообщения, попробуйте еще раз.")