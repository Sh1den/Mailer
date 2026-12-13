import socket
import time
import smtplib
import configparser
from email.message import EmailMessage


def validation(email,message):
    if len(email) == 0 or len(email) > 50 or email.count("@") != 1 or email.count(".") == 0:
        return "Invalid email"
    elif len(message) == 0 or len(message) > 500:
        return "Invalid message"
    return False


def smtp_request(string):
    email,message = string.split(":",1)
    config = configparser.ConfigParser()
    config.read("config.ini")
    is_error = validation(email,message)
    if is_error:
        raise ValueError(is_error)
    msg = EmailMessage()
    msg['Subject'] = f'[Ticket#{int(time.time())}] Mailer'
    msg['From'] = config['EMAIL']['EMAIL_LOGIN']
    msg['To'] = email
    msg.set_content(message)

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(config['EMAIL']['EMAIL_LOGIN'], config['EMAIL']['EMAIL_PASSWORD'])
        smtp.send_message(msg)


with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.bind(('127.0.0.1',3042))
    s.listen()
    conn,addr = s.accept()
    with conn:
        while True:
            mes = conn.recv(1024)
            if not mes: break
            print(mes.decode("UTF-8"))
            try:
                smtp_request(mes.decode("UTF-8"))
            except ValueError as ve:
                conn.sendall(str(ve).encode("UTF-8"))
            else:
                conn.sendall(b'OK')
print("Connection closed")