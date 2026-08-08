"""
Streamlit frontend for Codebase RAG Agent.
"""

import sys
from pathlib import Path

import streamlit as st


# ------------------------------------------------------------
# Add project root to Python path
# ------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(
        0,
        str(PROJECT_ROOT),
    )


# ------------------------------------------------------------
# Backend imports
# ------------------------------------------------------------

from backend.loader import (
    clone_repository,
    load_repository,
    split_code_documents,
)

from backend.vectorstore import (
    create_vectorstore,
    save_vectorstore,
)

from backend.retriever import (
    create_retriever,
)

from backend.agent import (
    create_codebase_agent,
)


# ------------------------------------------------------------
# Page configuration
# ------------------------------------------------------------

st.set_page_config(
    page_title="Codebase RAG Agent",
    page_icon="🤖",
    layout="wide",
)


# ------------------------------------------------------------
# Title
# ------------------------------------------------------------

st.title(
    "🤖 Codebase RAG Agent"
)

st.caption(
    "LangChain + LangGraph + RAG + Groq + FAISS"
)


# ------------------------------------------------------------
# Session state
# ------------------------------------------------------------

if "repository_path" not in st.session_state:
    st.session_state.repository_path = None

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

if "retriever" not in st.session_state:
    st.session_state.retriever = None

if "agent" not in st.session_state:
    st.session_state.agent = None

if "repository_name" not in st.session_state:
    st.session_state.repository_name = None


# ------------------------------------------------------------
# Sidebar
# ------------------------------------------------------------

with st.sidebar:

    st.header("⚙️ Repository")

    repo_url = st.text_input(
        "GitHub Repository URL",
        placeholder=(
            "https://github.com/user/project"
        ),
    )

    analyze_button = st.button(
        "🔍 Analyze Repository",
        type="primary",
        use_container_width=True,
    )

    st.divider()

    st.markdown(
        """
### Supported files

- Python
- JavaScript
- TypeScript
- Java
- C/C++
- Go
- Rust
- PHP
- Ruby
- SQL
- HTML/CSS
- Markdown
- JSON/YAML

### Agent tools

- 🔎 Code Search
- 📄 File Search
- 🌳 Repository Structure
- 📖 File Section Reader
"""
    )


# ------------------------------------------------------------
# Analyze repository
# ------------------------------------------------------------

if analyze_button:

    if not repo_url.strip():
        st.error(
            "Please enter a GitHub repository URL."
        )

    else:

        try:

            with st.status(
                "Analyzing repository...",
                expanded=True,
            ) as status:

                st.write(
                    "📥 Cloning repository..."
                )

                repository_path = (
                    clone_repository(
                        repo_url
                    )
                )

                st.write(
                    "📂 Finding source files..."
                )

                documents = load_repository(
                    repository_path
                )

                if not documents:
                    raise ValueError(
                        "No supported source files "
                        "were found."
                    )

                st.write(
                    f"📄 Found {len(documents)} "
                    "source files."
                )

                st.write(
                    "✂️ Splitting source code..."
                )

                chunks = split_code_documents(
                    documents
                )

                st.write(
                    f"🧩 Created {len(chunks)} "
                    "code chunks."
                )

                st.write(
                    "🧠 Creating embeddings..."
                )

                vectorstore = (
                    create_vectorstore(
                        chunks
                    )
                )

                st.write(
                    "🔎 Creating retriever..."
                )

                retriever = (
                    create_retriever(
                        vectorstore,
                        k=8,
                    )
                )

                st.write(
                    "🤖 Creating Codebase Agent..."
                )

                agent = (
                    create_codebase_agent(
                        retriever,
                        repository_path,
                    )
                )

                # Save locally
                vectorstore_path = (
                    PROJECT_ROOT
                    / "data"
                    / "vectorstore"
                    / repository_path.name
                )

                save_vectorstore(
                    vectorstore,
                    str(vectorstore_path),
                )

                # Store everything
                st.session_state.repository_path = (
                    repository_path
                )

                st.session_state.vectorstore = (
                    vectorstore
                )

                st.session_state.retriever = (
                    retriever
                )

                st.session_state.agent = (
                    agent
                )

                st.session_state.repository_name = (
                    repository_path.name
                )

                status.update(
                    label="Repository analyzed successfully!",
                    state="complete",
                )

            st.success(
                f"Successfully indexed "
                f"{len(documents)} files and "
                f"{len(chunks)} code chunks."
            )

        except Exception as exc:

            st.error(
                f"Error while analyzing repository:\n\n"
                f"{exc}"
            )


# ------------------------------------------------------------
# Repository status
# ------------------------------------------------------------

if st.session_state.agent:

    st.success(
        f"Repository ready: "
        f"{st.session_state.repository_name}"
    )


# ------------------------------------------------------------
# Question interface
# ------------------------------------------------------------

st.subheader(
    "💬 Ask about your codebase"
)

question = st.text_area(
    "Your question",
    placeholder=(
        "Example: How does authentication "
        "work in this project?"
    ),
    height=120,
)


ask_button = st.button(
    "🤖 Ask Codebase Agent",
    type="primary",
)


# ------------------------------------------------------------
# Ask agent
# ------------------------------------------------------------

if ask_button:

    if not st.session_state.agent:

        st.warning(
            "Please analyze a GitHub repository first."
        )

    elif not question.strip():

        st.warning(
            "Please enter a question."
        )

    else:

        try:

            with st.spinner(
                "Agent is analyzing the repository..."
            ):

                result = (
                    st.session_state.agent.invoke(
                        {
                            "messages": [
                                {
                                    "role": "user",
                                    "content": question,
                                }
                            ]
                        }
                    )
                )

            messages = result.get(
                "messages",
                [],
            )

            if messages:

                final_message = messages[-1]

                answer = getattr(
                    final_message,
                    "content",
                    str(final_message),
                )

                st.subheader(
                    "🤖 Answer"
                )

                st.markdown(
                    answer
                )

            else:

                st.warning(
                    "The agent returned no answer."
                )

        except Exception as exc:

            st.error(
                f"Agent error:\n\n{exc}"
            )


# ------------------------------------------------------------
# Footer
# ------------------------------------------------------------

st.divider()

st.caption(
    "Codebase RAG Agent • "
    "LangChain • LangGraph • FAISS • Groq"
)