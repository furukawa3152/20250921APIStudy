from openai import OpenAI
from config import API_KEY, MODEL

client = OpenAI(api_key=API_KEY)

response = client.responses.create(
    model=MODEL,
    input="こんばんは！"
)

print(response.output_text)