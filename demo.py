from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

prompt = input("ask your question: ")

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents = prompt
)

print(response.text)