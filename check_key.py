# check_key.py
#python check_key.py
import os
from openai import AzureOpenAI  # <-- THE FIX: Import AzureOpenAI
from dotenv import load_dotenv

print("Attempting to load Azure API keys from .env file...")
load_dotenv()

api_key = os.getenv("AZURE_OPENAI_KEY")
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
api_version = os.getenv("OPENAI_API_VERSION")

if not api_key:
    print("❌ ERROR: AZURE_OPENAI_KEY not found in .env file.")
    exit()
if not endpoint:
    print("❌ ERROR: AZURE_OPENAI_ENDPOINT not found in .env file.")
    exit()
if not api_version:
    print("❌ ERROR: OPENAI_API_VERSION not found in .env file.")
    exit()

print("Keys found. Connecting to Azure OpenAI...")

try:
    # Initialize the Azure client
    client = AzureOpenAI(
        api_key=api_key,
        azure_endpoint=endpoint,
        api_version=api_version
    )
    
    # --- IMPORTANT ---
    # In Azure, you use a "deployment name", not a "model name".
    # You MUST get this name from your hackathon organizers.
    # I am GUESSING it might be "gpt-35-turbo".
    #
    # ❗️❗️ REPLACE "gpt-35-turbo" WITH YOUR REAL DEPLOYMENT NAME ❗️❗️
    #
    deployment_name = "gpt-5-mini"
    
    print(f"Testing with deployment name: '{deployment_name}'")

    # Make a simple test API call
    response = client.chat.completions.create(
        model=deployment_name,  # <-- Use your deployment name here
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello!"}
        ]
    )
    
    print("\n" + "="*30)
    print("✅ SUCCESS! Your Azure API key and endpoint are working.")
    print(f"Response from model: {response.choices[0].message.content}")
    print("="*30)

except Exception as e:
    print("\n" + "="*30)
    print("❌ ERROR: Your Azure credentials or deployment name are incorrect.")
    print(f"Details: {e}")
    print("="*30)