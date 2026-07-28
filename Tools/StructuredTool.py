from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field


class Input(BaseModel):
    a: int = Field(..., description="first number")
    b: int = Field(..., description="second number")


def multiply(a: int, b: int) -> int:
    return a * b


multiply_tool = StructuredTool.from_function(
    func=multiply,
    name="multiply",
    description="Multiply two numbers",
    args_schema=Input,
)

result = multiply_tool.invoke({"a": 3, "b": 4})
print(result)

        