import os
import json
from datetime import datetime
from dotenv import load_dotenv
import asana
from asana.rest import ApiException
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

model = "llama-3.3-70b-versatile"

configuration = asana.Configuration()
configuration.access_token = os.getenv("ASANA_ACCESS_TOKEN", "")
api_client = asana.ApiClient(configuration)

task_api_instance = asana.TasksApi(api_client)

def create_asana_task(task_name, due_on = "today"):
    """
        Creates a task in Asana given the name of the task and when it is due

        Example call:

        create_asana_task("Test Task", "2024-06-24")
        Args:
            task_name (str): The name of the task in Asana
            due_on (str): The date the task is due in the format YYYY-MM-DD. If not given, the current day is used
        Returns:
            str: The API response of adding the task to Asana or an error message if the API call threw an error
        """
    if due_on == "today":
        due_on = str(datetime.now().date())
    task_body = {
        "data":{
            "name":task_name,
            "due_on": due_on,
            "projects": [os.getenv("ASANA_PROJECT_ID")]
        }
    }
    try:
        api_response = task_api_instance.create_task(task_body,{})
        return json.dumps(api_response, indent=2)

    except ApiException as e:
        return f"Exception when calling task api -> create task {e}"


def get_tools():
    tools = [
        {
            "type": "function",
            "function": {
                "name": "create_asana_task",
                "description":"Creates a task in asana given the name of the task and due date",
                "parameters":{
                    "type":"object",
                    "properties":{
                        "task_name":{
                            "type":"string",
                            "description":"Name of the task in asana"

                        },
                        "due_on":{
                            "type":"string",
                            "description":"The day the task is due on in the YYYY-MM-DD format"
                        },
                    },
                    "required":["task_name"]
                },
            },
        }
    ]
    return tools


def main():
    messages = [
        {
            "role": "system",
            "content": f"You are the personal assistant who helps manage tasks in asana. The current date is {datetime.now().date()}"
        }
    ]
    while True:
        user_input = input("Chat with the Ai (q = quit)").strip()

        if user_input.lower() == "q":
            break

        messages.append({
            "role":"user",
            "content": user_input
        })
        ai_response = prompt_ai(messages)
        print(ai_response)

def prompt_ai(messages):
    completion = client.chat.completions.create(
        model=model,
        tools=get_tools(),
        messages=messages
    )
    response_message = completion.choices[0].message
    tool_calls = response_message.tool_calls
    if tool_calls:
        available_functions = {
            "create_asana_task":create_asana_task
        }
        messages.append(response_message)
        for tool_call in tool_calls:
            function_name = tool_call.function.name
            function_to_call = available_functions[function_name]
            function_args = json.loads(tool_call.function.arguments)
            function_response = function_to_call(**function_args)

            messages.append({
                "tool_call_id":tool_call.id,
                "role":"tool",
                "name":function_name,
                "content": function_response
            })
        second_response = client.chat.completions.create(
            model = model,
            messages = messages
        )
        return second_response.choices[0].message.content
    
    return response_message.content


if __name__ == "__main__":
    main()
