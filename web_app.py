from flask import Flask, render_template
import os

app = Flask(__name__,
            static_folder=os.path.join(os.path.dirname(__file__), 'web/static'),
            template_folder=os.path.join(os.path.dirname(__file__), 'web/static'))

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    # For hosting: change host and port as needed
    # Local: http://localhost:5000
    # Network: http://<YOUR_IP>:5000
    app.run(debug=True, host="0.0.0.0", port=5000)

