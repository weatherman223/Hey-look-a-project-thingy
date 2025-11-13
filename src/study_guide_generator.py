"""Study guide generator with interactive problems and explanations."""
from typing import List, Dict, Any
from .ai_service import AIService


class StudyGuideGenerator:
    """Generate comprehensive study guides from content."""

    def __init__(self, ai_service: AIService):
        """Initialize with AI service."""
        self.ai_service = ai_service

    def generate_study_guide(self, processed_inputs: List[Dict], user_request: str = "") -> str:
        """Generate a comprehensive study guide from the provided content."""

        system_prompt = """You are an expert educational content creator. Your task is to create comprehensive,
well-structured study guides that help students learn effectively.

For the content provided, create a detailed study guide that includes:
1. A clear overview/summary of the main topics
2. Key concepts and definitions
3. Detailed explanations of important ideas
4. Interactive practice problems with step-by-step solutions
5. Real-world examples and applications
6. Memory aids and mnemonics where helpful
7. Review questions at the end of each section

Format the output in clean, readable markdown with:
- Clear headings and subheadings
- Bullet points and numbered lists
- Code blocks for technical content
- Emphasis on important terms
- Well-organized sections

Make the content engaging and easy to understand. Include practice problems that progressively
increase in difficulty, and provide detailed explanations for each solution."""

        # Build the user message content
        content = self.ai_service.create_message_content(processed_inputs)

        # Add user request if provided
        if user_request:
            content.insert(0, {
                "type": "text",
                "text": f"User's specific request: {user_request}\n\n"
            })

        content.append({
            "type": "text",
            "text": "\n\nPlease create a comprehensive study guide from this content."
        })

        # Generate the study guide
        study_guide = self.ai_service.generate_response(
            system_prompt=system_prompt,
            user_content=content,
            max_tokens=8000
        )

        return study_guide

    def generate_topic_deep_dive(self, processed_inputs: List[Dict], topic: str) -> str:
        """Generate an in-depth explanation of a specific topic."""

        system_prompt = """You are an expert educator specializing in creating detailed explanations.
Create a deep-dive explanation of the requested topic that includes:
1. Fundamental concepts and prerequisites
2. Detailed explanation with multiple examples
3. Common misconceptions and pitfalls
4. Practice problems with complete solutions
5. Advanced considerations and extensions
6. Resources for further learning"""

        content = self.ai_service.create_message_content(processed_inputs)

        content.append({
            "type": "text",
            "text": f"\n\nCreate a comprehensive deep-dive explanation of: {topic}"
        })

        deep_dive = self.ai_service.generate_response(
            system_prompt=system_prompt,
            user_content=content,
            max_tokens=6000
        )

        return deep_dive
