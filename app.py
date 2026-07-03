from flask import Flask
from routes.diseases import blueprint_bp

app = Flask(__name__)

app.register_blueprint(
    blueprint_bp
)

if __name__ == "__main__":
    app.run(debug=True)
