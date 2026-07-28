from langchain_community.tools import ShellTool
shell_tool=ShellTool()
resule=shell_tool.invoke("python D:\GenAi\main.py")
print(resule)