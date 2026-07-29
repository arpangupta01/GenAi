from langchain_core.tools import BaseTool
from typing import Type
from pydantic  import BaseModel,Field
class Input(BaseModel):
    a:int=Field(required=True)
    b:int=Field(required=True)
class Multiply(BaseTool):
    name:str="Multiply"
    description:str="Multiply two numbers"
    args_schema:Type[BaseModel]=Input
    def _run(self, a:int,b:int):
        return a*b

Multiply_tool=Multiply()
print(Multiply_tool.invoke({"a":3,"b":5}))
    
    