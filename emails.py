import re

def read_email():
    with open("email.txt", "r", encoding="utf-8") as file:
        return file.read()


def email_sender():
    text = read_email()
    return re.search(r"From: (.+)", text).group(1)


def email_recipient():
    text = read_email()
    return re.search(r"To: (.+)", text).group(1)


def email_subject():
    text = read_email()
    return re.search(r"Subject: (.+)", text).group(1)


def email_body():
    text = read_email()
    return text.split("\n\n", 1)[1]
