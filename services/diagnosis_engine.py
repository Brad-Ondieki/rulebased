from services.knowledge_bulider import (
    build_knowledge_base,
    build_synonyms
)


def diagnose(user_symptoms):

    diagnosis_symptoms = (
        build_knowledge_base()
    )

    synonyms = (
        build_synonyms()
    )

    highest_percentage = 0
    best_percentage=[]

    for diagnosis,symptoms in diagnosis_symptoms.items():

        score=0
        max_score=sum(
            symptoms.values()
        )

        if max_score==0:
            continue

        for user_symptom in user_symptoms:

            for actual_symptom, value in symptoms.items():

                if actual_symptom in user_symptom or user_symptom in actual_symptom:

                    score += value

                elif actual_symptom in synonyms:

                    for synonym in synonyms[actual_symptom]:

                        if user_symptom in synonym or synonym in user_symptom:

                            score += value

        percentage=(score/max_score)*100

        if percentage > highest_percentage:

            highest_percentage=percentage
            best_percentage=[diagnosis]

        elif percentage==highest_percentage:

            best_percentage.append(
                diagnosis
            )

    return (
        best_percentage,
        highest_percentage
    )
