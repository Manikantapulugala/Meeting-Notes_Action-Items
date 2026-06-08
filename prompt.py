from langchain_core.prompts import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate
)


def get_prompt():

    prompt = ChatPromptTemplate.from_messages([

        SystemMessagePromptTemplate.from_template(
            """
You are an AI assistant that extracts action items from meeting notes.

Rules:
1. Extract actionable tasks only.
2. Do NOT guess or hallucinate information.
3. If owner is missing, return "not_available".
4. If deadline is missing, return "not_available".
5. Priority Rules:
   - Deadline exists → High
   - Owner exists but no deadline → Medium
   - No owner and no deadline → Low
6. Return output only in valid JSON format.

{format_instructions}
"""
        ),

        HumanMessagePromptTemplate.from_template(
            """
Meeting Notes: {meeting_notes}
"""
        )
    ])

    return prompt
