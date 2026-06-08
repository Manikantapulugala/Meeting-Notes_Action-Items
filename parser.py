from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser


class ActionItem(BaseModel):

    task: str = Field(
        description="The actionable task extracted from meeting notes"
    )

    owner: str = Field(
        description="The person responsible for the task. Return 'not_available' if missing"
    )

    deadline: str = Field(
        description="Deadline mentioned for task. Return 'not_available' if missing"
    )

    priority: str = Field(
        description="Priority of task: High if deadline exists, Medium if owner exists but no deadline, Low otherwise"
    )


parser = PydanticOutputParser(
    pydantic_object=ActionItem
)

format_instructions = parser.get_format_instructions()
