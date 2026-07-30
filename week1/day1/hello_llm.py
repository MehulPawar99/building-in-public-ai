import os 
from pathlib import Path
from dotenv  import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROG_API_KEY")

if not my_api_key: 
    raise ValueError("API key not found!")

client = Groq(api_key = my_api_key)
model = "llama-3.3-70b-versatile"
role = "user"
content = "Do you know krishna?"
message = {
    "role":  role,
    "content": content
}
messages = [message]

response = client.chat.completions.create(model=model, messages=messages)
print(response)

print("#############################")
answer = response.choices[0].message.content
print(answer)