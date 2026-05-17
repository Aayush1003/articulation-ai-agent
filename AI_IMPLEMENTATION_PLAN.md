# AI Agent Implementation Plan: Exams Articulation

To transform this repository from static preparation material into an interactive **Articulation AI Agent**, we will implement a multi-agent system that simulates the Exams testing environment, evaluates user responses, and provides personalized coaching.

## 🤖 System Architecture

We will use a **Multi-Agent Architecture** (e.g., using LangGraph, CrewAI, or Vercel AI SDK).

### 1. The Generator Agent
**Role**: Dynamically creates mock questions based on the Exams syllabus.
- **Email Task**: Generates a random corporate scenario, strict word limit (e.g., 70-100 words), and 5-6 mandatory keywords.
- **Verbal Task**: Generates Para Jumbles or Reading Comprehension passages.

### 2. The Evaluator Agent (The Strict Grader)
**Role**: Simulates the automated grading engine used by TCS.
- **Keyword Checker**: Programmatically verifies if all mandatory keywords are used without altering their tense.
- **Constraint Checker**: Verifies if the word count is within the exact limits.
- **Syntax Checker**: Uses NLP to detect spelling and grammatical errors.

### 3. The Coach Agent
**Role**: Provides constructive feedback to the user.
- Highlights grammatical mistakes.
- Suggests better vocabulary (e.g., replacing "sad" with "disappointed").
- Provides an "Ideal Solution" rewritten from the user's input.

## 🛠️ Technology Stack
*   **Backend / Logic**: Python (LangChain/CrewAI) or Node.js (Vercel AI SDK).
*   **LLM Model**: Google Gemini 1.5 Pro or OpenAI GPT-4o (requires strong reasoning for grammar and tone evaluation).
*   **Interface**: 
    *   *Phase 1*: Terminal/CLI application for quick practice.
    *   *Phase 2*: A Web Application (Next.js + TailwindCSS) with a timer to simulate exam pressure.

## 🔄 Workflow Diagram (Email Evaluation)

1. **System**: Generates Scenario & Keywords.
2. **User**: Types the email response and submits.
3. **Agent Pipeline**:
    - *Step 1*: Code-based check for Word Count and Keyword matching.
    - *Step 2*: LLM grades Grammar, Tone, and Context.
    - *Step 3*: LLM generates detailed feedback and a perfect model email.
4. **System**: Displays Score, Feedback, and Model Answer.

## 🚀 Phase 1: CLI Implementation
I have provided a starter Python script (`articulation_agent.py`) in the repository. This script uses a basic AI evaluation loop for the Email Writing section. You can run it locally to practice.
