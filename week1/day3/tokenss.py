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
prompt1 = "Hi !"
prompt2 = "Explain time travel in Detail"
prompt3 = "1000 words essays on Machine Learning !"

prompts = [prompt1, prompt2, prompt3]

for prompt in prompts: 
    message = {
    "role":  role,
    "content": prompt
    }
    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages, max_tokens=5000)
    usage = response.usage 
    print(f"prompt: {prompt} --> your tokens: {usage.prompt_tokens} Completion Tokens: {usage.completion_tokens} Total tokens: {usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")
    