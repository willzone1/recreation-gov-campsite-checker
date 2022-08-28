import smtplib, ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import configparser

config = configparser.ConfigParser()
config.read_file(open('config.cfg'))

sender_email = config.get('EMAIL', 'sender_email')
receiver_email = config.get('EMAIL', 'receiver_email')

# subject = "SUBJECT"
# body = "BODY-ODY-ODY-ODY-ATI-ATI-ATI\nNEWLINE\nNEWLINE"
# message = """\
# Subject: {}
# {}
# """.format(subject, body)
message = MIMEMultipart("alternative")
message["Subject"] = "SUBJECT"
message["From"] = sender_email
message["To"] = receiver_email

# Create the plain-text and HTML version of your message
text = """\
BODY-ODY-ODY-ODY-ATI-ATI-ATI\n
NEWLINE\n
NEWLINE
"""

part1 = MIMEText(text, "plain")
message.attach(part1)

# Create a secure SSL context
context = ssl.create_default_context()

with smtplib.SMTP_SSL(config.get('EMAIL', 'sender_smtp_server'), config.get('EMAIL', 'sender_smtp_port'), context=context) as server:
    server.login(sender_email, config.get('EMAIL', 'sender_password'))
    server.sendmail(sender_email, receiver_email, message.as_string())
