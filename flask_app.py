from flask import Flask, render_template_string, request

app = Flask(__name__)

form_html = """
<!doctype html>
<html>
<head>
    <title>Flask Demo</title>
</head>
<body>
    <h2>Enter Sensitive Information (Sample)</h2>
    <form method="POST">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        API Key: <input type="text" name="apikey"><br><br>
        IP Address: <input type="text" name="ip"><br><br>
        <input type="submit" value="Submit">
    </form>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        apikey = request.form.get("apikey")
        ip = request.form.get("ip")
        return f"<h2>Received:</h2><p>{username}, {password}, {apikey}, {ip}</p>"
    return render_template_string(form_html)

if __name__ == "__main__":
    app.run(debug=True)