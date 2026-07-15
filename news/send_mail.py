from email.message import EmailMessage
import smtplib
import ssl
import os 

def send_mail_tool(subject: str, content: str):
    SMTP_SERVER = "smtp.qq.com"
    SMTP_PORT = 465
    sender = os.environ["QQ_MAIL"]
    password = os.environ["QQ_PASS"]
    receivers = os.environ["REVEIVER_MAIL"]

    try:
        message = EmailMessage()
        message["To"] = receivers
        message["From"] = sender
        message["Subject"] = subject
        message.set_content(content, subtype='html')
    
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT,timeout=10, context=context) as server:
            server.login(sender, password)
            server.send_message(message)
            server.quit()
        print("邮件已成功发送！")
    except smtplib.SMTPAuthenticationError:
        print("❌ 认证失败：请检查用户名和授权码是否正确。")
    except smtplib.SMTPConnectError:
        print("❌ 连接失败：请检查网络或服务器地址/端口。")
    except smtplib.SMTPServerDisconnected:
        print("❌ 连接意外断开：可能是网络不稳定或发送频率过高。")
    except Exception as e:
        print(f"❌ 发送失败：{e}")