from google import genai
from dotenv import load_dotenv
from google.genai import types
import json
from pydantic import BaseModel

load_dotenv()

class RequestModel(BaseModel):
    sql : str
    question : str

client = genai.Client()

prompt = input("ask your question: ")

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents = prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema = RequestModel

    )
)

result = json.loads(response.text)
# print(result.get('message'))
print(result)

# print(type(response.text))