from langchain_openai import OpenAI
from dotenv import load_dotenv
import os

# Load your .env file (must contain OPENAI_API_KEY=your_key_here)
load_dotenv()

# OR set it directly in code:
# os.environ["OPENAI_API_KEY"] = "sk-xxxxxxxxxxxxxxxxx"

llm = OpenAI(model="gpt-4o-mini")  # use a current model
result = llm.invoke("What is Trend")
print(result)