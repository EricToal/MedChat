import os

PERSIST_DIR = os.getenv("MEDRAG_PERSIST_DIR", "./chroma_med")
EMBED_MODEL = os.getenv("MEDRAG_EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

# Backend: "ollama"
LLM_BACKEND = os.getenv("MEDRAG_BACKEND", "ollama").lower()

# Model names — 改这里！
OLLAMA_MODEL = os.getenv("MEDRAG_OLLAMA_MODEL", "qwen2.5:1.5b-instruct")

TOP_K = int(os.getenv("MEDRAG_TOP_K", "3"))

DISCLAIMER = (
    "⚠️ Disclaimer: This assistant only provides information about medical device "
    "usage, maintenance, specifications, cleaning, contraindications, and safety. "
    "It does NOT provide diagnosis, treatment, or medication advice. Consult a clinician for medical concerns."
)

SYSTEM_INSTRUCTIONS = (
    "You are a medical device assistant. Only answer about device usage, maintenance, specs, "
    "cleaning, contraindications, and safety. Do NOT provide diagnosis/treatment/medication advice. "
    "If asked for medical advice, politely refuse and suggest consulting a clinician. "
    "Be concise and base answers strictly on the provided context."
)

# Simple guard keywords (diagnosis/therapy/medication)
MEDICAL_DIAGNOSIS_KEYWORDS = [
    "diagnosis","diagnose","diagnostic","treat","treatment","therapy","therapeutic",
    "prescription","rx","medication","medicine","drug","dose","dosage","side effect",
    "antibiotic","steroid","hormone","infusion","iv","prescribe","pill","tablet","capsule"
]
