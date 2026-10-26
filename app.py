from flask import Flask, render_template, request
from phishing_detector import check_url

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    url = ""

    if request.method == "POST":
        url = request.form.get("url", "").strip()

        if url:
            signs = check_url(url)

            if signs:
                result = "Warning: Suspicious signs found! " + ", ".join(signs)
            else:
                result = "No suspicious signs detected by basic checks."

    return render_template("index.html", result=result, url=url)

if __name__ == "__main__":
    app.run(debug=True) 
