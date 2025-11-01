---
mode: agent
model: Claude Sonnet 3.5 (copilot)
---

<!-- Define the task to achieve, including specific requirements, constraints, and success criteria. -->

## Task Objective:
Build a Python web application using Streamlit that generates interactive multiple-choice quizzes based on user-provided topics.

## Application Requirements:

### Functional Requirements

1. Present a clean interface where users can:
   - Enter a topic or subtopic in a text input field
   - Specify the number of questions (between 5-15)
   - Set the difficulty level (Easy/Medium/Hard)
   - Select grade level 1-10 for target audience

2. Generate relevant multiple-choice questions that:
   - Are focused on the specified topic
   - Include 4 answer options per question:
     - 1 correct answer that is factually accurate and directly answers the question
     - 3 distractors that are plausible, topic-relevant, and factually incorrect, but do not use generic, meta, or vague statements (e.g., avoid options like "Wrong connection to Element" or "Misunderstood concept of Electron")
     - All options must be clear, concise, and not simply repeat or rephrase the question or topic
     - Shuffle the order of options randomly
   - Have exactly one correct answer
   - Display clear, unambiguous question text
   - Vary in complexity based on chosen difficulty

3. Implement the following features:
   - Feedback after completing all questions
   - Score tracking and final results display
   - Option to retry with new questions
   - Progress indicator during quiz
   - Save quiz history (optional)

### Technical requirements:
   - Use Python 3.8+
   - Implement Streamlit for the frontend
   - Follow PEP 8 style guidelines
   - Include error handling for invalid inputs
   - Add appropriate loading states during generation
   - Ensure responsive design for different screen sizes

### Documentation requirements:
   - Include setup instructions
   - List all dependencies in requirements.txt
   - Add comments explaining complex logic
   - Provide example topics/subtopics