




import streamlit as st

# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Chatbot response function
def chatbot_response(user):
    user = user.lower().strip()

    if "hello" in user or "hi" in user or "hey" in user:
        return "Hello! 👋 Welcome! How can I help you?"

    elif "how are you" in user:
        return "I'm doing great! Thanks for asking. 😊"

    elif "your name" in user or "who are you" in user:
        return "I'm your AI Chatbot! 🤖"

    elif "what can you do" in user or "help" in user:
        return "I can chat with you, answer basic questions and make your day better!"

    elif "who created you" in user:
        return "I was created using Python and Streamlit!"

    elif "thank" in user:
        return "You're welcome! Happy to help. 💜"

    elif "good morning" in user:
        return "Good morning! Have a wonderful day! ☀️"

    elif "good night" in user:
        return "Good night! Sweet dreams! 🌙"

    elif "bye" in user:
        return "Goodbye! Have a great day! 👋"

    else:
        return "Sorry, I don't understand that yet. Try asking something else!"

# Custom CSS
st.markdown("""
<style>

.stApp {
    background-color: #0B0B12;
    color: #FFFFFF;
}

[data-testid="stSidebar"] {
    background-color: #191329;
}

h1 {
    color: #A78BFA !important;
    font-weight: 800;
}

h2, h3 {
    color: #C4B5FD !important;
}

p, label {
    color: #E9E3F5;
}

.stChatMessage {
    background-color: #211936;
    border: 1px solid #49356B;
    border-radius: 14px;
    padding: 12px;
}

[data-testid="stChatInput"] {
    background-color: #191329;
    border: 1px solid #6544C8;
    border-radius: 12px;
}

.stButton button {
    background-color: #6544C8;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 18px;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #8B5CF6;
    color: white;
    border: none;
}

hr {
    border-color: #49356B;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:
    st.title("🤖 AI Chatbot")

    st.markdown("---")

    st.subheader("About Project")
    st.write(
        "A simple Rule-Based Chatbot built using "
        "Python and Streamlit."
    )

    st.markdown("---")

    st.subheader("Features")
    st.write("💬 Interactive Chat")
    st.write("⚡ Instant Responses")
    st.write("🎨 Purple Dark Theme")
    st.write("🧠 Keyword-Based Matching")

    st.markdown("---")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.caption("Developed with Python 🐍")


# Main page
st.title("💜 AI Chatbot")
st.markdown("### Your friendly rule-based chatbot!")
st.write("Ask me anything. Let's have a conversation!")

st.markdown("---")


# Welcome message
if not st.session_state.messages:
    with st.chat_message("assistant"):
        st.markdown(
            "Hello! 👋 I'm your AI Chatbot. "
            "How can I help you today?"
        )


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User input
user_input = st.chat_input("Type your message here...")

if user_input:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Generate chatbot response
    response = chatbot_response(user_input)

    # Store chatbot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()
