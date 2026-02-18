from flask import Flask, render_template, request
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
app = Flask(__name__)
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        sender_email = request.form.get("sender_email")
        sender_password = request.form.get("sender_password")
        receiver_email = request.form.get("receiver_email")
        subject = request.form.get("subject")
        message_body = request.form.get("message")

        try:
            msg = MIMEMultipart()
            msg["From"] = sender_email
            msg["To"] = receiver_email
            msg["Subject"] = subject

            msg.attach(MIMEText(message_body, "plain"))

            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, receiver_email, msg.as_string())
            server.quit()

            return render_template("success.html", receiver=receiver_email)

        except Exception as e:
            return f"Error occurred: {str(e)}"

    return render_template("index.html")
if __name__ == "__main__":
    app.run(debug=True)

