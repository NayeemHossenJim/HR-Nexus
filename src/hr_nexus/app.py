import streamlit as st

from hr_nexus.rag import build_vectorstore
from hr_nexus.ui.landing import render_landing
from hr_nexus.ui.sidebar import render_sidebar
from hr_nexus.ui.tab_chat import render_chat_tab
from hr_nexus.ui.tab_docs import render_docs_tab


def main() -> None:
    st.set_page_config(page_title="HR-Nexus", layout="wide")
    groq_key, guard_model, chat_model = render_sidebar()

    st.title("HR-Nexus")
    chat_tab, policies_tab = st.tabs(["Chat", "Policies"])

    with chat_tab:
        render_landing()
        if groq_key:
            vectorstore = build_vectorstore()
            render_chat_tab(vectorstore, groq_key, guard_model, chat_model)

    with policies_tab:
        render_docs_tab()


main()
