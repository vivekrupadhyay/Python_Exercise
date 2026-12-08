
from langchain_anthropic import ChatAnthropic

Llm = ChatAnthropic(
    model="claude-opus-5-5",   # which Claude model to use
    max_tokens=1024,           # maximum length of the reply
)

response = Llm.invoke("Hello! LangChain is working.")

print(response.text)
