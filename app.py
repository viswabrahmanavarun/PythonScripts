from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, this is a test app!"

if __name__ == "__main__":
    app.run(port=5000)  # Make sure this port matches your health_checker.py
# To run the app, use the command: python app.py