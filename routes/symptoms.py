from flask import Blueprint, request, jsonify
import sqlite3
from database.connection import get_connection

blueprintBP = Blueprint("symptomsBP", __name__)

@blueprintBP.route("/symptoms", methods = ["GET"])

def get_symptoms():
	conn = get_connection()
	conn.row_factory = sqlite3.Row
	cursor = conn.cursor()

	cursor.execute("""

	SELECT * FROM symptoms_only

	""")

	symptoms = [dict(row) for row in cursor.fetchall()]
	conn.close()
	return jsonify(symptoms)

@blueprintBP.route("/symptoms", methods = ["POST"])

def post_symptoms():
	data = request.get_json()
	symptom = data["symptom"].strip().lower()
	conn = get_connection()
	cursor = conn.cursor()

	cursor.execute(""" SELECT id
                           FROM symptoms_only
                           WHERE LOWER (symptom) = LOWER (?)

	""", (symptom,)
	)

	existing_symptoms = cursor.fetchone()
	if existing_symptoms:
		conn.close()
		return jsonify({"message": "symptom already in database"}), 400

	cursor.execute(""" INSERT INTO symptoms_only (symptom) VALUES (?)


	""", (symptom,)
	)

	conn.commit()
	conn.close()

	return jsonify({"message":"symptom added"})

@blueprintBP.route("/symptoms/<int:id>", methods = ["DELETE"])

def delete_symptoms(id):
	conn = get_connection()
	cursor = conn.cursor()

	cursor.execute(""" DELETE FROM symptoms_only WHERE id = ?


	""", (id,)
	)

	conn.commit()
	conn.close()


	return jsonify({"message":"symptom deleted"})
