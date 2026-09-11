from flask import Blueprint, request, jsonify
import sqlite3
from database.connection import get_connection

blueprint_BP = Blueprint("Rules_BP", __name__)

@blueprint_BP.route("/rules", methods = ["GET"])

def get_rules():
	conn = get_connection()
	conn.row_factory = sqlite3.Row
	cursor = conn.cursor()

	cursor.execute("""

		SELECT

		disease_symptom_combo.id,
		disease_only.disease,
		symptoms_only.symptom,
		disease_symptom_combo.weight

		FROM disease_symptom_combo

		JOIN disease_only
		   ON disease_symptom_combo.disease_id = disease_only.id

		JOIN symptoms_only
		   ON disease_symptom_combo.symptoms_id = symptoms_only.id

	""")

	combo = [dict(row) for row in cursor.fetchall()]
	conn.close()
	return jsonify(combo)

