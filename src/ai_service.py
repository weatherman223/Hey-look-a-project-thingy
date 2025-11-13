"""AI service for interacting with Claude API."""
import os
from typing import List, Dict, Any
from anthropic import Anthropic


class AIService:
    """Service for generating content using Claude AI."""

    def __init__(self, api_key: str = None):
        """Initialize the AI service."""
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables")

        self.client = Anthropic(api_key=self.api_key)
        self.model = "claude-sonnet-4-20250514"

    def create_message_content(self, processed_inputs: List[Dict]) -> List[Dict[str, Any]]:
        """Convert processed inputs into Claude API message content format."""
        content = []

        for input_data in processed_inputs:
            if input_data["type"] == "text":
                content.append({
                    "type": "text",
                    "text": input_data["content"]
                })
            elif input_data["type"] == "pdf":
                # PDFs are processed as text
                content.append({
                    "type": "text",
                    "text": f"Content from PDF ({input_data.get('source', 'unknown')}):\n\n{input_data['content']}"
                })
            elif input_data["type"] == "image":
                content.append({
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": input_data["media_type"],
                        "data": input_data["content"]
                    }
                })

        return content

    def generate_response(self, system_prompt: str, user_content: List[Dict[str, Any]], max_tokens: int = 4096) -> str:
        """Generate a response from Claude."""
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                system=system_prompt,
                messages=[{
                    "role": "user",
                    "content": user_content
                }]
            )

            return message.content[0].text
        except Exception as e:
            raise RuntimeError(f"Error generating AI response: {str(e)}")
