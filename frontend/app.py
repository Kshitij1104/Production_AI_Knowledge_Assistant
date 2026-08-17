import requests
import streamlit as st


# ============================================================
# CONFIGURATION
# ============================================================

API_URL = "http://127.0.0.1:8000/api/ask"
HEALTH_URL = "http://127.0.0.1:8000/health"


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Production AI Knowledge Assistant",
    page_icon="🤖",
    layout="wide"
)


# ============================================================
# HEADER
# ============================================================

st.title("🤖 Production AI Knowledge Assistant")

st.caption(
    "Enterprise AI Assistant powered by RAG, LangGraph and MCP"
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header("⚙️ Assistant")

    # --------------------------------------------------------
    # Backend status
    # --------------------------------------------------------

    st.subheader("Backend Status")

    try:

        health_response = requests.get(
            HEALTH_URL,
            timeout=5
        )

        if health_response.status_code == 200:

            st.success("🟢 Backend Online")

        else:

            st.warning("🟡 Backend Unhealthy")

    except requests.exceptions.RequestException:

        st.error("🔴 Backend Offline")


    # --------------------------------------------------------
    # Clear conversation
    # --------------------------------------------------------

    st.divider()

    st.subheader("Conversation")

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()


    # --------------------------------------------------------
    # Project information
    # --------------------------------------------------------

    st.divider()

    st.subheader("System")

    st.write(
        "• RAG-based knowledge retrieval"
    )

    st.write(
        "• LangGraph orchestration"
    )

    st.write(
        "• MCP tool integration"
    )

    st.write(
        "• FastAPI backend"
    )


# ============================================================
# SESSION STATE
# ============================================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ============================================================
# DISPLAY CONVERSATION
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )

        # ----------------------------------------------------
        # Display citations stored with assistant message
        # ----------------------------------------------------

        if (
            message["role"] == "assistant"
            and message.get("citations")
        ):

            with st.expander(
                "📚 Sources"
            ):

                for citation in message["citations"]:

                    st.write(
                        f"• {citation}"
                    )

        # ----------------------------------------------------
        # Display confidence
        # ----------------------------------------------------

        if (
            message["role"] == "assistant"
            and message.get("confidence") is not None
        ):

            st.caption(
                f"Confidence: "
                f"{message['confidence']:.2f}"
            )


# ============================================================
# USER INPUT
# ============================================================

question = st.chat_input(
    "Ask a question..."
)


# ============================================================
# PROCESS QUESTION
# ============================================================

if question:

    # --------------------------------------------------------
    # Store user message
    # --------------------------------------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # --------------------------------------------------------
    # Display user message
    # --------------------------------------------------------

    with st.chat_message("user"):

        st.markdown(question)


    # --------------------------------------------------------
    # Call backend
    # --------------------------------------------------------

    with st.chat_message("assistant"):

        with st.spinner(
            "Thinking..."
        ):

            try:

                response = requests.post(
                    API_URL,
                    json={
                        "question": question
                    },
                    timeout=120
                )

                response.raise_for_status()

                data = response.json()


                # ------------------------------------------------
                # Extract response
                # ------------------------------------------------

                answer = data.get(
                    "answer",
                    "No answer returned."
                )

                citations = data.get(
                    "citations",
                    []
                )

                confidence = data.get(
                    "confidence"
                )


                # ------------------------------------------------
                # Display answer
                # ------------------------------------------------

                st.markdown(answer)


                # ------------------------------------------------
                # Display citations
                # ------------------------------------------------

                if citations:

                    with st.expander(
                        "📚 Sources"
                    ):

                        for citation in citations:

                            st.write(
                                f"• {citation}"
                            )


                # ------------------------------------------------
                # Display confidence
                # ------------------------------------------------

                if confidence is not None:

                    st.caption(
                        f"Confidence: "
                        f"{confidence:.2f}"
                    )


                # ------------------------------------------------
                # Save complete assistant message
                # ------------------------------------------------

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "citations": citations,
                        "confidence": confidence
                    }
                )


            # ----------------------------------------------------
            # Backend connection error
            # ----------------------------------------------------

            except requests.exceptions.ConnectionError:

                st.error(
                    "🔴 Unable to connect to the AI backend. "
                    "Make sure FastAPI is running on "
                    "http://127.0.0.1:8000."
                )


            # ----------------------------------------------------
            # Timeout
            # ----------------------------------------------------

            except requests.exceptions.Timeout:

                st.error(
                    "⏱️ The AI backend took too long to respond."
                )


            # ----------------------------------------------------
            # HTTP error
            # ----------------------------------------------------

            except requests.exceptions.HTTPError as error:

                st.error(
                    f"❌ Backend returned an error: {error}"
                )


            # ----------------------------------------------------
            # Other errors
            # ----------------------------------------------------

            except Exception as error:

                st.error(
                    f"❌ Unexpected error: {error}"
                )