import os
import json
import re

# IMPORTANT: You will need the 'google-generativeai' package installed.
# pip install google-generativeai
try:
    import google.generativeai as genai
except ImportError:
    print("Please install google-generativeai: pip install google-generativeai")
    exit(1)

# Configure your Gemini API Key
API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_GEMINI_API_KEY")
if API_KEY == "YOUR_GEMINI_API_KEY":
    print("WARNING: Please set your GEMINI_API_KEY in the environment variables or update the script.")

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-pro')

def evaluate_email(user_email: str, scenario: str, keywords: list, word_limit_min: int, word_limit_max: int):
    print("\n" + "="*50)
    print("🔍 AI EVALUATION STARTED")
    print("="*50)

    # 1. Code-based Constraints Check
    words = user_email.split()
    word_count = len(words)
    print(f"\n📊 Word Count: {word_count} (Limit: {word_limit_min}-{word_limit_max})")
    
    if word_count < word_limit_min or word_count > word_limit_max:
        print("❌ WORD COUNT FAILED! You will lose significant marks.")
    else:
        print("✅ WORD COUNT PASSED!")

    # Keyword Check (Strict, Case-insensitive, Exact Word or Stem)
    missing_keywords = []
    user_email_lower = user_email.lower()
    for kw in keywords:
        # Simple regex to find keyword
        if not re.search(r'\b' + re.escape(kw.lower()) + r'\b', user_email_lower):
            missing_keywords.append(kw)

    if missing_keywords:
        print(f"❌ MISSING KEYWORDS: {', '.join(missing_keywords)}")
    else:
        print("✅ ALL KEYWORDS USED!")

    print("\n🧠 Sending to LLM for Grammar and Tone Evaluation...")

    prompt = f"""
    You are a strict evaluator for the Exams Business Communication Assessment.
    Evaluate the following email written by a candidate.

    Scenario: {scenario}
    Mandatory Keywords: {', '.join(keywords)}
    Candidate Email:
    \"\"\"{user_email}\"\"\"

    Please provide a strict evaluation in the following JSON format:
    {{
        "grammar_errors": ["list of errors with explanation"],
        "tone_feedback": "feedback on professional tone",
        "overall_score": "Score out of 10",
        "ideal_rewrite": "A perfect, professional version of the email using all keywords"
    }}
    Ensure your response is ONLY valid JSON.
    """

    try:
        response = model.generate_content(prompt)
        # Parse JSON from response
        response_text = response.text.strip()
        if response_text.startswith("```json"):
            response_text = response_text[7:-3]
        elif response_text.startswith("```"):
            response_text = response_text[3:-3]
            
        evaluation = json.loads(response_text)

        print("\n📝 GRAMMAR ERRORS:")
        if not evaluation.get("grammar_errors"):
            print("  - None found. Good job!")
        for err in evaluation.get("grammar_errors", []):
            print(f"  - ❌ {err}")

        print(f"\n🗣️ TONE FEEDBACK: {evaluation.get('tone_feedback', '')}")
        print(f"\n⭐ OVERALL SCORE: {evaluation.get('overall_score', '')}/10")
        
        print("\n✨ IDEAL REWRITE (Learn from this):")
        print("-" * 40)
        print(evaluation.get("ideal_rewrite", ""))
        print("-" * 40)

    except Exception as e:
        print(f"Error during AI evaluation: {e}")

def main():
    print("Welcome to the Exams Articulation AI Agent 🤖")
    print("This agent evaluates your Email Writing skills.")
    
    scenario = "You are a project manager. Write an email to the client, Mr. Johnson, informing him about a 2-day delay in delivering the final module due to a technical glitch."
    keywords = ["apologize", "delay", "technical glitch", "final module", "resolved", "Wednesday"]
    
    print("\n📋 SCENARIO:")
    print(scenario)
    print(f"\n🔑 MANDATORY KEYWORDS: {', '.join(keywords)}")
    print(f"📏 WORD LIMIT: 50 - 100 words")

    print("\nType your email below (Press Enter, then CTRL+D on Mac/Linux or CTRL+Z on Windows to submit):")
    
    import sys
    user_email = sys.stdin.read().strip()
    
    if not user_email:
        print("No email provided. Exiting.")
        return

    evaluate_email(user_email, scenario, keywords, 50, 100)

if __name__ == "__main__":
    main()
