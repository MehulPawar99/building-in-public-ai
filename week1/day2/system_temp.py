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
content = "Suggest a name for my newly opened theatre"
message_system = {
     "role" : "system",
     "content" : "You are my brand manager who suggests name for my cinema theatre, suggest only one name "
}
message = {
    "role":  role,
    "content": content
}
messages = [message_system, message]

response = client.chat.completions.create(model=model, messages=messages, temperature = 2)
# print(response)

print("#############################")
answer = response.choices[0].message.content
print(answer)