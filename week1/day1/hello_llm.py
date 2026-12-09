import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq


load_dotenv ()
my_Api_Key=os.getenv("GROQ_API_KEY")
if not my_Api_Key:
    raise ValueError("api error")

client=Groq(api_key=my_Api_Key)

model = "openai/gpt-oss-120b"
role="user"
prompt="do you know virat kholi"

message={
    "role":role,
    "content":prompt
}

messages=[message]
response=client.chat.completions.create(model=model,messages=messages)
print(response)
answer=response.choices[0].message.content
print (answer)
