import streamlit as st

from services.assistant import KnowledgeAssistant
from graph.workflow import Workflow


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Production AI Knowledge Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 2.4rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }

    .subtitle {
        color: #888888;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }

    .capability {
        padding: 0.75rem;
        border-radius: 10px;
        background-color: rgba(128,128,128,0.08);
        margin-bottom: 0.5rem;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# INITIALIZE ASSISTANT
# ============================================================

@st.cache_resource
def initialize_assistant():

    assistant = KnowledgeAssistant()

    workflow = Workflow(
        assistant
    )

    return assistant, workflow


# ============================================================
# SESSION STATE
# ============================================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ============================================================
# LOAD APPLICATION
# ============================================================

try:

    assistant, workflow = initialize_assistant()

except Exception as e:

    st.error(
        "Failed to initialize the assistant."
    )

    st.exception(e)

    st.stop()


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header("⚙️ Assistant")

    st.markdown(
        """
        Ask questions about company knowledge,
        perform calculations, check weather,
        or query employee data.
        """
    )

    st.divider()

    st.subheader("🚀 Capabilities")

    st.markdown(
        """
        <div class="capability">
        📚 <b>RAG</b><br>
        <small>Search company knowledge</small>
        </div>

        <div class="capability">
        🧮 <b>Calculator</b><br>
        <small>Perform mathematical operations</small>
        </div>

        <div class="capability">
        🌤️ <b>Weather</b><br>
        <small>Get current weather information</small>
        </div>

        <div class="capability">
        🗄️ <b>SQL</b><br>
        <small>Query employee database</small>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("🧠 Architecture")

    st.caption(
        "LangGraph → Routing & orchestration"
    )

    st.caption(
        "LangChain → RAG & LLM interaction"
    )

    st.caption(
        "MCP → External tools"
    )

    st.caption(
        "FAISS → Vector database"
    )

    st.caption(
        "Streamlit → User interface"
    )

    st.divider()

    if st.button(
        "🧹 Clear Conversation",
        use_container_width=True
    ):

        st.session_state.messages = []

        # Reset assistant memory
        assistant.memory = type(
            assistant.memory
        )()

        st.rerun()


# ============================================================
# HEADER
# ============================================================

st.markdown(
    """
    <div class="main-title">
        🤖 Production AI Knowledge Assistant
    </div>

    <div class="subtitle">
        Enterprise AI assistant powered by
        <b>RAG</b> + <b>LangGraph</b> + <b>MCP</b>
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# CHAT HISTORY
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )

        # --------------------------------------------
        # Assistant metadata
        # --------------------------------------------

        if message["role"] == "assistant":

            route = message.get("route")

            if route:

                st.caption(
                    f"🔀 Route: {route.upper()}"
                )

            citations = message.get(
                "citations",
                []
            )

            if citations:

                with st.expander(
                    "📚 Sources"
                ):

                    for citation in citations:

                        st.write(
                            citation
                        )

            confidence = message.get(
                "confidence"
            )

            if confidence is not None:

                st.caption(
                    f"🎯 Confidence: {confidence:.2f}"
                )


# ============================================================
# WELCOME SCREEN
# ============================================================

# IMPORTANT:
# This is the ONLY welcome section.
# Do not add another "if not st.session_state.messages"
# elsewhere in this file.

if not st.session_state.messages:

    st.info(
        "👋 Welcome! Ask me a question about the company "
        "knowledge base, mathematics, weather, or employees."
    )

    st.markdown("### 💡 Try asking")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            """
            **📚 Knowledge**

            • What technologies are used in the assistant?

            **🧮 Calculator**

            • Calculate 125 divided by 5

            **🌤️ Weather**

            • What is the weather in Pune today?
            """
        )

    with col2:

        st.markdown(
            """
            **🗄️ SQL**

            • Show all employees

            • Show employees in Sales

            • What is the average salary?

            • How many employees are there?
            """
        )


# ============================================================
# USER INPUT
# ============================================================

question = st.chat_input(
    "Ask something..."
)


# ============================================================
# PROCESS QUESTION
# ============================================================

if question:

    # --------------------------------------------------------
    # Save user message
    # --------------------------------------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.markdown(
            question
        )


    # --------------------------------------------------------
    # Generate assistant response
    # --------------------------------------------------------

    with st.chat_message("assistant"):

        with st.spinner(
            "🤔 Thinking..."
        ):

            try:

                result = workflow.invoke(
                    question
                )

                answer = result.get(
                    "answer",
                    "I could not generate an answer."
                )

                route = result.get(
                    "route"
                )

                citations = result.get(
                    "citations",
                    []
                )

                confidence = result.get(
                    "confidence"
                )


                # ------------------------------------------------
                # Answer
                # ------------------------------------------------

                st.markdown(
                    answer
                )


                # ------------------------------------------------
                # Route
                # ------------------------------------------------

                if route:

                    st.caption(
                        f"🔀 Route: {route.upper()}"
                    )


                # ------------------------------------------------
                # Citations
                # ------------------------------------------------

                if citations:

                    with st.expander(
                        "📚 Sources"
                    ):

                        for citation in citations:

                            st.write(
                                citation
                            )


                # ------------------------------------------------
                # Confidence
                # ------------------------------------------------

                if confidence is not None:

                    st.caption(
                        f"🎯 Confidence: {confidence:.2f}"
                    )


                # ------------------------------------------------
                # Save assistant message
                # ------------------------------------------------

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "route": route,
                        "citations": citations,
                        "confidence": confidence
                    }
                )


            except Exception as e:

                error_message = (
                    "Sorry, I encountered an error "
                    "while processing your request."
                )

                st.error(
                    error_message
                )

                st.caption(
                    f"Error: {e}"
                )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_message,
                        "route": "error",
                        "citations": [],
                        "confidence": 0.0
                    }
                )