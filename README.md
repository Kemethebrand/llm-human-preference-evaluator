# AI Model Evaluation Pipeline (RLHF Preference Utility)

A lightweight, terminal-based Command-Line Interface (CLI) application engineered to handle human preference labeling for Large Language Model (LLM) outputs. This utility plays a fundamental role in RLHF (Reinforcement Learning from Human Feedback) alignment data-collection workflows.

## Features
- **Paired Comparison UI:** Displays target prompts along with blind model generations sequentially.
- **Input Sanitization & Validation:** Built-in loop handlers to ensure clean data validation (restricts evaluations strictly to 'A' or 'B').
- **Structured Data Export:** Converts terminal human choices into a structured object ready for database streaming or fine-tuning pipelines.

## How It Works
The script loads batch sets compiled as lists of nested object primitives, structures them natively, prompts human interaction, and maps preference metrics dynamically.
