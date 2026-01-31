import os
import json
from litellm import completion

# ==========================================
# CONFIGURATION
# ==========================================
# OPTION A: Use Local Ollama (e.g., qwen3, llama3, gpt-oss)
# Make sure you have pulled the model: `ollama pull qwen3`
MODEL_NAME = "ollama/qwen3:30b" 

# OPTION B: Use Google Gemini (Uncomment to use)
# os.environ["GEMINI_API_KEY"] = "YOUR_GEMINI_API_KEY_HERE"
# MODEL_NAME = "gemini/gemini-1.5-flash"

print(f"🚀 Running Agent script using model: {MODEL_NAME}\n")

# ==========================================
# STEP 1: Basic LLM Interaction (The "France" Example)
# ==========================================
print("--- STEP 1: Basic Interaction (Capital of France) ---")

# In the notebook, this demonstrates simple completion.
# We use role-based messages which LiteLLM handles for all models.
messages = [{"role": "user", "content": "The capital of france is"}]

response = completion(
    model=MODEL_NAME,
    messages=messages,
    max_tokens=2000
)

print("Output:")
print(response.choices[0].message.content)
print("\n" + "="*50 + "\n")


# ==========================================
# STEP 2: The Agent Setup
# ==========================================
print("--- STEP 2: Defining the Dummy Agent System Prompt ---")

# This is the exact prompt from the notebook
SYSTEM_PROMPT = """Answer the following questions as best you can. You have access to the following tools:

get_weather: Get the current weather in a given location

The way you use the tools is by specifying a json blob.
Specifically, this json should have a `action` key (with the name of the tool to use) and a `action_input` key (with the input to the tool going here).

The only values that should be in the "action" field are:
get_weather: Get the current weather in a given location, args: {{"location": {{"type": "string"}}}}
example use :
{{ "action": "get_weather", "action_input": {"location": "New York"} }}

ALWAYS use the following format:

Question: the input question you must answer 
Thought: you should always think about one action to take. Only one action at a time in this format: 
Action:

$JSON_BLOB
Observation: the result of the action. This Observation is unique, complete, and the source of truth. ... 
(this Thought/Action/Observation can repeat N times, you should take several steps when needed. The $JSON_BLOB must be formatted as markdown and only use a SINGLE action at a time.)

You must always end your output with the following format:

Thought: I now know the final answer 
Final Answer: the final answer to the original input question

Now begin! Reminder to ALWAYS use the exact characters 'Final Answer:' when you provide a definitive answer."""

# Define the user question
user_question = "What's the weather in London?"

# Construct the initial message history
agent_messages = [ {"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user_question} ]

print("System Prompt and User Question loaded.")
print("\n" + "="*50 + "\n")

# ==========================================
# STEP 3: Initial Generation (Stop before Hallucination)
# ==========================================
print("--- STEP 3: Agent Generation (Stopping at 'Observation:') ---")

# We ask the model to generate the Thought and Action,
# but we STOP it before it invents a fake Observation.
response = completion(
    model=MODEL_NAME,
    messages=agent_messages,
    stop=["Observation:"],
    max_tokens=2000
)  # <--- The critical agent trick to stop

agent_output = response.choices[0].message.content
print("🤖 Agent Output (Thought + Action):")
print(agent_output)

# Update history with what the agent just said
agent_messages.append({"role": "assistant", "content": agent_output})

print("\n" + "="*50 + "\n")

# ==========================================
# STEP 4: Tool Execution (The Dummy Function)
# ==========================================
print("--- STEP 4: Executing the Tool ---")

# The dummy function from the notebook
def get_weather(location):
    return f"the weather in {location} is sunny with low temperatures. \n"

# NOTE: In a real dynamic agent, we would parse the JSON from 'agent_output' here.
# For strict adherence to the notebook's manual steps, we manually call the function
# based on what we see in the output (London).
# Simulating the tool execution
tool_result = get_weather('London')
print(f"🔧 Tool Result: {tool_result}")

#We create the "Observation" string exactly like the notebook
observation_text = f"Observation: {tool_result}"

# Update history: Add the observation as if the User/Environment provided it
agent_messages.append({"role": "user", "content": observation_text})

print("\n" + "="*50 + "\n")

# ==========================================
# STEP 5: Final Answer Generation
# ==========================================
print("--- STEP 5: Final Answer Generation ---")

# Now we call the model again. It sees:
# 1. System Prompt
# 2. Question
# 3. Its own Action (Thought)
# 4. The Observation (Result)
# It should now deduce the final answer.

print("\n" + "="*50)
print("AGENT MESSAGE HISTORY (Pretty Format):")
print("="*50)
print(json.dumps(agent_messages, indent=2))
print("="*50 + "\n")
final_response = completion(model=MODEL_NAME, messages=agent_messages, max_tokens=2000)

print("🤖 Final Agent Answer:") 
print(final_response.choices[0].message.content)