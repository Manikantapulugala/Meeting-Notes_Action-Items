import os
import streamlit as st
from dotenv import load_dotenv

from prompt import get_prompt
from model import get_llm
from parser import parser, format_instructions
#from langfuse.callback import CallbackHandler
from langfuse.langchain import CallbackHandler


load_dotenv()

langfuse_handler = CallbackHandler()

llm = get_llm()
prompt = get_prompt()


chain = prompt | llm | parser


st.set_page_config(
    page_title="Meeting Notes → Action Items",
    page_icon="📝"
)

st.title("📝 Meeting Notes → Action Items")

st.write(
    "Convert unstructured meeting notes into structured action items."
)

meeting_notes = st.text_area(
    "Enter Meeting Notes",
    height=250,
    placeholder="Paste meeting notes here..."
)


if st.button("Extract Action Items"):

    if meeting_notes.strip():

        with st.spinner("Extracting action items..."):

            try:

                response = chain.invoke({
                    "meeting_notes": meeting_notes,
                    "format_instructions": format_instructions
                },
                config={"callbacks": [langfuse_handler]
                })

                st.success("Action Items Extracted Successfully")

                st.json(response.model_dump())

            except Exception as e:
                st.error(f"Error: {str(e)}")

    else:
        st.warning("Please enter meeting notes.")