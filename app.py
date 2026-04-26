from flask import Flask, request, jsonify
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from flask_cors import CORS   # ✅ move here

app = Flask(__name__)
CORS(app)  # ✅ move here

# Connect Google Sheets
scope = ["https://spreadsheets.google.com/feeds",
         "https://www.googleapis.com/auth/drive"]

creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

sheet = client.open("CodeIQ DataBase")  # ⚠️ spelling check!

# Add Question API
@app.route('/add-question', methods=['POST'])
def add_question():
    data = request.json

    ws = sheet.worksheet(data["language"])

    ws.append_row([
        data["sno"],
        data["question"],
        data["category"],
        data["level"],
        data["A"],
        data["B"],
        data["C"],
        data["D"],
        data["correct"],
        data["explanation"]
    ])

    return jsonify({"msg": "Added successfully"})

# ✅ keep run at LAST
app.run(debug=True)