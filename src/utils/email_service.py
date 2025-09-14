import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from src.config import Config

def send_email(recipient, subject, body):
    """
    Send an email using SMTP
    """
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = Config.MAIL_USERNAME
        msg['To'] = recipient
        msg['Subject'] = subject
        
        # Add body to email
        msg.attach(MIMEText(body, 'plain'))
        
        # Create server
        server = smtplib.SMTP(Config.MAIL_SERVER, Config.MAIL_PORT)
        server.starttls()
        server.login(Config.MAIL_USERNAME, Config.MAIL_PASSWORD)
        
        # Send email
        text = msg.as_string()
        server.sendmail(Config.MAIL_USERNAME, recipient, text)
        server.quit()
        
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

def send_application_confirmation(application):
    """
    Send confirmation email for application submission
    """
    subject = "Application Submission Confirmation"
    body = f"""
Dear {application.first_name} {application.last_name},

Thank you for submitting your application for the position at our organization.

Your application reference number is: {application.ref_number}

We have received your application and will review it carefully. 
If your qualifications match our requirements, we will contact you for the next steps.

Please keep your reference number for future correspondence.

Best regards,
Recruitment Team
"""
    return send_email(application.email, subject, body)