import streamlit as st

st.set_page_config(page_title="University Regulation RAG Assistant")

st.title("🎓 University Regulation Assistant")
st.write("Ask questions about university regulations.")

# Question-Answer knowledge base
qa_pairs = {
    "What is the minimum GPA required for graduation?": "The minimum GPA required for graduation is 2.5.",
    "How many credits are required to graduate?": "Students must complete 130 credits to graduate.",
    "How many times can a student retake a failed course?": "A student can retake a failed course two times.",
    "What happens if a student's GPA falls below the minimum threshold?": "The student receives an academic warning.",
    "What is the minimum attendance percentage required to sit for an exam?": "Students must have at least 75% attendance to sit for an exam."
}

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Ask a question about university regulations...")

if user_input:

    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate answer
    answer = qa_pairs.get(user_input, "Sorry, I don't have an answer for that question.")

    # Show assistant response
    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})