import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from config import get_smtp_credentials

def send_email_with_attachments(recipient_email, subject, body_text, attachments):
    smtp_server, smtp_port, sender_email, sender_pass = get_smtp_credentials()
    
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg['Subject'] = subject
    
    msg.attach(MIMEText(body_text, 'plain'))
    
    for filename, filedata, mime_type in attachments:
        maintype, subtype = mime_type.split('/', 1)
        part = MIMEBase(maintype, subtype)
        part.set_payload(filedata)
        encoders.encode_base64(part)
        part.add_header('Content-Disposition', f'attachment; filename="{filename}"')
        msg.attach(part)
    
    if int(smtp_port) == 465:
        server = smtplib.SMTP_SSL(smtp_server, int(smtp_port), timeout=15)
    else:
        server = smtplib.SMTP(smtp_server, int(smtp_port), timeout=15)
        server.starttls()
    
    server.login(sender_email, sender_pass)
    server.send_message(msg)
    server.quit()
    return True
