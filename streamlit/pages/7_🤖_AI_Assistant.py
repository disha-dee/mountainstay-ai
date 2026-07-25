import streamlit as st
from ai.assistant import Assistant
from components.charts import create_chart

st.set_page_config(
    page_title="MountainStay AI Copilot",
    page_icon="🤖",
    layout="wide"
)

assistant = Assistant()

st.title("🤖 MountainStay AI Copilot")
st.caption("Ask questions about your homestay business.")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

question = st.text_input(
    "Ask your question",
    placeholder="Example: Which booking source generates the highest revenue?"
)

if st.button("🚀 Ask AI", width="stretch"):

    if question.strip():

        with st.spinner("Thinking..."):
            result = assistant.ask(question)

        st.session_state.chat_history.append(
            {
                "question": question,
                "result": result
            }
        )

for item in reversed(st.session_state.chat_history):

    st.markdown("---")

    st.markdown(f"### 👤 {item['question']}")

    st.success(item["result"]["insight"])

    create_chart(item["result"]["data"])

    st.dataframe(
        item["result"]["data"],
        width="stretch",
        hide_index=True
    )

    with st.expander("Generated SQL"):
        st.code(item["result"]["sql"], language="sql")