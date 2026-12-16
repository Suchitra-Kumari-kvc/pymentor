import streamlit as st
from bot import DoubtBot, WARN_BELOW

st.set_page_config(page_title="PyMentor", page_icon="🎓")
st.title("🎓 PyMentor")
st.markdown("**PyMentor is my mentor.**")
st.caption("A doubt solver for Class 12 Informatics Practices: Python, pandas, matplotlib and SQL.")

@st.cache_resource
def load_bot():
    return DoubtBot("questions.csv")

bot = load_bot()

if "history" not in st.session_state:
    st.session_state.history = []

for role, text in st.session_state.history:
    with st.chat_message(role):
        st.markdown(text)

query = st.chat_input("Type your Python doubt here...")
if query:
    st.session_state.history.append(("user", query))
    answer, topic, score = bot.ask(query)
    if answer is None:
        reply = ("I'm not sure about that one. Please rephrase your question "
                 "or ask your teacher.")
    else:
        reply = f"**Topic:** {topic}\n\n{answer}\n\n*(match confidence: {score:.0%})*"
        if score < WARN_BELOW:
            reply = ("⚠️ *I'm not very sure this is what you asked. "
                     "If it looks wrong, rephrase your question or ask your teacher.*\n\n") + reply
    st.session_state.history.append(("assistant", reply))
    st.rerun()
