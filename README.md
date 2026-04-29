
# AI Study Copilot Agent 🤖📚

This project implements a **multi-agent AI learning assistant** using Python and OpenAI API.

## Features

- Question classification
- Step-by-step solving
- Practice question generation
- Answer checking
- Multi-step agent workflow

## Project Structure

```
ai_study_agent/
│
├── study_agent.py
├── requirements.txt
├── .env.example
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Setup API Key

Create `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

## Run

```bash
python study_agent.py
```

## Example

Input:

```
2x^2 + 5x - 3 = 0
```

Output:

- Classification
- Solution
- Practice questions
- Answer checking

## Why This Project Uses Tokens

This system performs **multiple LLM calls per query**, including:

1. Classification Agent  
2. Solver Agent  
3. Practice Generator Agent  
4. Answer Checker Agent  

Each user interaction requires multiple reasoning steps, making it suitable for token-based workflows.

## Tech Stack

- Python
- OpenAI API
- dotenv

## License

MIT
