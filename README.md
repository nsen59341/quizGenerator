# Quiz Generator

An interactive quiz generator built with Streamlit that creates multiple-choice quizzes based on various topics.

## Features

- Topic selection from available lesson content
- Customizable number of questions (5-15)
- Three difficulty levels (Easy/Medium/Hard)
- Grade level selection (1-10)
- Interactive quiz interface with immediate feedback
- Progress tracking
- Final score display
- Option to retry with new questions

## Setup Instructions

1. Ensure you have Python 3.8 or higher installed
2. Clone this repository
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Run the application:
   ```
   streamlit run src/app.py
   ```

## Project Structure

```
QuizGenerator/
├── src/
│   └── app.py          # Main application code
├── lessons/            # Lesson content in JSON format
├── requirements.txt    # Project dependencies
└── README.md          # Project documentation
```

## Usage

1. Select a topic from the available options
2. Choose the number of questions (5-15)
3. Set the difficulty level (Easy/Medium/Hard)
4. Select the target grade level (1-10)
5. Click "Generate Quiz" to start
6. Answer questions and receive immediate feedback
7. View your final score and try another quiz if desired

## Example Topics

- Indian History
- Geometry
- Basic Chemistry
- World Geography

## Dependencies

- streamlit>=1.24.0
- pandas>=2.0.0
- numpy>=1.24.0