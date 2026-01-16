import smtplib 

sender = "iannohmegatron@gmail.com"
receiver = "mzozanation2@gmail.com"
password = "(ian71B+)"
subject = " python email test"
body = "i wrote an email"

#header
message = f""" From: Manna Mzoza{sender}
To: Dracula {receiver}
subject : {subject}\n
{body}

"""

server = smtplib.SMTP("smtp.gmail.com",587) #custom port for email
server.starttls()

try:
    server.login(sender,password)
    print("logged in ....")
    server.sendmail(sender,receiver,message)
    print("Email has been sent!")

except smtplib.SMTPAuthenticationError:
    print("unable to sign in ...")