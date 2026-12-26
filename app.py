
import streamlit as st

from agent import run_agent
from database import initialize_database, get_tasks


# ===================================
# 1. PAGE CONFIGURATION
# ===================================

st.set_page_config(
    page_title="Smart AI Assistant",
    page_icon="🤖",
    layout="wide"
)


# ===================================
# 2. INITIALIZE DATABASE
# ===================================

initialize_database()


# ===================================
# 3. SESSION STATE
# ===================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ===================================
# 4. APPLICATION HEADER
# ===================================

st.title("🤖 Smart AI Personal Assistant")

st.caption(
    "An AI Agent powered by Groq, Python tools and SQLite."
)


# ===================================
# 5. SIDEBAR
# ===================================

with st.sidebar:

    st.header("Agent Controls")

    if st.button("Clear Conversation", use_container_width=True):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.subheader("Available Tools")

    st.write("🧮 Calculator")
    st.write("🌤️ Weather API")
    st.write("📝 Create Task")
    st.write("📋 View Tasks")
    st.write("✅ Complete Task")

    st.divider()

    st.subheader("Saved Tasks")

    tasks = get_tasks()

    if tasks:

        for task in tasks:

            status_icon = (
                "✅"
                if task["status"] == "Completed"
                else "⏳"
            )

            st.write(
                f"{status_icon} #{task['id']} - {task['task']}"
            )

    else:

        st.info("No tasks saved yet.")


# ===================================
# 6. DISPLAY CHAT HISTORY
# ===================================

for message in st.session_state.messages:

    if message["role"] not in ["user", "assistant"]:
        continue

    with st.chat_message(message["role"]):

        st.markdown(message.get("content") or "")


# ===================================
# 7. USER INPUT
# ===================================

user_input = st.chat_input(
    "Ask your AI Agent anything..."
)


# ===================================
# 8. AGENT EXECUTION
# ===================================

if user_input:

    # Display user message

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):

        st.markdown(user_input)

    # Execute the AI Agent

    with st.chat_message("assistant"):

        with st.spinner("Agent is thinking and using tools..."):

            try:

                answer, updated_messages = run_agent(
                    st.session_state.messages
                )

                st.session_state.messages = updated_messages

                st.markdown(answer)

            except Exception as error:

                answer = (
                    "An error occurred while executing the agent: "
                    + str(error)
                )

                st.error(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

    # Refresh the interface

    st.rerun()
