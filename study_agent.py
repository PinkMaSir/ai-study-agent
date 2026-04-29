
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load API key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# -------------------------
# Agent 1: Classifier
# -------------------------

def classify_question(question):
    prompt = f"""
You are a math question classifier.

Classify the following question into one of:

- Algebra
- Geometry
- Calculus
- Statistics
- Other

Question:
{question}

Return only the category name.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()

# -------------------------
# Agent 2: Solver
# -------------------------

def solve_question(question, category):
    prompt = f"""
You are a helpful math tutor.

Category: {category}

Solve this problem step by step:

{question}

Show full reasoning.
"""

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content

# -------------------------
# Agent 3: Practice Generator
# -------------------------

def generate_practice(question, category):
    prompt = f"""
You are a math tutor.

Original question:
{question}

Category:
{category}

Generate 3 similar practice questions.
Only output the questions.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content

# -------------------------
# Agent 4: Answer Checker
# -------------------------

def check_answer(question, user_answer):
    prompt = f"""
You are a math grader.

Question:
{question}

Student Answer:
{user_answer}

Check if correct.

Return:
- Correct or Incorrect
- Correct solution
- Explanation
"""

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content

# -------------------------
# Main Workflow
# -------------------------

def run_agent():

    print("\n🎓 AI Study Copilot Agent")
    print("--------------------------")

    question = input("\nEnter your math question:\n")

    print("\n🔍 Classifying question...")
    category = classify_question(question)

    print(f"📚 Category: {category}")

    print("\n🧠 Solving problem...")
    solution = solve_question(question, category)

    print("\n✅ Solution:\n")
    print(solution)

    print("\n📝 Generating practice questions...")
    practice = generate_practice(question, category)

    print("\n📌 Practice Questions:\n")
    print(practice)

    check = input("\nDo you want to check your answer? (y/n): ")

    if check.lower() == "y":

        user_answer = input("\nEnter your answer:\n")

        print("\n📊 Checking answer...")
        feedback = check_answer(question, user_answer)

        print("\n🧾 Feedback:\n")
        print(feedback)

# -------------------------

if __name__ == "__main__":
    run_agent()
