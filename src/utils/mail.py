from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr, BaseModel
from typing import List




conf = ConnectionConfig(
    MAIL_USERNAME = "ganeshkethavath451@gmail.com",
    MAIL_PASSWORD = "erdw blqi ydij mqae",
    MAIL_FROM = "ganeshkethavath451@gmail.com",
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.gmail.com",
    MAIL_FROM_NAME="Ganesh",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)




async def send_email(emails: List[str]) :
    html = """<p>Thanks For Registration our team will connect you soon!</p> """

    message = MessageSchema(
        subject="Fastapi-Mail module",
        recipients=[emails],
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    return {"message": "email has been sent"}