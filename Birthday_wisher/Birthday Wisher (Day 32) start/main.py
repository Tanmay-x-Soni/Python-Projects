import smtplib
# sender
my_email = "sonitanmey@gmail.com"
password = "dwlqakerfcuznmlj"

with smtplib.SMTP("smtp.gmail.com") as connection: 
    connection.starttls()
    connection.login(user=my_email , password= password)
    connection.sendmail(
        from_addr=my_email , 
        to_addrs="mayyy3543@gmail.com" , 
        msg="Subject:Hello\n\n This is the body of my email."
    )
  