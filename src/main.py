#!/usr/bin/env python3
"""Main CLI interface for AI Study Guide Generator."""
import os
import sys
import argparse
from pathlib import Path
from typing import List
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import Prompt, Confirm

from .content_processor import ContentProcessor
from .ai_service import AIService
from .study_guide_generator import StudyGuideGenerator
from .quiz_generator import QuizGenerator

# Load environment variables
load_dotenv()

console = Console()


class StudyGuideApp:
    """Main application for generating study materials."""

    def __init__(self):
        """Initialize the application."""
        try:
            self.ai_service = AIService()
            self.content_processor = ContentProcessor()
            self.study_guide_gen = StudyGuideGenerator(self.ai_service)
            self.quiz_gen = QuizGenerator(self.ai_service)
        except ValueError as e:
            console.print(f"[red]Error: {e}[/red]")
            console.print("\n[yellow]Please set your ANTHROPIC_API_KEY in a .env file or environment variable.[/yellow]")
            sys.exit(1)

    def process_inputs(self, inputs: List[str], text_input: str = None) -> List:
        """Process all input files and text."""
        processed = []

        # Process text input if provided
        if text_input:
            console.print("[cyan]Processing text input...[/cyan]")
            processed.append(self.content_processor.process_text(text_input))

        # Process files
        for input_path in inputs:
            try:
                console.print(f"[cyan]Processing: {input_path}[/cyan]")
                result = self.content_processor.process_file(input_path)
                processed.append(result)
                console.print(f"[green]✓ Processed {input_path}[/green]")
            except Exception as e:
                console.print(f"[red]✗ Error processing {input_path}: {e}[/red]")

        return processed

    def save_output(self, content: str, filename: str):
        """Save output to a file."""
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)

        output_path = output_dir / filename
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

        console.print(f"\n[green]✓ Saved to: {output_path}[/green]")
        return output_path

    def display_content(self, content: str, title: str = "Output"):
        """Display content with rich formatting."""
        console.print(Panel(Markdown(content), title=title, border_style="cyan"))

    def generate_study_guide(self, inputs: List[str], text_input: str, user_request: str, output_file: str):
        """Generate a study guide."""
        console.print("\n[bold cyan]🎓 Generating Study Guide...[/bold cyan]\n")

        processed = self.process_inputs(inputs, text_input)

        if not processed:
            console.print("[red]No content to process![/red]")
            return

        study_guide = self.study_guide_gen.generate_study_guide(processed, user_request)

        self.display_content(study_guide, "Study Guide")

        # Save to file
        if output_file:
            self.save_output(study_guide, output_file)
        else:
            self.save_output(study_guide, "study_guide.md")

    def generate_quiz(self, inputs: List[str], text_input: str, num_questions: int,
                     difficulty: str, user_request: str, output_file: str):
        """Generate a quiz."""
        console.print("\n[bold cyan]📝 Generating Quiz...[/bold cyan]\n")

        processed = self.process_inputs(inputs, text_input)

        if not processed:
            console.print("[red]No content to process![/red]")
            return

        quiz = self.quiz_gen.generate_quiz(processed, num_questions, difficulty, user_request)

        self.display_content(quiz, "Quiz")

        # Save to file
        if output_file:
            self.save_output(quiz, output_file)
        else:
            self.save_output(quiz, "quiz.md")

    def generate_practice(self, inputs: List[str], text_input: str, num_problems: int,
                         difficulty: str, output_file: str):
        """Generate practice problems."""
        console.print("\n[bold cyan]💪 Generating Practice Problems...[/bold cyan]\n")

        processed = self.process_inputs(inputs, text_input)

        if not processed:
            console.print("[red]No content to process![/red]")
            return

        problems = self.quiz_gen.generate_practice_problems(processed, num_problems, difficulty)

        self.display_content(problems, "Practice Problems")

        # Save to file
        if output_file:
            self.save_output(problems, output_file)
        else:
            self.save_output(problems, "practice_problems.md")

    def interactive_mode(self):
        """Run in interactive mode."""
        console.print(Panel.fit(
            "[bold cyan]AI Study Guide Generator[/bold cyan]\n"
            "Create study materials from text, PDFs, and images",
            border_style="cyan"
        ))

        while True:
            console.print("\n[bold]What would you like to create?[/bold]")
            console.print("1. Study Guide")
            console.print("2. Quiz")
            console.print("3. Practice Problems")
            console.print("4. Exit")

            choice = Prompt.ask("Choose an option", choices=["1", "2", "3", "4"])

            if choice == "4":
                console.print("[cyan]Goodbye![/cyan]")
                break

            # Get input sources
            console.print("\n[bold]Input Sources:[/bold]")
            text_input = Prompt.ask("Enter text directly (or press Enter to skip)", default="")

            files_input = Prompt.ask("Enter file paths (comma-separated, or press Enter to skip)", default="")
            files = [f.strip() for f in files_input.split(",") if f.strip()]

            if not text_input and not files:
                console.print("[yellow]No input provided![/yellow]")
                continue

            user_request = Prompt.ask("Any specific requirements? (or press Enter to skip)", default="")

            if choice == "1":
                self.generate_study_guide(files, text_input, user_request, "study_guide.md")
            elif choice == "2":
                num_q = int(Prompt.ask("Number of questions", default="10"))
                diff = Prompt.ask("Difficulty", choices=["easy", "medium", "hard", "mixed"], default="mixed")
                self.generate_quiz(files, text_input, num_q, diff, user_request, "quiz.md")
            elif choice == "3":
                num_p = int(Prompt.ask("Number of problems", default="5"))
                diff = Prompt.ask("Difficulty", choices=["easy", "medium", "hard", "progressive"], default="progressive")
                self.generate_practice(files, text_input, num_p, diff, "practice_problems.md")

            if Confirm.ask("\n[cyan]Create something else?[/cyan]"):
                continue
            else:
                break


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="AI Study Guide Generator - Create study materials from any content",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode
  python -m src.main

  # Generate study guide from PDF
  python -m src.main --mode study --input lecture.pdf

  # Generate quiz from multiple sources
  python -m src.main --mode quiz --input notes.pdf image.png --text "Additional context"

  # Generate practice problems
  python -m src.main --mode practice --input textbook.pdf --num 10
        """
    )

    parser.add_argument('--mode', choices=['study', 'quiz', 'practice', 'interactive'],
                       default='interactive', help='Generation mode')
    parser.add_argument('--input', nargs='+', help='Input files (PDFs, images, text files)')
    parser.add_argument('--text', help='Direct text input')
    parser.add_argument('--request', help='Specific requirements or focus areas', default='')
    parser.add_argument('--output', help='Output filename')
    parser.add_argument('--num', type=int, help='Number of questions/problems', default=10)
    parser.add_argument('--difficulty', choices=['easy', 'medium', 'hard', 'mixed', 'progressive'],
                       default='mixed', help='Difficulty level')

    args = parser.parse_args()

    app = StudyGuideApp()

    if args.mode == 'interactive' or (not args.input and not args.text):
        app.interactive_mode()
    elif args.mode == 'study':
        app.generate_study_guide(args.input or [], args.text, args.request, args.output)
    elif args.mode == 'quiz':
        app.generate_quiz(args.input or [], args.text, args.num, args.difficulty,
                         args.request, args.output)
    elif args.mode == 'practice':
        app.generate_practice(args.input or [], args.text, args.num, args.difficulty, args.output)


if __name__ == "__main__":
    main()
