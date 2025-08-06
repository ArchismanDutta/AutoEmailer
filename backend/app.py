from flask import Flask, request, jsonify
from templates import TEMPLATES
from config import EMAIL_USER, EMAIL_PASSWORD, TO_EMAIL, CC_EMAILS
import yagmail
from flask_cors import CORS
from datetime import datetime  # ✅ add this

app = Flask(__name__)
CORS(app)

@app.route('/send', methods=['POST'])
def send_email():
    data = request.json
    template_type = data.get('template')
    task = data.get('task')

    if template_type not in TEMPLATES:
        return jsonify({"error": "Invalid template selected"}), 400

    body = TEMPLATES[template_type].format(task=task)
    today = datetime.today().strftime("%d %b %Y")  # 🗓️ Format: 06 Aug 2025
    subject = f"Today's work update - {today}"

    try:
        yag = yagmail.SMTP(EMAIL_USER, EMAIL_PASSWORD)
        yag.send(to=TO_EMAIL, cc=CC_EMAILS, subject=subject, contents=body)
        return jsonify({"message": "Email sent successfully!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
