# Exams — Articulation Preparation & AI Agent 🤖

Welcome to the **Exams Articulation Preparation** repository. This is the most comprehensive, structured guide to help you **clear the Articulation (Business Skills) track** in the Exams assessment — with an AI-powered practice agent.

---

## 📌 Overview

The **Articulation track** in Exams is a **mandatory prerequisite** (since Nov 2023) that assesses your English proficiency, business communication skills, cross-cultural awareness, and professional conduct. You **must** clear this before appearing for any other proctored assessments.

### Assessment Snapshot

| Aspect | Detail |
|---|---|
| **Duration** | 60 minutes |
| **Questions** | ~40 MCQs (scenario-based) |
| **Passing Marks** | 55% (22/40) |
| **Distinction** | 70% (28/40) |
| **Mode** | Remotely proctored / TCS iON centers |

---

## 🎯 Syllabus & Assessment Modules

The assessment covers **6 core areas**. Each has its own detailed preparation guide in this repository:

| # | Module | What It Tests |
|---|---|---|
| 0 | **[Exams Process](./0_Exam_Process/)** | Complete Exams overview — eligibility, tracks, assessment cycles, incentives |
| 1 | **[Email Writing](./1_Email_Writing/)** | Professional email drafting — structure, tone, keywords, word limits |
| 2 | **[Grammar & Vocabulary](./2_Grammar_and_Vocabulary/)** | Sentence correction, error spotting, prepositions, articles, corporate vocabulary |
| 3 | **[Reading Comprehension](./3_Reading_Comprehension/)** | Passage analysis, inference, main idea identification, vocabulary in context |
| 4 | **[Verbal Ability](./4_Verbal_Ability/)** | Para jumbles, sentence completion, idioms, sentence correction |
| 5 | **[Teams Without Borders](./5_Teams_Without_Borders/)** | Cross-cultural communication, time orientation, virtual team management |
| 6 | **[Meetings & Presentations](./6_Meetings_and_Presentations/)** | Agile meetings, presentation skills, storytelling, active listening, Q&A |
| 10 | **[Process Track (Ultimate Guide)](./10_Process_Track/)** | TCS IQMS, Agile methodologies, SDLC, ITIL Service Management, Data Privacy |

---

## 📂 Repository Structure

```
articulation-ai-agent/
│
├── 0_Exam_Process/           # Complete Exams guide (eligibility, tracks, incentives)
├── 1_Email_Writing/            # Email formats, templates, scenarios, do's & don'ts
├── 2_Grammar_and_Vocabulary/   # Grammar rules, error patterns, corporate vocabulary
├── 3_Reading_Comprehension/    # RC strategies, question types, common traps
├── 4_Verbal_Ability/           # Para jumbles, idioms, sentence correction
├── 5_Teams_Without_Borders/    # Cross-cultural communication, virtual teams
├── 6_Meetings_and_Presentations/ # Meeting etiquette, presentation skills, storytelling
├── 10_Process_Track/           # Ultimate guide for the TCS Process Track assessment
│
├── articulation_agent.py       # AI-powered practice agent (Gemini API)
├── AI_IMPLEMENTATION_PLAN.md   # Technical architecture for the AI agent
├── LICENSE
└── README.md                   # ← You are here
```

---

## 🤖 AI Practice Agent

This repository includes an **AI-powered practice agent** (`articulation_agent.py`) that simulates the exam experience:

- Generates realistic scenarios with mandatory keywords
- Evaluates your email responses for grammar, tone, and keyword usage
- Provides detailed feedback and an ideal model answer
- Uses Google Gemini API for intelligent evaluation

### Quick Start
```bash
pip install google-generativeai
export GEMINI_API_KEY="your-api-key"   # Linux/Mac
set GEMINI_API_KEY=your-api-key        # Windows
python articulation_agent.py
```

> See [AI_IMPLEMENTATION_PLAN.md](./AI_IMPLEMENTATION_PLAN.md) for the full technical architecture.

---

## 🚀 Preparation Strategy (4-Week Plan)

### Week 1: Foundation
- [ ] Read the [Exams Process Guide](./0_Exam_Process/) — understand eligibility, tracks, and timeline
- [ ] Complete all iEvolve learning modules for Articulation
- [ ] Start with [Email Writing](./1_Email_Writing/) — master the 6 C's and email structure
- [ ] Begin daily reading (editorials from The Hindu / Economic Times)

### Week 2: Core Skills
- [ ] Deep-dive into [Grammar & Vocabulary](./2_Grammar_and_Vocabulary/) — focus on error-prone areas
- [ ] Practice [Reading Comprehension](./3_Reading_Comprehension/) — 1 passage daily
- [ ] Start [Verbal Ability](./4_Verbal_Ability/) — 5 para jumbles daily
- [ ] Learn 3 new corporate vocabulary words daily

### Week 3: Advanced Topics
- [ ] Study [Teams Without Borders](./5_Teams_Without_Borders/) — cultural dimensions, virtual etiquette
- [ ] Master [Meetings & Presentations](./6_Meetings_and_Presentations/) — Agile meetings, storytelling
- [ ] Practice email writing with the AI agent
- [ ] Take timed mock tests (40 questions in 60 minutes)

### Week 4: Revision & Exam
- [ ] Revise all quick revision checklists at the end of each module
- [ ] Focus on weak areas identified from mock tests
- [ ] Practice 2-3 full-length mock assessments
- [ ] Register for the assessment cycle and appear for the exam

---

## 💡 Top 10 Tips for the Exam

1. **Articulation is mandatory** — Clear it first before other tracks
2. **Accuracy over complexity** — Simple, error-free sentences > complex ones with mistakes
3. **Understand, don't memorize** — Questions are scenario-based; focus on *why* an approach is better
4. **Time management** — ~1.5 minutes per question; don't get stuck
5. **Eliminate first** — Cross out 2 obviously wrong options to improve your odds
6. **Read all options** — The first "correct-looking" option may not be the best one
7. **Cultural sensitivity** — In TWB questions, always choose the most inclusive/respectful option
8. **Proofread emails** — Save 2-3 minutes for proofreading in email writing sections
9. **Use all keywords** — In email tasks, missing even 1 keyword = major marks deduction
10. **Aim for Distinction (70%)** — Unlocks Innovator tag and higher salary incentive

---

## 📞 Resources & Support

| Resource | Purpose |
|---|---|
| **iEvolve Portal** | Learning modules, progress tracking, exam registration |
| **Fresco Play** | Hands-on labs for technical tracks |
| **Knome Communities** | Peer discussions, previous year question discussions |
| **TD Lead / HR** | Eligibility queries, track selection, cycle-specific rules |
| **This Repository** | Comprehensive preparation material + AI practice agent |

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

*Built with ❤️ to help TCS associates clear Exams Articulation with Distinction.*
