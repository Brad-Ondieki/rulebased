from flask import Flask
from routes.diseases import blueprint_bp
from routes.symptoms import blueprintBP
from routes.rules import blueprint_BP
from flask_cors import CORS
app = Flask(__name__)
CORS(app)

app.register_blueprint(
	blueprint_bp
)

app.register_blueprint(
	blueprintBP
)

app.register_blueprint(
	blueprint_BP
)

if __name__ == "__main__":
    app.run(debug=True)
