import smtplib
from pathlib import Path
import datetime as dt
from random import choice

BASE_DIR = Path(__file__).parent
# sender
my_email = "sonitanmey@gmail.com"
password = "dwlqakerfcuznmlj"

current_timeline = dt.datetime.now()  
day_of_week = current_timeline.weekday()

def send_quote():
    choosen_quote = choice(quotes)
    with smtplib.SMTP("smtp.gmail.com") as connection: 
        connection.starttls()
        connection.login(user=my_email , password= password)
        connection.sendmail(
            from_addr=my_email , 
            to_addrs="mayyy3543@gmail.com" , 
            msg=f"Subject:Today's quote.\n\n {choosen_quote}\n    Thank you."
        )
    
if day_of_week == 4:
    with open(BASE_DIR/"quotes.txt" , mode="r") as data:
        quotes = data.readlines()
        send_quote()
    
