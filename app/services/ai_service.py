# app/services/ai_service.py

import os
from openai import AzureOpenAI  # <-- Use the correct Azure client
from dotenv import load_dotenv
from typing import List

# Load all variables from our .env file
load_dotenv()

# --- 1. Load All 4 Values ---
api_key = os.getenv("AZURE_OPENAI_KEY")
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
api_version = os.getenv("OPENAI_API_VERSION")
deployment_name = os.getenv("AZURE_DEPLOYMENT_NAME")

# Check that all values are present
if not all([api_key, endpoint, api_version, deployment_name]):
    raise ValueError("ERROR: .env file is missing one of these: AZURE_OPENAI_KEY, AZURE_OPENAI_ENDPOINT, OPENAI_API_VERSION, AZURE_DEPLOYMENT_NAME")

# --- 2. Initialize the Azure Client ---
# This client is now built using all our .env variables
client = AzureOpenAI(
    api_key=api_key,
    azure_endpoint=endpoint,
    api_version=api_version
)

print("✅ Azure OpenAI client initialized successfully.") # A good sign!

# --- 3. Update the Helper Function ---
# This function will now send all requests to your deployment
def get_llm_response(prompt: str):
    try:
        completion = client.chat.completions.create(
            # Use the deployment name from your .env file
            model=deployment_name, 
            messages=[
                {"role": "system", "content": "You are a helpful assistant for PSA's 'Ascend' career co-pilot app."},
                {"role": "user", "content": prompt}
            ]
        )
        return completion.choices[0].message.content
    except Exception as e:
        print(f"Error calling Azure OpenAI API: {e}")
        return f"Error: Could not get response from AI. {e}"

# --- All other functions now work automatically ---

def summarize_task_feedback(feedback_text: str, trainee_name: str, performance_insight: str):
    prompt = f"""
    A trainee named {trainee_name} submitted the following feedback for a task:
    "{feedback_text}"
    Their performance was rated as: {performance_insight}.
    Please provide a concise, 1-2 sentence constructive summary for the manager.
    """
    return get_llm_response(prompt)

def generate_career_path_advice(user_goals: str, user_skills: List[str], current_role: str):
    skills_str = ", ".join(user_skills)
    prompt = f"""
    A PSA employee has the following profile:
    - Current Role: {current_role}
    - Stated Goals/Interests: "{user_goals}"
    - Current Skills: {skills_str}
    Based on this, suggest 2-3 potential next career steps or roles within PSA.
    """
    return get_llm_response(prompt)

def get_skill_gap_recommendations(skill_gaps: List[str]):
    gaps_str = ", ".join(skill_gaps)
    prompt = f"An employee has the following identified skill gaps: {gaps_str}. For each, provide one specific, actionable recommendation."
    return get_llm_response(prompt)
    
def get_chatbot_response(message: str):
    wellbeing_prompt = f"""
    An employee is using the well-being support chatbot. 
    User message: "{message}"
    Respond as a supportive, empathetic, and helpful corporate chatbot.
    """
    return get_llm_response(wellbeing_prompt)