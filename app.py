import streamlit as st

st.title("💬 Simple AI Chat Bot")
st.write("Hi! I'm Charu's Chatbot 😄")

# store messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# reply function
def get_reply(text):
    text = text.lower()
    if "hi" in text or "hello" in text:
        return "Hello! 😄"
    elif "how are you" in text:
        return "I'm fine! 😊"
    elif "who made you" in text:
        return "I was created by Charu 😎"
    elif "bye" in text:
        return "Bye! 💙"
    else:
        return "I don't understand 🤔"

# input (ENTER press panna work aagum)
user_input = st.text_input("Type your message:")

# process
if user_input:
    st.session_state.messages.append(("You", user_input))
    reply = get_reply(user_input)
    st.session_state.messages.append(("Bot", reply))

# display
for sender, msg in st.session_state.messages:
    st.write(f"{sender}: {msg}")
