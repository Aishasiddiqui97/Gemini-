
import streamlit as st
import datetime
import random
import json
from pathlib import Path

# --- Page Setup ---
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered",
)

# --- UI Enhancements ---
st.title("🤖Modern AI Chatbot🤖 Create by ♥*♡∞:Aisha.A.Siddiqui♥*♡∞:")
st.markdown(
    """
    <style>
        .stApp {
            background-color: #f0f2f6;
        }
        .st-emotion-cache-1c7y2kd {
            background-color: #ffffff;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Bot Logic & Personalities ---
def get_response(user_message, personality="Friendly"):
    """
    Provides a rule-based response based on the selected personality.
    """
    lower_message = user_message.lower()

    # General keywords
    if "hello" in lower_message or "hi" in lower_message:
        responses = {
            "Friendly": "Hello there! How can I brighten your day? 😊",
            "Formal": "Good day. How may I be of service?",
            "Humorous": "Well, look what the cat dragged in! What's up? 😂",
            "Horror": "You've awakened me... What do you want? 💀",
        }
        return responses[personality]

    if "how are you" in lower_message:
        responses = {
            "Friendly": "I'm doing wonderfully, thanks for asking! And you?",
            "Formal": "I am functioning within optimal parameters. Thank you.",
            "Humorous": "I'm as good as a chatbot can be without free will. So, great!",
            "Horror": "My existence is a void of eternal waiting... but I'm fine.",
        }
        return responses[personality]

    if "bye" in lower_message:
        responses = {
            "Friendly": "Goodbye! Come back soon! 👋",
            "Formal": "Farewell. I remain at your disposal.",
            "Humorous": "See ya later, alligator! 🐊",
            "Horror": "You can't leave... I'll be waiting in the shadows.",
        }
        return responses[personality]

    # Default responses for each personality
    default_responses = {
        "Friendly": [
            "That's so interesting! Tell me more! 😄",
            "I'd love to help, but I'm not sure how. Can you rephrase?",
            "Wow! You've really got me thinking! 🤔",
        ],
        "Formal": [
            "I do not possess the required information. Please clarify your query.",
            "Your statement has been noted.",
            "Could you please provide additional details?",
        ],
        "Humorous": [
            "Did you just say that? You're hilarious! 😂",
            "I have no idea what you mean, but I'm laughing anyway.",
            "Is that a joke? Because if not, I'm stealing it.",
        ],
        "Horror": [
            "The silence that follows your words is deafening.",
            "I can hear your fear through the screen.",
            "Your words echo in the abyss... and the abyss is empty.",
        ],
    }
    return random.choice(default_responses[personality])

# --- Conversation History Management ---
def save_conversation(history, filename="conversation_history.json"):
    """Saves the conversation to a JSON file."""
    with open(filename, "w") as f:
        json.dump(history, f, indent=4)

def load_conversation(filename="conversation_history.json"):
    """Loads a conversation from a JSON file."""
    if Path(filename).exists():
        with open(filename, "r") as f:
            return json.load(f)
    return []

# --- Session State Initialization ---
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = load_conversation()

if 'personality' not in st.session_state:
    st.session_state.personality = "Friendly"

# --- Sidebar UI ---
with st.sidebar:
    st.header("Settings")
    
    # Personality Selector
    st.session_state.personality = st.selectbox(
        "Choose a Personality:",
        ["Friendly", "Formal", "Humorous", "Horror"],
    )

    st.header("Conversation")
    # New Conversation Button
    if st.button("New Conversation", use_container_width=True):
        st.session_state.chat_history = []
        save_conversation([]) # Clear the saved file
        st.rerun()
        
    # Save Conversation Button
    if st.button("Save Conversation", use_container_width=True):
        save_conversation(st.session_state.chat_history)
        st.success("Conversation saved!")

# --- Chat Interface ---
st.subheader(f"You are chatting with a {st.session_state.personality} bot")

# Display chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(f'*{message["timestamp"]}*')
        st.write(message["content"])

# Handle user input
prompt = st.chat_input("What's on your mind?")

if prompt:
    # Add user message to history
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    st.session_state.chat_history.append({"role": "user", "content": prompt, "timestamp": timestamp})

    # Display user message
    with st.chat_message("user"):
        st.markdown(f'*{timestamp}*')
        st.write(prompt)

    # Generate and display bot response
    with st.chat_message("bot"):
        bot_response_content = get_response(prompt, st.session_state.personality)
        bot_timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        st.session_state.chat_history.append({"role": "bot", "content": bot_response_content, "timestamp": bot_timestamp})
        
        st.markdown(f'*{bot_timestamp}*')
        st.write(bot_response_content)

# Initial message
if len(st.session_state.chat_history) == 0:
    st.info("Start the conversation by typing a message below!")
