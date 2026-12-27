from pathlib import Path
from random import randint
import pandas
import datetime as dt
import smtplib
import os
BASE_DIR = Path(__file__).parent
MY_EMAIL = os.environ["EMAIL"]
PASSWORD = os.environ["EMAIL_PASSWORD"]


now = dt.datetime.now()
today_day = now.day
today_month = now.month
today = (today_month , today_day)

data = pandas.read_csv(BASE_DIR/"birthdays.csv")
birthday_data = {(data_row.month , data_row.day) : data_row for (index , data_row) in data.iterrows()}

if today in birthday_data:
    birthday_person = birthday_data[today]
    file_path = f"{BASE_DIR}/letter_templates/letter_{randint(1 ,3)}.txt"
    with open(BASE_DIR/file_path , "r") as letter:
        letter_data= letter.read()
        contents = letter_data.replace("[NAME]" , birthday_person["name"])

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL , password=PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL , 
            to_addrs=birthday_person.email,
            msg=f"Subject: Happy Birthday!\n\n{contents}"
        )
