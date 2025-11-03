import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# Email credentials
sender_email = "abdallaheid01@gmail.com"  # Replace with your email
receiver_email = "abdallah-eid@siemens-healthineers.com"  # Email you want to send to
password = ""  # Use an app password if using 2FA

# Create the email header
msg = MIMEMultipart()
msg['From'] = sender_email
msg['To'] = receiver_email
msg['Subject'] = "Subject of the email"

# Email body content
body = "This is a test email sent using Python."
msg.attach(MIMEText(body, 'plain'))

# Create the server and send the email
try:
    # Use Gmail's SMTP server
    server = smtplib.SMTP('smtp.gmail.com', 587)

    # Start TLS encryption
    server.starttls()

    # Login to the email server
    server.login(sender_email, password)

    # Convert the message to a string and send it
    text = msg.as_string()
    server.sendmail(sender_email, receiver_email, text)

    print("Email sent successfully!")
except smtplib.SMTPException as e:
    print(f"Failed to send email: {str(e)}")
finally:
    if server:
        server.quit()
