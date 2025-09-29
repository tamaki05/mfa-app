import pyotp
import smtplib
from email.mime.text import MIMEText
from flask import Flask, render_template, request, redirect, url_for
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = os.getenv("SMTP_PORT")
OTP_SECRET = os.getenv("OTP_SECRET")  # .env に固定のランダム文字列を入れる


@app.route("/", methods=["GET", "POST"])
def login():
    """
    ログイン
    """
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == "test" and password == "password": # 一旦固定値
            # OTP生成
            totp = pyotp.TOTP(OTP_SECRET)
            code = totp.now()

            # メール送信
            send_otp_via_email(username, code)

            return redirect(url_for("verify"))
        else:
            return "ログイン失敗"
    return render_template("login.html")


@app.route("/verify", methods=["GET", "POST"])
def verify():
    """
    OTP認証
    """
    if request.method == "POST":
        user_input = request.form["otp"]
        print(user_input)
        totp = pyotp.TOTP(OTP_SECRET)

        if totp.verify(user_input):
            return "✅ ログイン成功！"
        else:
            return "❌ OTPが間違っています"

    return """
        <h2>OTP認証</h2>
        <form method="POST">
          6桁コード: <input type="text" name="otp"><br>
          <input type="submit" value="送信">
        </form>
    """


def send_otp_via_email(to_email, code):
    """
    メール送信
    """
    msg = MIMEText(f"あなたのログイン認証コードは: {code}")
    msg["Subject"] = "ログイン用OTPコード"
    msg["From"] = SENDER_EMAIL
    msg["To"] = SENDER_EMAIL  # 今回は固定（本番ならユーザーのメールアドレス）

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)


if __name__ == "__main__":
    app.run(debug=True)
