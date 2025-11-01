"""
Quiz Generator Application
-------------------------
This application generates interactive multiple-choice quizzes based on user-provided topics.
It uses Streamlit for the frontend interface and loads quiz content from JSON lesson files.
"""

import streamlit as st
import json
import random
import os
from pathlib import Path

class QuizGenerator:
    """Handles quiz generation and management."""
    
    def __init__(self):
        """Initialize the quiz generator with default settings."""
        self.lessons_path = Path("lessons")
        self.available_topics = self._load_available_topics()
        
    def _load_available_topics(self):
        """Load available topics from the lessons directory."""
        topics = []
        if self.lessons_path.exists():
            for file in self.lessons_path.glob("*.json"):
                topics.append(file.stem.replace("_", " "))
        return topics
    
    def load_topic_content(self, topic):
        """Load content for a specific topic."""
        file_path = self.lessons_path / f"{topic.replace(' ', '_')}.json"
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            st.error(f"Topic content not found for: {topic}")
            return None
    
    def generate_question(self, topic_content, difficulty, subtopic=None):
        """Generate a quiz question from the topic content."""
        if not topic_content or 'lessons' not in topic_content:
            return None
            
        # Select a lesson/subtopic
        lesson = random.choice(topic_content['lessons'])
        
        # Get concepts and vocabulary for options
        concepts = lesson.get('key_concepts', [])
        vocab = lesson.get('vocabulary', [])
        explanations = lesson.get('detailed_explanation', '').split('.')
        examples = lesson.get('examples', [])
        
        # Generate question and options based on difficulty
        if difficulty == "Easy":
            # Simple recall questions about key concepts
            if concepts:
                concept = random.choice(concepts)
                question = f"Which of the following correctly describes {concept}?"
                # Find the explanation for this concept in the detailed explanation
                correct_exp = next((exp.strip() for exp in explanations 
                                 if concept.lower() in exp.lower()), 
                                explanations[0] if explanations else "")
                correct_answer = correct_exp[:100] if correct_exp else f"Definition of {concept}"
                
                # Generate plausible but incorrect options
                wrong_options = [
                    # Take other relevant explanations but modify them to be incorrect
                    next((exp.strip()[:100] for exp in explanations 
                         if concept.lower() not in exp.lower()), 
                        f"Alternative explanation of {concept}"),
                    # Use related but different concept explanation
                    next((f"Definition of {other_concept}" 
                         for other_concept in concepts if other_concept != concept), 
                        f"Different aspect of {concept}"),
                    # Create a common misconception
                    f"Common misconception: {concept} is similar to {random.choice(vocab) if vocab else 'another term'}"
                ]
            
        elif difficulty == "Medium":
            # Understanding relationships between concepts
            if len(concepts) >= 2:
                concept1, concept2 = random.sample(concepts, 2)
                question = f"How are {concept1} and {concept2} related in {lesson.get('subtopic', 'this topic')}?"
                
                # Find relationships in explanations
                relationship = next((exp.strip() for exp in explanations 
                                  if concept1.lower() in exp.lower() and concept2.lower() in exp.lower()),
                                 f"Both {concept1} and {concept2} are important aspects of {lesson.get('subtopic', 'this topic')}")
                correct_answer = relationship[:100]
                
                # Generate plausible but incorrect relationships
                wrong_options = [
                    f"{concept1} is the opposite of {concept2}",
                    f"{concept1} replaces {concept2} in modern understanding",
                    f"{concept1} and {concept2} are unrelated concepts in {lesson.get('subtopic', 'this topic')}"
                ]
            
        else:  # Hard
            # Application and analysis questions
            if examples and concepts:
                example = random.choice(examples)
                concept = random.choice(concepts)
                question = f"How does {concept} apply to {example}?"
                
                # Find relevant explanation
                application = next((exp.strip() for exp in explanations 
                                 if example.lower() in exp.lower() or concept.lower() in exp.lower()),
                                f"The principle of {concept} explains {example}")
                correct_answer = application[:100]
                
                # Generate plausible but incorrect applications
                wrong_options = [
                    f"This example demonstrates the opposite of {concept}",
                    f"The relationship between {concept} and {example} is coincidental",
                    f"{example} is actually better explained by {random.choice([c for c in concepts if c != concept])}"
                ]
            
        # Default question if the above conditions aren't met
        if not ('question' in locals() and 'correct_answer' in locals() and 'wrong_options' in locals()):
            question = f"What is the main idea of {lesson.get('subtopic', 'this topic')}?"
            correct_answer = explanations[0][:100] if explanations else "Main concept of the topic"
            wrong_options = [
                "Secondary aspect of the topic",
                "Related but different concept",
                "Common misconception about the topic"
            ]
        
        # Combine and shuffle options
        options = wrong_options + [correct_answer]
        random.shuffle(options)
        
        return {
            'question': question,
            'options': options,
            'correct_answer': correct_answer
        }

