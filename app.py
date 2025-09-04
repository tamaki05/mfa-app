from flask import Flask, request, render_template

app = Flask(__name__)
app.secret_key = "secret_key"

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == "testuser" and password == "password123":
            return "ログイン成功！次にOTP送信処理を追加できます。"
        else:
            return "ユーザーIDまたはパスワードが違います。"

    # GET時に login.html を表示
    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug=True)
