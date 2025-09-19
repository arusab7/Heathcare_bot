import streamlit as st
import random

# ---------------------
# Page configuration
# ---------------------
st.set_page_config(
    page_title="Healthcare Assistant (Offline)",
    page_icon="🩺",
    layout="wide"
)

# ---------------------
# Predefined responses (rule-based)
# ---------------------
RESPONSES = {
    "fever": [
        "It sounds like you have a fever. Stay hydrated, rest well, and monitor your temperature.",
        "For a fever, drink fluids, get plenty of rest, and use paracetamol if needed. If it persists, see a doctor."
    ],
    "cough": [
        "A cough can have many causes. Drink warm fluids and avoid irritants like smoke.",
        "If your cough lasts more than 2 weeks, or you cough blood, consult a healthcare provider."
    ],
    "headache": [
        "Headaches are common. Rest, hydrate, and take a mild pain reliever if needed.",
        "If your headache is sudden, very severe, or with vision/speech problems — seek emergency care."
    ],
    "emergency": [
        "⚠️ This sounds serious. Please call your local emergency number immediately.",
        "For chest pain, severe bleeding, difficulty breathing, or loss of consciousness — seek emergency help now."
    ],
    "default": [
        "I'm here to provide general health tips. Please describe your symptoms in more detail.",
        "I can share safe advice, but I cannot diagnose conditions. For serious issues, see a licensed doctor."
    ]
}

def get_response(user_input: str) -> str:
    """Return a rule-based response without external APIs"""
    text = user_input.lower()

    if "fever" in text:
        return random.choice(RESPONSES["fever"])
    elif "cough" in text:
        return random.choice(RESPONSES["cough"])
    elif "headache" in text or "migraine" in text:
        return random.choice(RESPONSES["headache"])
    elif "chest pain" in text or "bleeding" in text or "can't breathe" in text:
        return random.choice(RESPONSES["emergency"])
    else:
        return random.choice(RESPONSES["default"])

# ---------------------
# Session state init
# ---------------------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------------
# UI
# ---------------------
st.title("🩺 Healthcare Assistant Bot ")
st.markdown(
    """
    This assistant provides **basic, offline health guidance**.  
    ⚠️ It does **not diagnose medical conditions**.  
    For urgent symptoms, always seek professional medical help or call emergency services.  
    """
)

# Display conversation
for msg in st.session_state.history:
    if msg["role"] == "user":
        st.markdown(f"👤 **You:** {msg['content']}")
    elif msg["role"] == "assistant":
        st.markdown(f"🤖 **Assistant:** {msg['content']}")

# Input area
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Describe your symptom or ask a health question:")
    submitted = st.form_submit_button("Send")

    if submitted and user_input:
        # Save user message
        st.session_state.history.append({"role": "user", "content": user_input})

        # Get assistant reply
        reply = get_response(user_input)

        # Save assistant reply
        st.session_state.history.append({"role": "assistant", "content": reply})

        # Refresh UI
        st.rerun()

# Clear conversation
if st.button("🗑️ Clear Conversation"):
    st.session_state.history = []
    st.rerun()
