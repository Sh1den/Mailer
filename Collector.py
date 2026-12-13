import time
import imaplib
import email
import re
import configparser

config = configparser.ConfigParser()
config.read("config.ini")

def check_title_messages(email_log,password):

        with imaplib.IMAP4_SSL("imap.gmail.com",993) as imap:
            rc,resp = imap.login(email_log,password)
            if rc != 'OK':
                raise ValueError("Login failed")

            imap.select("inbox")
            typ, data = imap.search(None, "UNSEEN")
            if typ != 'OK':
                raise ValueError("Error searching inbox")

            for mes_id in data[0].split():
                typ, msg_data = imap.fetch(mes_id, '(RFC822)')
                if typ != 'OK':
                    raise ValueError("Error fetching email")
        
                msg = email.message_from_bytes(msg_data[0][1])
                pattern = r'\[Ticket\s*#(\d+)\]\s*Mailer'
                match = re.search(pattern, msg['Subject'])
                if match:
                    ticket_number = match.group(0)
                    return ticket_number
                else:
                    print(msg["Subject"])
                    raise ValueError("Error Ticket")


config = configparser.ConfigParser()
config.read("config.ini")
period = int(config["EMAIL"]["PERIOD_CHECK"])
while True:
    try:
        ticket = check_title_messages(config['EMAIL']['EMAIL_LOGIN'], config['EMAIL']['EMAIL_PASSWORD'])
        print(f"Ticket found: {ticket}")
        with open("success_request.txt","a") as f:
            f.write(ticket+"\n")
    except Exception as e:
        with open("error_request.log","a") as f:
            f.write(str(e) + "\n")
        print(f"Error: {e}")
    time.sleep(period)

        