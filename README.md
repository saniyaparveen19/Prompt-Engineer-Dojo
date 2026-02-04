# 🥋 Prompt Engineer Dojo

A gamified AI training arena where you battle against a "Pro AI" to master the art of Prompt Engineering.

## 🚀 How it Works
1.  **The Challenge:** The system generates a realistic AI engineering scenario (e.g., "Redact PII from chat logs").
2.  **The Approach:** It gives you a 3-step System Design (Trigger -> Intelligence -> Action).
3.  **The Battle:** You write a prompt to solve it. A "Pro AI" writes one too.
4.  **The Verdict:** An AI Judge compares the outputs AND the prompts, giving you a detailed critique on what you missed.

## 🛠️ Installation

1.  **Clone the repo:**
    ```bash
    git clone [https://github.com/yourusername/prompt-dojo.git](https://github.com/yourusername/prompt-dojo.git)
    cd prompt-dojo
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up API Key:**
    Create a `.env` file and add your Google Gemini API key:
    ```
    GEMINI_API_KEY=your_key_here
    ```

4.  **Run the Dojo:**
    ```bash
    python app.py
    ```
    *(The app will automatically launch in your browser on port 8507)*

## 📂 Project Structure
* `app.py`: The main Streamlit UI and logic controller.
* `problem_generator.py`: Generates diverse, system-design focused challenges.
* `pro_writer.py`: The "Master AI" that generates the benchmark prompt (using the 9-Key Framework).
* `evaluator.py`: The "Judge" that compares your work vs. the Pro and gives detailed feedback.