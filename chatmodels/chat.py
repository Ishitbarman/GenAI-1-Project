from dotenv import load_dotenv

load_dotenv()

from langchain_mistralai import ChatMistralAI

model = ChatMistralAI(model = "ministral-8b-latest",temperature=0.9)

response = model.invoke("write a poem on AI")

print(response.content)