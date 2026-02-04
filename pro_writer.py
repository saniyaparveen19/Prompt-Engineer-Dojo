from google import genai

def get_pro_prompt(api_key, challenge):
    client = genai.Client(api_key=api_key)
    
    # We explicitly instruct the LLM to use the 9-Key Framework 
    # and reference the newly generated 'full_technical_approach'
    instruction = f"""
    You are a Master Prompt Engineer. 
    Create a professional, high-performing prompt for this challenge: {challenge['title']}
    
    REQUIRED FRAMEWORK (The 9 Keys):
    Your response MUST be organized using these headers:
    1. # Role (e.g., Expert Data Analyst)
    2. # Context (The background from the scenario)
    3. # Task (The specific extraction/transformation goal)
    4. # Logic (Step-by-step reasoning instructions)
    5. # Constraints (What NOT to do)
    6. # Format (The structure of the output)
    7. # Examples (Provide a 1-shot example)
    8. # Tone (Professional/Neutral)
    9. # Final Goal (The mission objective) and so on which you think should be added or modified. 
          
         GUIDELINE:
    - There is no restriction to use all 9 keys in every prompt. Use only those which are needed.
    - You are encouraged to modify or add other keys according to the specific technical approach.
    
    Base your logic on this technical approach: {challenge['full_technical_approach']}
    """
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=instruction
    )
    return response.text