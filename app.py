from flask import Flask, render_template, request
from core.scanner import scan_subnet, get_devices

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/scan", methods=["POST"])
def scan():
    subnet = request.form.get("subnet")
    results = scan_subnet(subnet)
    return render_template("results.html", results=results)

@app.route("/devices")
def devices():
    results = get_devices()
    return render_template("results.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)
