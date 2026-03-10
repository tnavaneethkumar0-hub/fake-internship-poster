from flask import Flask, render_template, request
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
import cv2
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
def detect_fake(text):

    text = text.lower()
    reasons = []

    if "registration fee" in text or "pay" in text:
        reasons.append("Asking for payment")

    if "@gmail.com" in text or "@yahoo.com" in text:
        reasons.append("Using free email instead of company email")

    if "earn 50000" in text or "100000 salary" in text:
        reasons.append("Unrealistic salary")

    if "limited seats hurry" in text:
        reasons.append("Urgency tactic")

    if len(reasons) > 0:
        return "FAKE", reasons
    else:
        return "LIKELY REAL", ["No suspicious pattern found"]


@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    text = ""
    reasons = []

    if request.method == "POST":
        file = request.files["poster"]

        if file:
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(filepath)

            img = cv2.imread(filepath)
            text = pytesseract.image_to_string(img)

            result, reasons = detect_fake(text)

    return render_template("index.html", result=result, text=text, reasons=reasons)

if __name__ == "__main__":
    app.run(debug=True)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
