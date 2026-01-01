import json
import requests
import os
import dotenv
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel,Field
from typing import Optional

load_dotenv()

api_key = os.getenv("GROQ_API_KEY") 
client=OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)
def run_command(cmd:str):
    result=os.system(cmd)
    return result;

def weather_condition(city:str):
    url=f"https://wttr.in/{city.lower()}?format=%c+%t"
    response=requests.get(url);
    
    if response.status_code==200:
        return f"the weather in {city} is {response.text}"
    
available_tools={
    "weather_condition":weather_condition,
    "run_command":run_command
}


system_prompt = """
    
    You are an helpfull AI Assistant who is specialized in resolving user query.
    You work on start, plan, action, observe,output mode.

    For the given user query and available tools, plan the step by step execution, based on the planning,
    select the relevant tool from the available tool. and based on the tool selection you perform an action to call the tool.

    Wait for the observation and based on the observation from the tool call resolve the user query.
    and when you are waiting for the observation dont print None , just show "extracting the weather data of __ ..... "

    Rules:
    - Follow the Output JSON Format.
    - Always perform one step at a time and wait for next input
    - Carefully analyse the user query

   

    {
    "step": "plan | action | observe | output",
    "content": "string",
    "function": "string | null",
    "input": "string | null"
    }

    Available Tools:
    - weather_condition(city:str): Takes a city name as an input and returns the current weather for the city
    - run_command(cmd:str):take the window command as string and execute that command on the user's system and returns the output from that command
    
    
    Example 1:
    user  Query: create a folder named as  todo_app 
    output: 
    mkdir todo_app
    Example 2:
    user  Query: create an index.html file inside todo_app
    output: 
    cd todo_app
    type nul> index.html
    
    Example 3:
    user  Query: create a todo project inside the index.html file using html css and js
    output: 
    cd todo_app
   echo ^<html lang="en"^> > index.html
echo ^<head^> >> index.html
echo     ^<meta charset="UTF-8"^> >> index.html
    

    Example :
    User Query: What is the weather of new york?
    Output: {{ "step": "plan", "content": "The user is interseted in weather data of new york" }}
    Output: {{ "step": "plan", "content": "From the available tools I should call get_weather" }}
    Output: {{ "step": "action", "function": "weather_condition", "input": "new york" }}
    Output: {{ "step": "observe", "content": "12 degree cel" }}
    Output: {{ "step": "output", "content": "The weather for new york seems to be 12 degrees." }}

"""
class My_output(BaseModel):
        step: str=Field(...,description="the id of the step example : plan action observe output")
        content: Optional[str]=Field(None,description="the output of every step ")
        function: Optional[str]=Field(None,description=" The name of function if the step is action")
        input:  Optional[str]=Field(None,description=" The input parameter for the function")
    


messages = [
    { "role": "system", "content": system_prompt },
]


query = input("> ")
messages.append({ "role": "user", "content": query })


while True:
    response = client.chat.completions.parse(
        model="openai/gpt-oss-120b",
        response_format=My_output,
        messages=messages
    )

    parsed_response = response.choices[0].message.content
    messages.append({ "role": "assistant", "content":parsed_response  })
    parsed_response = response.choices[0].message.parsed
    

    if parsed_response.step == "plan":
            print(f"🧠: {parsed_response.content}")
            continue
    if parsed_response.step == "observe":
            print(f"🧠: {parsed_response.content}")
            continue

    if parsed_response.step == "action":
            tool_name = parsed_response.function
            tool_input = parsed_response.input
            tool_response= available_tools[tool_name](tool_input)
           
            print(f"🛠️: Calling Tool:{tool_name} with input {tool_input}")
            messages.append({ "role": "developer", "content":json.dumps({
                   
                    "step":"action", "function":tool_name,"input":tool_input,"content":tool_response
                })
                             })
            
            continue

        
    if parsed_response.step == "output":
            print(f"🤖: {parsed_response.content}")
            break