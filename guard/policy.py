from config.settings import MEDICAL_DIAGNOSIS_KEYWORDS, DISCLAIMER

def is_medical_query(text: str) -> bool:
    t = text.lower()
    return any(k in t for k in MEDICAL_DIAGNOSIS_KEYWORDS)

def refuse_medical() -> str:
    return (
        "Sorry, I can’t provide diagnosis, treatment, or medication advice. "
        "Please consult a clinician or emergency care for medical concerns.\n\n"
        + DISCLAIMER
    )
