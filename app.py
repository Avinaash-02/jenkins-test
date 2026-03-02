from flask import Flask

app = Flask(__name__)
@app.route("/")
def home():
    return "<center> <h1> This is the python based docker app </h1></center>"
if __name__ == "__main__":
    app.run(host="0.0.0.0",port = "5000")