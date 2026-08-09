import datetime
import random
import smtplib

email = 'vishnukvmkd2002@gmail.com'
password = 'svtwokjshwwqsveu'

now = datetime.datetime.now()
this_day = now.weekday()
if this_day == 5:
    with open('quotes.txt') as file:
        all_data = file.readlines()
        data = random.choice(all_data)
    print(data)
    with smtplib.SMTP('smtp.gmail.com',587) as connection:
        connection.starttls()
        connection.login(user=email, password=password)
        connection.sendmail(
            from_addr=email,
            to_addrs=email,
            msg=f'Subject: Motivation for You\n\n{data}'
        )