def main():
    """Main application function."""
    st.set_page_config(page_title="Interactive Quiz Generator", layout="wide")
    st.title("Interactive Quiz Generator")
    
    # Initialize session state if not exists
    if 'current_quiz' not in st.session_state:
        st.session_state.current_quiz = None
    if 'quiz_history' not in st.session_state:
        st.session_state.quiz_history = []
    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    if 'score' not in st.session_state:
        st.session_state.score = 0
    if 'answers' not in st.session_state:
        st.session_state.answers = []
    
    # Initialize quiz generator
    quiz_gen = QuizGenerator()
    
    # Sidebar for quiz settings
    with st.sidebar:
        st.header("Quiz Settings")
        
        # Topic selection
        topic = st.selectbox("Select Topic", quiz_gen.available_topics)
        
        # Number of questions
        num_questions = st.slider("Number of Questions", 5, 15, 10)
        
        # Difficulty level
        difficulty = st.selectbox("Difficulty Level", ["Easy", "Medium", "Hard"])
        
        # Grade level
        grade_level = st.slider("Grade Level", 1, 10, 5)
        
        # Generate quiz button
        if st.button("Generate New Quiz"):
            st.session_state.current_quiz = []
            st.session_state.current_question = 0
            st.session_state.score = 0
            st.session_state.answers = []
            
            # Load topic content
            topic_content = quiz_gen.load_topic_content(topic)
            
            # Generate questions
            for _ in range(num_questions):
                question = quiz_gen.generate_question(topic_content, difficulty)
                if question:
                    st.session_state.current_quiz.append(question)
    
    # Main content area
    if st.session_state.current_quiz:
        # Display progress
        progress = st.session_state.current_question / len(st.session_state.current_quiz)
        st.progress(progress)
        st.write(f"Question {st.session_state.current_question + 1} of {len(st.session_state.current_quiz)}")
        
        # Display current question
        current_q = st.session_state.current_quiz[st.session_state.current_question]
        st.subheader(current_q['question'])
        
        # Display options and handle answer
        user_answer = st.radio("Choose your answer:", current_q['options'], key=f"q_{st.session_state.current_question}")
        
        if st.button("Submit Answer"):
            # Record answer
            is_correct = user_answer == current_q['correct_answer']
            st.session_state.answers.append({
                'question': current_q['question'],
                'user_answer': user_answer,
                'correct_answer': current_q['correct_answer'],
                'is_correct': is_correct
            })
            
            # Update score
            if is_correct:
                st.session_state.score += 1
            
            # Move to next question or show results
            if st.session_state.current_question < len(st.session_state.current_quiz) - 1:
                st.session_state.current_question += 1
                st.experimental_rerun()
            else:
                # Save to quiz history
                st.session_state.quiz_history.append({
                    'topic': topic,
                    'difficulty': difficulty,
                    'grade_level': grade_level,
                    'score': st.session_state.score,
                    'total_questions': len(st.session_state.current_quiz)
                })
                
                # Show final results
                st.success(f"Quiz completed! Your score: {st.session_state.score}/{len(st.session_state.current_quiz)}")
                
                # Show detailed feedback
                st.subheader("Question Review:")
                for idx, answer in enumerate(st.session_state.answers):
                    with st.expander(f"Question {idx + 1}"):
                        st.write(f"Q: {answer['question']}")
                        st.write(f"Your answer: {answer['user_answer']}")
                        st.write(f"Correct answer: {answer['correct_answer']}")
                        if answer['is_correct']:
                            st.success("Correct! ✅")
                        else:
                            st.error("Incorrect ❌")
    else:
        st.info("👈 Configure your quiz settings in the sidebar and click 'Generate New Quiz' to begin!")
        
        # Topic selection
        topic = st.selectbox(
            "Select Topic",
            quiz_gen.available_topics,
            help="Choose the subject for your quiz"
        )
        
        # Quiz parameters
        num_questions = st.slider(
            "Number of Questions",
            min_value=5,
            max_value=15,
            value=5,
            help="Select how many questions you want in your quiz"
        )
        
        difficulty = st.select_slider(
            "Difficulty Level",
            options=["Easy", "Medium", "Hard"],
            value="Medium",
            help="Choose the difficulty level of questions"
        )
        
        grade_level = st.slider(
            "Grade Level",
            min_value=1,
            max_value=10,
            value=5,
            help="Select the target grade level"
        )
        
        generate_button = st.button("Generate Quiz")
    
    # Main content area
    if 'quiz_state' not in st.session_state:
        st.session_state.quiz_state = {
            'questions': [],
            'current_question': 0,
            'score': 0,
            'completed': False
        }
    
    # Generate new quiz
    if generate_button:
        topic_content = quiz_gen.load_topic_content(topic)
        if topic_content:
            questions = []
            for _ in range(num_questions):
                question = quiz_gen.generate_question(topic_content, difficulty)
                if question:
                    questions.append(question)
            
            st.session_state.quiz_state = {
                'questions': questions,
                'current_question': 0,
                'score': 0,
                'completed': False
            }
    
    # Display quiz
    if st.session_state.quiz_state['questions']:
        current = st.session_state.quiz_state['current_question']
        
        # Progress bar
        progress = (current + 1) / len(st.session_state.quiz_state['questions'])
        st.progress(progress)
        
        if not st.session_state.quiz_state['completed']:
            question = st.session_state.quiz_state['questions'][current]
            
            st.subheader(f"Question {current + 1}")
            st.write(question['question'])
            
            # Radio buttons for options
            answer = st.radio(
                "Choose your answer:",
                question['options'],
                key=f"q_{current}"
            )
            
            # Submit button
            if st.button("Submit Answer"):
                if answer == question['correct_answer']:
                    st.success("Correct! 😀")
                    st.session_state.quiz_state['score'] += 1
                else:
                    st.error(f"Incorrect.🙁")
                
                # Move to next question or complete quiz
                if current < len(st.session_state.quiz_state['questions']) - 1:
                    st.session_state.quiz_state['current_question'] += 1
                else:
                    st.session_state.quiz_state['completed'] = True
                st.rerun()
        
        # Show final results
        if st.session_state.quiz_state['completed']:
            score = st.session_state.quiz_state['score']
            total = len(st.session_state.quiz_state['questions'])
            st.success(f"Quiz completed! Your score: {score}/{total}")
            
            # Display all questions and correct answers
            st.subheader("Quiz Review")
            for idx, q in enumerate(st.session_state.quiz_state['questions']):
                with st.expander(f"Question {idx + 1}"):
                    st.write(f"**Q: {q['question']}**")
                    st.write("**Correct Answer:**")
                    st.info(q['correct_answer'])
                    st.write("**All Options:**")
                    for opt in q['options']:
                        if opt == q['correct_answer']:
                            st.success(f"✓ {opt}")
                        else:
                            st.write(f"• {opt}")
            
            if st.button("Try Another Quiz"):
                st.session_state.quiz_state = {
                    'questions': [],
                    'current_question': 0,
                    'score': 0,
                    'completed': False
                }
                st.rerun()

if __name__ == "__main__":
    main()