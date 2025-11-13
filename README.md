# AI Study Guide Generator

An intelligent study guide generator that uses AI to create comprehensive study materials, quizzes, and practice exercises from text, PDFs, and images.

## Features

- **Multi-format Input Support**
  - Plain text input
  - PDF documents
  - Images (PNG, JPEG, GIF, WebP)
  - Multiple files at once

- **Study Guide Generation**
  - Comprehensive topic summaries
  - Key concepts and definitions
  - Interactive practice problems
  - Step-by-step solutions
  - Real-world examples
  - Memory aids and mnemonics

- **Quiz Creation**
  - Multiple choice questions
  - True/False questions
  - Short answer questions
  - Problem-solving exercises
  - Detailed explanations for each answer
  - Customizable difficulty levels

- **Practice Problems**
  - Progressive difficulty levels
  - Step-by-step solutions
  - Hints and guidance
  - Common mistakes highlighted
  - Key takeaways for each problem

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd Hey-look-a-project-thingy
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your API key:
```bash
cp .env.example .env
# Edit .env and add your Anthropic API key
```

Get your API key from: https://console.anthropic.com/

## Usage

### Interactive Mode

The easiest way to get started:

```bash
python -m src.main
```

This will launch an interactive menu where you can:
1. Choose what to create (study guide, quiz, or practice problems)
2. Provide input (text, files, or both)
3. Customize the output
4. View and save results

### Command Line Mode

#### Generate a Study Guide

```bash
# From a PDF
python -m src.main --mode study --input lecture_notes.pdf

# From multiple sources
python -m src.main --mode study --input textbook.pdf diagram.png --text "Focus on chapter 3"

# With specific requirements
python -m src.main --mode study --input notes.pdf --request "Focus on equations and formulas"
```

#### Generate a Quiz

```bash
# Basic quiz
python -m src.main --mode quiz --input chapter1.pdf --num 15

# With difficulty level
python -m src.main --mode quiz --input notes.pdf --num 20 --difficulty hard

# Custom output file
python -m src.main --mode quiz --input material.pdf --output my_quiz.md
```

#### Generate Practice Problems

```bash
# Progressive difficulty (easy to hard)
python -m src.main --mode practice --input textbook.pdf --num 10 --difficulty progressive

# Fixed difficulty
python -m src.main --mode practice --input notes.pdf --num 5 --difficulty medium
```

## Examples

### Example 1: Study Guide from Lecture Notes

```bash
python -m src.main --mode study --input "lecture_week1.pdf" --request "Include practice problems for each concept"
```

**Output:** A comprehensive study guide with:
- Topic overview
- Key concepts
- Detailed explanations
- Practice problems with solutions
- Review questions

### Example 2: Quiz from Multiple Sources

```bash
python -m src.main --mode quiz --input "textbook_ch3.pdf" "lecture_slides.pdf" "notes.png" --num 15 --difficulty mixed
```

**Output:** A 15-question quiz with mixed difficulty covering all input materials.

### Example 3: Interactive Study Session

```bash
python -m src.main
```

Then follow the prompts to:
1. Select "Study Guide"
2. Enter: "Explain photosynthesis and cellular respiration"
3. Add files if you have them
4. Review the generated study guide
5. Optionally create a quiz from the same material

## Project Structure

```
Hey-look-a-project-thingy/
├── src/
│   ├── __init__.py
│   ├── main.py                    # CLI interface
│   ├── content_processor.py       # Handle PDFs, images, text
│   ├── ai_service.py              # Claude API integration
│   ├── study_guide_generator.py   # Study guide creation
│   └── quiz_generator.py          # Quiz and practice problems
├── output/                         # Generated files (created automatically)
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Features in Detail

### Content Processing

The app intelligently processes different input types:

- **PDFs**: Extracts text from all pages
- **Images**: Processes and optimizes for AI analysis (supports handwritten notes, diagrams, screenshots)
- **Text**: Direct input or from `.txt`/`.md` files

### Study Guide Features

- **Structured Learning**: Organized sections with clear progression
- **Interactive Elements**: Practice problems with step-by-step solutions
- **Visual Learning**: Formatted with markdown for clarity
- **Comprehensive Coverage**: Key concepts, examples, and review questions

### Quiz Features

- **Variety**: Multiple question types (MC, T/F, short answer, problems)
- **Detailed Feedback**: Every answer includes explanation
- **Customizable**: Adjust number of questions and difficulty
- **Educational**: Explanations teach concepts, not just correctness

### Practice Problems

- **Progressive Learning**: Start easy, build to complex
- **Guided Practice**: Hints available without giving away answers
- **Complete Solutions**: Step-by-step with reasoning
- **Learn from Mistakes**: Common errors highlighted and explained

## Tips for Best Results

1. **Combine Multiple Sources**: Use PDFs + images + text for comprehensive coverage
2. **Be Specific**: Add requirements like "focus on equations" or "include real-world examples"
3. **Use Progressive Difficulty**: For practice problems, start with progressive to build confidence
4. **Review Study Guide First**: Generate a study guide before quizzes to understand the material
5. **Save Your Work**: All output is automatically saved to the `output/` directory

## Requirements

- Python 3.8+
- Anthropic API key
- Dependencies listed in `requirements.txt`

## Troubleshooting

**Issue**: "ANTHROPIC_API_KEY not found"
- Solution: Create a `.env` file with your API key or set the environment variable

**Issue**: "Error processing PDF"
- Solution: Ensure the PDF is not encrypted and is readable

**Issue**: "Error processing image"
- Solution: Supported formats are PNG, JPEG, GIF, WebP. Check file is not corrupted.

## API Costs

This app uses Claude AI (Sonnet 4). Typical costs:
- Study guide: ~$0.10-0.30 per generation
- Quiz: ~$0.15-0.40 per generation
- Practice problems: ~$0.15-0.35 per generation

Costs vary based on input size and output length.

## Contributing

Feel free to open issues or submit pull requests for:
- Bug fixes
- New features
- Documentation improvements
- Examples and templates

## License

MIT License - feel free to use and modify as needed.

## Acknowledgments

Built with:
- [Anthropic Claude](https://anthropic.com) - AI generation
- [PyPDF2](https://pypdf2.readthedocs.io/) - PDF processing
- [Pillow](https://python-pillow.org/) - Image processing
- [Rich](https://rich.readthedocs.io/) - Beautiful terminal output
