# ui/gradio_app.py — Robust callback (works with both text-mode and messages-mode)
import gradio as gr
from typing import List, Dict

from config.settings import (
    SYSTEM_INSTRUCTIONS, TOP_K, DISCLAIMER,
    PERSIST_DIR, EMBED_MODEL, OLLAMA_MODEL,
)
from ingestion.loader import load_raw_docs
from ingestion.splitter import split_docs
from ingestion.vectorstore import build_or_load_vectorstore
from retriever.retriever import retrieve
from local_llm.backends import call_ollama
from guard.policy import is_medical_query, refuse_medical

# -------------------- Build / load vector store --------------------
RAW = load_raw_docs()
CHUNKS = split_docs(RAW)
VS = build_or_load_vectorstore(PERSIST_DIR, EMBED_MODEL, CHUNKS)

# ---- helpers ------------------------------------------------------
def to_ollama_messages_from_text_mode(message: str, history: List[List[str]]) -> List[Dict[str, str]]:
    """Convert (message, history) -> OpenAI-style messages for Ollama."""
    msgs = [{"role": "system", "content": SYSTEM_INSTRUCTIONS}]
    for u, a in (history or []):
        if u:
            msgs.append({"role": "user", "content": u})
        if a:
            msgs.append({"role": "assistant", "content": a})
    msgs.append({"role": "user", "content": message})
    return msgs

def to_ollama_messages_from_messages_mode(messages: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """Inject system prompt at the beginning if needed."""
    convo = [{"role": "system", "content": SYSTEM_INSTRUCTIONS}]
    for m in messages:
        if m.get("role") in ("user", "assistant"):
            convo.append({"role": m["role"], "content": m.get("content", "")})
    return convo

def build_augmented_user(user_msg: str, refs: List[str]) -> str:
    context = "\n".join(refs) if refs else "(no relevant reference snippets found)"
    return (
        "Answer strictly based on the following reference snippets. "
        "If information is missing or insufficient, say you cannot determine and do not invent details.\n\n"
        f"[Reference]\n{context}\n\n"
        f"[Question] {user_msg}\n"
        "Respond clearly (steps/bullets when appropriate) and finish with a brief safety reminder."
    )

# -------------------- Chat callback (robust) -----------------------
def generate(*args, **kwargs):
    """
    Works with BOTH Gradio styles:
      1) text-mode:    generate(message:str, history:list[list[str]])
      2) messages-mode:generate(messages:list[{'role','content'}, ...])
    """
    # Detect calling style
    messages_mode = False
    if args and isinstance(args[0], list) and (len(args[0]) == 0 or isinstance(args[0][0], dict)):
        # messages-mode
        messages_mode = True
        messages = args[0]
    elif "messages" in kwargs:
        messages_mode = True
        messages = kwargs["messages"]

    if messages_mode:
        # ----- messages-mode -----
        if not messages:
            return (
                "Hi! Ask about device **usage, maintenance, specs, cleaning, contraindications, or safety**.\n\n"
                + DISCLAIMER
            )
        user_msg = (messages[-1].get("content") or "").strip()
        if is_medical_query(user_msg):
            return refuse_medical()

        refs = retrieve(VS, user_msg, k=TOP_K)
        augmented = build_augmented_user(user_msg, refs)

        convo = to_ollama_messages_from_messages_mode(messages[:-1])
        convo.append({"role": "user", "content": augmented})

    else:
        # ----- text-mode (message, history) -----
        message = (args[0] if args else kwargs.get("message", "")) or ""
        history = (args[1] if len(args) > 1 else kwargs.get("history", [])) or []
        user_msg = message.strip()

        if not user_msg:
            return (
                "Hi! Ask about device **usage, maintenance, specs, cleaning, contraindications, or safety**.\n\n"
                + DISCLAIMER
            )
        if is_medical_query(user_msg):
            return refuse_medical()

        refs = retrieve(VS, user_msg, k=TOP_K)
        augmented = build_augmented_user(user_msg, refs)

        convo = to_ollama_messages_from_text_mode(augmented, history)

    # Call Ollama
    try:
        answer = call_ollama(convo)
    except Exception as e:
        return (
            f"Backend error: {e}\n\n"
            "Ensure **Ollama** is running and the model name matches `OLLAMA_MODEL` in config."
        )

    # Traceability + disclaimer
    if refs:
        preview = " | ".join([r[:80] + "..." for r in refs])
        answer += f"\n\n— **Source snippets** —\n{preview}"
    answer += f"\n\n{DISCLAIMER}"
    return answer

# -------------------- Gradio UI builder ----------------------------
# -------------------- Gradio UI builder ----------------------------
def build_app():
    with gr.Blocks(css=".big-chatbox {height: 55vh !important;}") as demo:

        gr.Markdown(
            "## 💊 Medical Device Chatbot (Local • RAG • Ollama)\n"
            f"> **Backend:** Ollama / `{OLLAMA_MODEL}`  \n"
            "> Answers are grounded in device IFU references. **No diagnosis/treatment/medication advice.**"
        )

        # Custom Chatbot with larger height
        chatbot = gr.Chatbot(
            elem_classes="big-chatbox",
            height="75vh",
            show_label=False,
        )

        gr.ChatInterface(
            fn=generate,
            chatbot=chatbot,
            title="🩺 Medical Device Assistant",
            description="Ask about usage, cleaning, maintenance, storage, or safety."
        )

    return demo

