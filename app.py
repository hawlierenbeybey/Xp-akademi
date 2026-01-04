from flask import Flask, render_template, request
import json, os

app = Flask(__name__)
DATA_FILE = "data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"xp": 0, "log": []}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.route("/", methods=["GET", "POST"])
def home():
    data = load_data()
    reply = ""
    if request.method == "POST":
        msg = request.form.get("message", "").lower()
        if "x+5=12" in msg:
            reply = "Çözüm: x+5=12 → x=7 🎉 +10 XP"
            data["xp"] += 10
            data["log"].append("Matematik sorusu çözüldü, +10 XP")
        else:
            reply = "Şu an sadece matematik sorularını cevaplıyorum."
        save_data(data)
    return render_template("chat.html", xp=data["xp"], log=data["log"], reply=reply)

if __name__ == "__main__":
    app.run(debug=True)
    git add .
    from flask import Flask, jsonify
import json

app = Flask(__name__)

@app.route("/")
def home():
    with open("data.json") as f:
        data = json.load(f)
    return jsonify(data)