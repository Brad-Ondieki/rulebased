from flask import Blueprint, request, jsonify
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
    cursor = conn.cursor()

    cursor.execute("""

           SELECT * FROM disease_only

          """)

    diseases = cursor.fetchall()

    conn.close()

    return jsonify(diseases)


@blueprint_bp.route(
      "/diseases",
      methods = ["POST"]
)

def add_diseases():

    data = request.get_json()

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute("""

           INSERT INTO disease_only (disease) VALUES (?)

         """,

          (data["disease"],)

         )

    conn.close()

    return jsonify({

         "message":"disease added"

        })

