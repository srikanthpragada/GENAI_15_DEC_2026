# Set environment variable GROQ_API_KEY

from langchain_groq import ChatGroq

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b"
)

response = llm.invoke("Which is the capital of India")
print(response.content)