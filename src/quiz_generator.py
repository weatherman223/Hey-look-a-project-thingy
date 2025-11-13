"""Quiz and practice exercise generator with answer checking."""
import json
from typing import List, Dict, Any
from .ai_service import AIService


class QuizGenerator:
    """Generate quizzes and practice exercises with interactive checking."""

    def __init__(self, ai_service: AIService):
        """Initialize with AI service."""
        self.ai_service = ai_service

    def generate_quiz(self, processed_inputs: List[Dict], num_questions: int = 10,
                     difficulty: str = "mixed", user_request: str = "") -> str:
        """Generate a quiz with multiple types of questions."""

        system_prompt = f"""You are an expert at creating educational assessments. Create a quiz
based on the provided content with the following specifications:

- Number of questions: {num_questions}
- Difficulty level: {difficulty} (easy, medium, hard, or mixed)
- Include a variety of question types:
  * Multiple choice
  * True/False
  * Short answer
  * Problem-solving questions
  * Application questions

Format the quiz in markdown with the following structure:
# Quiz: [Topic Name]

## Question 1
[Question text]

**Type:** [Multiple Choice/True-False/Short Answer/Problem]

**Options:** (if applicable)
A) [option]
B) [option]
C) [option]
D) [option]

---
**Answer:** [Correct answer]
**Explanation:** [Detailed explanation of why this is correct and why other options are wrong]
**Key Concepts:** [List relevant concepts]
---

Make questions challenging but fair. Include detailed explanations for every answer that:
1. Explain why the correct answer is correct
2. Explain common mistakes and misconceptions
3. Reference relevant concepts from the study material
4. Provide step-by-step solutions for problem-solving questions"""

        content = self.ai_service.create_message_content(processed_inputs)

        if user_request:
            content.insert(0, {
                "type": "text",
                "text": f"User's specific request: {user_request}\n\n"
            })

        content.append({
            "type": "text",
            "text": f"\n\nCreate a quiz based on this content."
        })

        quiz = self.ai_service.generate_response(
            system_prompt=system_prompt,
            user_content=content,
            max_tokens=8000
        )

        return quiz

    def generate_practice_problems(self, processed_inputs: List[Dict],
                                   num_problems: int = 5, difficulty: str = "progressive") -> str:
        """Generate practice problems with step-by-step solutions."""

        system_prompt = f"""You are an expert at creating practice problems for learning.
Create {num_problems} practice problems based on the provided content.

Difficulty: {difficulty}
- If "progressive", start easy and gradually increase difficulty
- If "easy", "medium", or "hard", maintain that level throughout

For each problem, provide:
1. **Problem Statement:** Clear description of what needs to be solved
2. **Difficulty:** [Easy/Medium/Hard]
3. **Hints:** 2-3 progressive hints that guide without giving away the answer
4. **Step-by-Step Solution:**
   - Break down the solution into clear steps
   - Explain the reasoning at each step
   - Show all work and calculations
5. **Key Takeaways:** What concepts/skills this problem reinforces
6. **Common Mistakes:** What students often get wrong and why
7. **Extensions:** Optional harder variations or related problems

Format in clean markdown with clear separations between problems."""

        content = self.ai_service.create_message_content(processed_inputs)

        content.append({
            "type": "text",
            "text": "\n\nCreate practice problems based on this content."
        })

        problems = self.ai_service.generate_response(
            system_prompt=system_prompt,
            user_content=content,
            max_tokens=8000
        )

        return problems

    def check_answer(self, question: str, user_answer: str, correct_answer: str,
                     processed_inputs: List[Dict]) -> str:
        """Check a user's answer and provide detailed feedback."""

        system_prompt = """You are a patient tutor helping a student understand their work.
Analyze the student's answer and provide constructive feedback.

Your response should include:
1. **Correctness:** Is the answer correct, partially correct, or incorrect?
2. **Feedback:** Specific feedback on what they got right and what needs improvement
3. **Explanation:** Clear explanation of the correct approach
4. **Common Misconceptions:** If wrong, what misconception likely led to this answer?
5. **Next Steps:** Suggestions for how to improve understanding

Be encouraging and educational. If the answer is wrong, help them understand why
without making them feel bad. Focus on learning."""

        content = self.ai_service.create_message_content(processed_inputs)

        content.append({
            "type": "text",
            "text": f"""
Question: {question}

Correct Answer: {correct_answer}

Student's Answer: {user_answer}

Please provide detailed feedback on the student's answer."""
        })

        feedback = self.ai_service.generate_response(
            system_prompt=system_prompt,
            user_content=content,
            max_tokens=2000
        )

        return feedback
