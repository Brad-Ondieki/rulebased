from flask import Blueprint, request, jsonify
import sqlite3
from database.connection import get_connection

blueprint_bp = Blueprint(
       "disease_bp",
        __name__
)
@blueprint_bp.route(
      "/diseases",
      methods = ["GET"]
)


def get_diseases():

    conn = get_connection()

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""

           SELECT * FROM disease_only

          """)

    diseases = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return jsonify(diseases)


@blueprint_bp.route(
      "/diseases",
      methods = ["POST"]
)

def add_diseases():

    data = request.get_json()
    disease = data["disease"].strip().lower()
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

           SELECT id
           FROM disease_only
           WHERE LOWER (disease) = LOWER (?)

         """,(disease,)

          )

    existing_disease = cursor.fetchone()

    if existing_disease:

        conn.close()

        return jsonify({"message": "disease already in database"}), 400

    cursor.execute("""

           INSERT INTO disease_only (disease)
           VALUES (?)

    """, (disease,))

    conn.commit()

    conn.close()

    return jsonify({

         "message":"disease added"

        })

@blueprint_bp.route(
     "/diseases/<int:id>",
     methods = ["DELETE"]
)

def delete_disease(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

               DELETE FROM disease_only
               WHERE id = ?

               """,
               (id,)
              )
    conn.commit()
    conn.close()

    return  jsonify({

            "message":"disease deleted"

            })
