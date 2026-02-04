from google import genai
import time
import csv
import os
import json
from datetime import datetime
from pydantic import BaseModel, Field

# --- UPDATED SCHEMA: Focuses on "Winning Moves" and "Losing Mistakes" ---
class EvaluationSchema(BaseModel):
    winner: str = Field(description="Who won? 'User', 'Pro', or 'Tie'. Be unbiased.")
    score: int = Field(description="Score out of 10 for the user (10 = Perfect, even better than Pro)")
    headline: str = Field(description="A punchy 1-sentence summary of the result (e.g., 'Simplicity beat Complexity')")
    
    # The "Why" logic
    winner_critique: str = Field(description="Explanation of what the winner did correctly.")
    winner_quote: str = Field(description="The EXACT line or phrase from the WINNER's prompt that secured the victory.")
    
    loser_critique: str = Field(description="Explanation of what the loser did wrong.")
    loser_quote: str = Field(description="The EXACT line or phrase from the LOSER's prompt that caused the failure.")
    
    tips: list[str] = Field(description="3 actionable tips for the user based on this specific battle.")

def run_battle_execution(api_key, user_prompt, pro_prompt, test_data):
    """Executes both prompts against the test data."""
    client = genai.Client(api_key=api_key)
    model_id = 'gemini-2.5-flash'
    
    # Execute User Prompt (Strict Temperature)
    user_exec = client.models.generate_content(
        model=model_id, 
        contents=f"{user_prompt}\n\nDATA:\n{test_data}",
        config={'temperature': 0}
    )
    
    time.sleep(1) # Safety pause
    
    # Execute Pro Prompt (Strict Temperature)
    pro_exec = client.models.generate_content(
        model=model_id, 
        contents=f"{pro_prompt}\n\nDATA:\n{test_data}",
        config={'temperature': 0}
    )
    
    return user_exec.text, pro_exec.text

def get_expert_guidance(api_key, user_prompt, pro_prompt, user_out, pro_out, objective):
    """
    Detailed Critique:
    Compares prompts text-to-text and output-to-output.
    Finds the exact lines that caused the win or loss.
    """
    client = genai.Client(api_key=api_key)
    
    judge_prompt = f"""
    You are an Impartial AI Judge. Compare these two Prompt Engineering attempts.
    
    OBJECTIVE: {objective}
    
    --- USER ATTEMPT ---
    PROMPT TEXT: {user_prompt}
    ACTUAL OUTPUT: {user_out}
    
    --- PRO ATTEMPT ---
    PROMPT TEXT: {pro_prompt}
    ACTUAL OUTPUT: {pro_out}
    
    CRITERIA FOR JUDGMENT:
    1. **Accuracy:** Did it actually solve the problem?
    2. **Efficiency:** Is the prompt concise? (Over-complicated prompts should LOSE).
    3. **Format:** Did it follow the requested output format (JSON/List)?
    
    IMPORTANT: 
    - The "Pro" AI is NOT perfect. It often over-complicates things. 
    - If the User's prompt is simpler and gets the same/better result, the USER WINS.
    - You must quote the EXACT lines from the prompts that led to your decision.
    """
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=judge_prompt,
        config={
            'response_mime_type': 'application/json',
            'response_schema': EvaluationSchema.model_json_schema()
        }
    )
    return json.loads(response.text)

def log_attempt(challenge_title, score, winner):
    """Saves progress."""
    file_exists = os.path.isfile('growth_log.csv')
    
    with open('growth_log.csv', mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(['Timestamp', 'Challenge', 'Score', 'Winner'])
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        writer.writerow([timestamp, challenge_title, score, winner])