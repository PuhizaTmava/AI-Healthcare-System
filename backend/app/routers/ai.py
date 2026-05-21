from fastapi import APIRouter

from app.schemas.ai_schema import SymptomRequest
from app.services.openai_service import ask_ai

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)


@router.post("/symptoms")
def analyze_symptoms(data: SymptomRequest):

    symptoms = data.symptoms.lower()

    if "chest" in symptoms or "heart" in symptoms or "shortness of breath" in symptoms:
        specialist = "Cardiologist"

    elif "skin" in symptoms or "rash" in symptoms or "acne" in symptoms:
        specialist = "Dermatologist"

    elif "eye" in symptoms or "vision" in symptoms:
        specialist = "Ophthalmologist"

    elif "headache" in symptoms or "migraine" in symptoms or "dizzy" in symptoms:
        specialist = "Neurologist"

    elif "ear" in symptoms or "nose" in symptoms or "throat" in symptoms:
        specialist = "ENT Specialist"

    elif "tooth" in symptoms or "teeth" in symptoms or "gum" in symptoms:
        specialist = "Dentist"

    elif "stomach" in symptoms or "abdominal" in symptoms or "nausea" in symptoms or "vomit" in symptoms:
        specialist = "Gastroenterologist"

    elif "bone" in symptoms or "back pain" in symptoms or "knee" in symptoms or "joint" in symptoms:
        specialist = "Orthopedic Doctor"

    elif "fever" in symptoms or "flu" in symptoms or "cold" in symptoms or "cough" in symptoms:
        specialist = "General Doctor"

    else:
        specialist = "General Doctor"

    return {
        "symptoms": data.symptoms,
        "recommended_specialist": specialist
    }

@router.post("/chat")
def ai_chat(data: SymptomRequest):

    response = ask_ai(data.symptoms)

    return {
        "question": data.symptoms,
        "response": response
    }