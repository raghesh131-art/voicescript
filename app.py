import streamlit as st
from translator import text_to_code
from executor import run_code

st.title("🎤 VoiceScript - English to Python Code")

# Input option
mode = st.radio("Choose Input Mode:", ["Text", "Voice"])

command = ""

# TEXT INPUT
if mode == "Text":
    command = st.text_input("Enter your command:")

# VOICE INPUT
if mode == "Voice":
    if st.button("🎤 Speak"):
        from speech import get_voice_input
        command = get_voice_input()
        st.write("You said:", command)

# PROCESS
if command:
    code = text_to_code(command)

    st.subheader("🧾 Generated Code")
    st.code(code, language='python')

    if st.button("▶️ Run Code"):
        st.subheader("Output")
        try:
            exec(code)
        except Exception as e:
            st.error(e)