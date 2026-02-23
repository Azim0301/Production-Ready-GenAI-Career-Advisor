import streamlit as st
from backend.chat_service import ChatService

st.set_page_config(page_title="AI Career Advisor", page_icon="🎓", layout="wide")

st.title("🎓 AI Career Advisor Chatbot")

# ---------------------------
# Initialize session storage FIRST
# ---------------------------
if "conversations" not in st.session_state:
    st.session_state.conversations = {}

if "current_session" not in st.session_state:
    st.session_state.current_session = None

# ---------------------------
# Sidebar
# ---------------------------
with st.sidebar:
    st.header("💬 Chat Sessions")

    if st.button("➕ New Chat"):
        session_name = f"New Chat {len(st.session_state.conversations) + 1}"
        st.session_state.conversations[session_name] = []
        st.session_state.current_session = session_name

    for session_name in list(st.session_state.conversations.keys()):
        if st.button(session_name):
            st.session_state.current_session = session_name

# ---------------------------
# Stop if no session selected
# ---------------------------
if not st.session_state.current_session:
    default_session = "New Chat 1"
    st.session_state.conversations[default_session] = []
    st.session_state.current_session = default_session

# ---------------------------
# Load messages of current session
# ---------------------------
messages = st.session_state.conversations[st.session_state.current_session]

# Display chat history
for message in messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------------------
# Chat Input
# ---------------------------
user_input = st.chat_input(
    "Ask your career question...",
    key=f"chat_input_{st.session_state.current_session}"
)

if user_input:

    # Rename session if it's new BEFORE adding messages
    if st.session_state.current_session.startswith("New Chat"):
        new_title = user_input[:30]
        st.session_state.conversations[new_title] = st.session_state.conversations.pop(
            st.session_state.current_session
        )
        st.session_state.current_session = new_title

    # Reload correct messages list
    messages = st.session_state.conversations[st.session_state.current_session]

    # Add user message
    messages.append({"role": "user", "content": user_input})

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate response
    # Generate response
    chat_service = ChatService()

    with st.chat_message("assistant"):
        with st.spinner("Analyzing your career path..."):
            response = chat_service.generate_reply(messages)
            st.markdown(response)

    # Add assistant response
    messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        with st.spinner("Analyzing your career path..."):
            response = chat_service.generate_reply(messages)
            st.markdown(response)

    # Add assistant response
    messages.append({"role": "assistant", "content": response})

    # Save back to session
    st.session_state.conversations[st.session_state.current_session] = messages