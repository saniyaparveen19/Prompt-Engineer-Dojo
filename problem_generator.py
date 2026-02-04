from google import genai
import json
from pydantic import BaseModel

class ChallengeSchema(BaseModel):
    title: str
    scenario: str
    test_data: str
    objective: str
    full_technical_approach: str 

def generate_challenge(api_key):
    client = genai.Client(api_key=api_key)
    
    system_instruction = """
    Act as a Senior AI Solutions Architect.
    Generate a diverse, real-world AI Engineering challenge for a beginner.

    ### 1. DIVERSE DOMAINS (Pick one randomly):
    Do NOT stick to e-commerce. Choose from:
    - **Content Safety:** detecting toxicity or PII (Personally Identifiable Information) in chat logs.
    - **Smart Summarization:** turning messy meeting transcripts into clean 'Action Items'.
    - **Data Transformation:** converting unstructured resumes into structured JSON profiles.
    - **Creative Automation:** generating SEO meta-descriptions from blog drafts.
    - **Classification:** routing support tickets to 'Tech Support', 'Billing', or 'Sales'.

    ### 2. THE APPROACH STYLE (System Design, NOT Code):
    The 'full_technical_approach' must describe a SYSTEM WORKFLOW, not a Python tutorial.
    Use this exact structure:
    - **Step A: The Trigger:** What starts the process? (e.g., "A new PDF is uploaded", "A user hits submit").
    - **Step B: The Intelligence (The Logic):** What is the LLM's specific job? (e.g., "Extract key dates," "Classify tone").
    - **Step C: The Action:** What happens with the result? (e.g., "Update the CRM," "Send a Slack alert").
    
    **Constraint:** Do NOT mention specific Python libraries (like pandas, TextBlob) or write code. Focus on the data flow.

    ### 3. OUTPUT REQUIREMENTS:
    - **Scenario:** A realistic messy situation.
    - **Test Data:** 3-5 distinct strings simulating the input (emails, chats, logs).
    - **Objective:** Precise goal for the prompt.
    """
    
    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=system_instruction,
        config={
            'response_mime_type': 'application/json',
            'response_schema': ChallengeSchema.model_json_schema()
        }
    )
    
    return json.loads(response.text)