"""
AI Career Coach
===============
Get personalized AI career advice based on
your profile, skills, and goals.

Features:
- Personalized advice based on your profile
- Multi-turn conversation with memory
- Saves advice to file
- Follow-up questions supported

Built with Groq API + LLaMA 3.1

Author: Vasavi Parla
GitHub: https://github.com/vasavivas
"""

import os
from groq import Groq
from dotenv import load_dotenv

# Load API key
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# FUNCTION: Collect user profile
# Gets all details needed for personalized advice

def collect_profile():
    print("\n" + "─" * 55)
    print("TELL ME ABOUT YOURSELF")
    print("─" * 55)
    print("(Press Enter to skip any field)\n")

    profile = {
        "name": input("Your name: ").strip() or "Developer",
        "years": input("Years of experience: ").strip() or "0",
        "current_role": input("Current role: ").strip() or "Developer",
        "skills": input("Current skills (comma separated): ").strip() or "Not specified",
        "target_role": input("Target AI role: ").strip() or "AI Engineer",
        "timeline": input("Timeline to get job (e.g. 2 months): ").strip() or "3 months",
        "location": input("Location (for salary context): ").strip() or "India",
        "education": input("Education: ").strip() or "Not specified"
    }

    return profile



# FUNCTION: Get initial career advice
# Sends full profile to AI for analysis

def get_initial_advice(profile):
    """
    Builds a detailed prompt with user's profile.
    AI responds with structured career roadmap.

    This is prompt engineering in action:
    → Giving AI specific format to follow
    → Including all context it needs
    → Getting structured, useful output
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        temperature=0.3,  # slightly creative but still factual
        messages=[
            {
                "role": "system",
                "content": """You are an expert AI career coach specializing in helping 
developers transition into AI Engineering roles.

Give specific, actionable advice. Be encouraging but realistic.
Always structure your response with these exact sections:

1. PROFILE ASSESSMENT
2. ARE YOU ON THE RIGHT TRACK?
3. TOP 3 SKILLS TO FOCUS ON (with specific resources)
4. PROJECTS TO BUILD (2-3 specific project ideas)
5. REALISTIC TIMELINE
6. SALARY EXPECTATION (based on location)
7. MOTIVATIONAL MESSAGE"""
            },
            {
                "role": "user",
                "content": f"""Please give me a complete career roadmap based on my profile:

Name: {profile['name']}
Current Role: {profile['current_role']}
Experience: {profile['years']} years
Current Skills: {profile['skills']}
Target Role: {profile['target_role']}
Timeline: {profile['timeline']}
Location: {profile['location']}
Education: {profile['education']}

Give me honest, specific advice for my exact situation."""
            }
        ]
    )

    return response.choices[0].message.content



# FUNCTION: Handle follow-up questions
# Keeps profile context in every message
# This is how memory works — send history!

def ask_followup(question, profile, conversation_history):
    """
    Sends full conversation history with each message.
    This gives AI memory of what was discussed.

    Memory pattern:
    → Store all messages in a list
    → Send entire list with every new question
    → AI sees full context = remembers everything
    """

    # Add user question to history
    conversation_history.append({
        "role": "user",
        "content": question
    })

    # Build messages with system context + full history
    messages = [
        {
            "role": "system",
            "content": f"""You are an AI career coach helping {profile['name']}.
Their profile: {profile['years']} years exp, skills: {profile['skills']}, 
target: {profile['target_role']}, location: {profile['location']}.
Give specific, actionable advice based on their profile."""
        }
    ]

    # Add full conversation history
    messages.extend(conversation_history)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        temperature=0.3,
        messages=messages
    )

    answer = response.choices[0].message.content

    # Add AI answer to history
    conversation_history.append({
        "role": "assistant",
        "content": answer
    })

    return answer



# FUNCTION: Save advice to file

def save_advice(profile, advice, filename=None):
    if not filename:
        # Create filename from user's name
        name = profile['name'].replace(" ", "_").lower()
        filename = f"career_advice_{name}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"AI Career Advice for {profile['name']}\n")
        f.write("=" * 55 + "\n\n")
        f.write(f"Profile:\n")
        for key, value in profile.items():
            f.write(f"  {key.title()}: {value}\n")
        f.write("\n" + "=" * 55 + "\n\n")
        f.write("CAREER ADVICE:\n\n")
        f.write(advice)

    print(f"\n Advice saved to {filename}")



# MAIN: App entry point

def main():
    print("\n" + "=" * 55)
    print(" AI CAREER COACH  —  Powered by LLaMA 3.1")
    print("=" * 55)
    print("Get personalized AI career roadmap!\n")

    # Step 1: Collect profile
    profile = collect_profile()

    print("\n Analyzing your profile...")
    print("Getting personalized advice from AI...\n")

    # Step 2: Get initial advice
    advice = get_initial_advice(profile)

    # Step 3: Display advice
    print("\n" + "=" * 55)
    print(f"CAREER ROADMAP FOR {profile['name'].upper()}")
    print("=" * 55)
    print(advice)
    print("=" * 55)

    # Step 4: Save advice
    save = input("\nSave this advice? (y/n): ").strip().lower()
    if save == "y":
        save_advice(profile, advice)

    # Step 5: Follow-up questions with memory
    print("\n You can now ask follow-up questions!")
    print("I remember your full profile and advice above.")
    print("Type 'exit' to quit\n")

    # Start conversation history with initial exchange
    conversation_history = [
        {
            "role": "user",
            "content": f"Give me career advice. My profile: {profile}"
        },
        {
            "role": "assistant",
            "content": advice
        }
    ]

    while True:
        question = input("You: ").strip()

        if not question:
            continue

        if question.lower() == "exit":
            print(f"\n Good luck {profile['name']}! You've got this!")
            break

        print("\n Thinking...\n")
        answer = ask_followup(question, profile, conversation_history)
        print(f" Coach: {answer}\n")
        print("─" * 45 + "\n")


if __name__ == "__main__":
    main()
