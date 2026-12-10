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
prompt="suggest me an food brand name i want to open the company "


message_system={
    "role":"system",
    "content":"You are a brand manager who suggests name for my food company.name should be in one word. suggest only one name not multiple"
}
message={
    "role":role,
    "content":prompt
}

messages=[message_system,message]
response=client.chat.completions.create(model=model,messages=messages,temperature=2)
# print(response)
answer=response.choices[0].message.content
print (answer)
