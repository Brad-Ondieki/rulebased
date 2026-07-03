from database.connection import get_connection


def get_data():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT
        disease_only.disease,
        symptoms_only.symptom,
        disease_symptom_combo.weight

        FROM disease_symptom_combo

        JOIN disease_only
        ON disease_symptom_combo.disease_id=disease_only.id

        JOIN symptoms_only
        ON disease_symptom_combo.symptoms_id=symptoms_only.id

    """)

    data = cursor.fetchall()

    conn.close()

    return data


def get_synonyms():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT
        synonym_part1.Reference,
        synonym_part2.Refered

        FROM part1_part2

        JOIN synonym_part1
        ON part1_part2.reference_id=synonym_part1.id

        JOIN synonym_part2
        ON part1_part2.refered_id=synonym_part2.id

    """)

    data = cursor.fetchall()

    conn.close()

    return data


def build_knowledge_base():

    rows = get_data()

    diagnosis_dict = {}

    for disease,symptom,weight in rows:

        if disease not in diagnosis_dict:
            diagnosis_dict[disease]={}

        diagnosis_dict[disease][symptom]=weight

    return diagnosis_dict


def build_synonyms():

    rows = get_synonyms()

    synonyms = {}

    for symptom,synonym in rows:

        if symptom not in synonyms:
            synonyms[symptom]=[]

        synonyms[symptom].append(
            synonym
        )

    return synonyms
