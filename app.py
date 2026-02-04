import streamlit as st
import os
import sys
import subprocess
from dotenv import load_dotenv

from problem_generator import generate_challenge
from pro_writer import get_pro_prompt 
from evaluator import run_battle_execution, get_expert_guidance, log_attempt

# --- 1. APP CONFIGURATION ---
load_dotenv()
st.set_page_config(layout="wide", page_title="Prompt Dojo", page_icon="🥋")
api_key = os.getenv("GEMINI_API_KEY")

st.title("🥋 Prompt Engineer Dojo")
st.markdown("### Master the Art of Talking to AI")

# --- 2. SIDEBAR CONTROLS ---
with st.sidebar:
    st.header("Controls")
    if not api_key:
        api_key = st.text_input("Gemini API Key", type="password")
    
    if st.button("🎲 New Beginner Challenge"):
        if api_key:
            with st.spinner("Crafting a scenario..."):
                challenge = generate_challenge(api_key)
                pro_prompt = get_pro_prompt(api_key, challenge)
                st.session_state.challenge = challenge
                st.session_state.pro_prompt = pro_prompt
                st.session_state.battle_results = None
        else:
            st.error("Please enter an API Key first.")

# --- 3. MAIN DISPLAY LOGIC ---
if "challenge" in st.session_state:
    ch = st.session_state.challenge
    
    st.markdown("---")
    col_info, col_hint = st.columns([2, 1])
    
    with col_info:
        st.subheader(f"📝 {ch['title']}")
        st.write(f"**The Situation:** {ch['scenario']}")
        st.info(f"**Your Mission:** {ch['objective']}")
        
        st.markdown("#### 🛠️ The Approach (System Design)")
        st.markdown(ch['full_technical_approach'])
    
    with col_hint:
        with st.expander("💡 Stuck? Use the 9-Key Framework"):
            st.write("Try structuring your prompt with these keys:")
            st.markdown("""
            - **# Role:** Who is the AI?
            - **# Context:** Background info.
            - **# Task:** Primary goal.
            - **# Logic:** Step-by-step thinking.
            - **# Constraints:** What to avoid.
            - **# Format:** Output structure (JSON/List).
            - **# Examples:** 1-shot examples.
            - **# etc.:** Any other relevant keys.
            """)

    # 4. WORKSPACE & BATTLE
    user_prompt = st.text_area("✍️ Write your Prompt here (Apply the 9 Keys):", height=250, placeholder="Act as a...")

    if st.button("⚔️ Run Battle Simulation"):
        if not user_prompt:
            st.warning("Write a prompt first!")
        else:
            with st.spinner("Running simulation..."):
                # Run execution
                user_out, pro_out = run_battle_execution(
                    api_key, user_prompt, st.session_state.pro_prompt, ch['test_data']
                )
                
                # Get feedback (Now passing user_prompt and pro_prompt too!)
                eval_data = get_expert_guidance(
                    api_key, user_prompt, st.session_state.pro_prompt, user_out, pro_out, ch['objective']
                )
                
                log_attempt(ch['title'], eval_data['score'], eval_data['winner'])
                
                st.session_state.battle_results = {
                    "user_out": user_out, "pro_out": pro_out, "eval": eval_data
                }

    # 5. RESULTS DISPLAY
    if st.session_state.get("battle_results"):
        res = st.session_state.battle_results
        evaluation = res['eval']
        winner = evaluation['winner']
        
        st.markdown("---")
        st.subheader("📊 Battle Results")
        
        # Winner Banner
        if winner == 'User':
            st.success(f"🏆 YOU WON! Score: {evaluation['score']}/10")
            st.balloons()
        elif winner == 'Tie':
            st.warning(f"🤝 IT'S A DRAW! Score: {evaluation['score']}/10")
        else:
            st.info(f"🤖 PRO AI WON. Score: {evaluation['score']}/10")

        # Output Columns
        out_col1, out_col2 = st.columns(2)
        with out_col1:
            st.markdown("#### 👤 Your Output")
            st.code(res['user_out'], language="json")
        with out_col2:
            st.markdown("#### 🤖 Pro Output")
            st.code(res['pro_out'], language="json")

        # --- NEW DYNAMIC CRITIQUE SECTION ---
        st.markdown("---")
        st.subheader(f"🧠 Analysis: {evaluation['headline']}")
        
        c1, c2 = st.columns(2)
        
        # Dynamic Headers based on who won
        if winner == 'User':
            header_left = "✅ Your Winning Move"
            header_right = "❌ Pro's Mistake"
            left_critique = evaluation['winner_critique']
            left_quote = evaluation['winner_quote']
            right_critique = evaluation['loser_critique']
            right_quote = evaluation['loser_quote']
        else:
            header_left = "❌ Your Mistake"
            header_right = "✅ Pro's Winning Move"
            left_critique = evaluation['loser_critique']
            left_quote = evaluation['loser_quote']
            right_critique = evaluation['winner_critique']
            right_quote = evaluation['winner_quote']

        # Display the critique with specific quotes
        with c1:
            st.markdown(f"**{header_left}**")
            st.write(left_critique)
            if left_quote:
                st.info(f"📜 *\"{left_quote}\"*")
        
        with c2:
            st.markdown(f"**{header_right}**")
            st.write(right_critique)
            if right_quote:
                st.error(f"📜 *\"{right_quote}\"*")
            
        # Display Tips
        st.markdown("---")
        st.markdown("**💡 Actionable Tips:**")
        for tip in evaluation['tips']:
            st.markdown(f"- {tip}")

# --- 6. AUTO-OPEN LOGIC (At Bottom) ---
if __name__ == "__main__":
    if "streamlit" not in sys.argv[0]:
        subprocess.run(["streamlit", "run", sys.argv[0], "--server.port", "8507"])
        sys.exit()