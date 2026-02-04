import os
from dotenv import load_dotenv
from google import genai

# 1. Load variables from .env
load_dotenv()

# 2. Get the API key from the environment
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ Error: GEMINI_API_KEY not found in .env file.")
else:
    # Initialize the client
    client = genai.Client(api_key=api_key)

    print(f"{'='*50}")
    print("   AVAILABLE GOOGLE AI MODELS (JAN 2026)")
    print(f"{'='*50}")

    # 3. List and print supported models
    for m in client.models.list():
        # Only show models that support text generation (GenerateContent)
        if "generateContent" in m.supported_actions:
            print(f"🔹 Model Name: {m.display_name}")
            # Use m.name for your model_id in other scripts
            print(f"   ID for Code: {m.name}") 
            print(f"   Description: {m.description[:70]}...")
            print("-" * 50)
            