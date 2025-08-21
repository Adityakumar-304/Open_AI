import streamlit as st
from chat import get_gemini_response

# Set up the page
st.set_page_config(page_title="Chat with Avo", page_icon="🤖")
st.title("Chat with Avo 🤖")

# Save chat history
if "history" not in st.session_state:
    st.session_state.history = []

# User input
user_input = st.chat_input("Ask me anything...")

if user_input and user_input.strip():
    # Add user's question
    st.session_state.history.append(("You", user_input.strip()))

    # Get answer from Gemini
    with st.spinner("Avo is thinking..."):
        response = get_gemini_response(user_input.strip())

    # Highlight response (very basic)
    # Make bullet points bold
    highlighted = ""
    for line in response.split("\n"):
        if line.strip().startswith(("-", "*", "•")):
            highlighted += f"- **{line.strip()[1:].strip()}**\n"
        else:
            highlighted += line + "\n"

    # Add bot response
    st.session_state.history.append(("Avo", highlighted))

# Show chat
for sender, message in st.session_state.history:
    if sender == "You":
        st.markdown(f"**You:** {message}")
    else:
        st.markdown(f"**Avo:**\n{message}")
