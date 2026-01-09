import argparse
import os
import sys
import yaml
import subprocess
from datetime import datetime
from src.mathx import generate, GENERATORS


def load_config(path="config.yaml"):
    if not os.path.exists(path):
        print(f"Error: Config file '{path}' not found.")
        return None
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def parse_arguments():
    parser = argparse.ArgumentParser(description="Math Question Generator")
    parser.add_argument("--format", choices=["pdf", "txt", "all"], default="all", help="Output format (pdf, txt, or all)")
    parser.add_argument("--content", choices=["questions", "answers", "all"], default="all", help="Content to generate (questions, answers, or all)")
    parser.add_argument("--output-dir", default="output", help="Base output directory")
    return parser.parse_args()


def generate_pdf(text_content, output_path):
    """
    Generates a PDF from text content using pandoc.
    """
    cmd = [
        "pandoc",
        "-V", "geometry:margin=1cm",
        "-V", "mainfont=Cascadia Code",
        "--pdf-engine=xelatex",
        "-o", output_path
    ]
    
    try:
        # Pass text content via stdin
        process = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        stdout, stderr = process.communicate(input=text_content.encode('utf-8'))
        
        if process.returncode != 0:
            print(f"Error generating PDF {output_path}:")
            print(stderr.decode('utf-8'))
        else:
            print(f"Generated PDF: {output_path}")
    except FileNotFoundError:
        print("Error: pandoc command not found. Please ensure pandoc is installed and in your PATH.")
    except Exception as e:
        print(f"An error occurred while generating PDF: {e}")


def main():
    args = parse_arguments()
    config = load_config()
    if config is None:
        return

    settings = config.get("settings", {})
    if not settings:
        print("No settings found in config.yaml.")
        return

    c = config.get("c", 3)
    t = config.get("t", 25)

    print("Generating questions...")
    questions_list = generate(settings, c, t)
    
    # Shuffle is optional, but not requested in plan. 
    # questions_list.shuffle() 

    # Prepare output directory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = os.path.join(args.output_dir, timestamp)
    os.makedirs(output_dir, exist_ok=True)
    print(f"Output directory: {output_dir}")

    # Determine what to generate
    do_txt = args.format in ["txt", "all"]
    do_pdf = args.format in ["pdf", "all"]
    
    do_questions = args.content in ["questions", "all"]
    do_answers = args.content in ["answers", "all"]

    # Get content strings
    q_str = questions_list.get_questions_str() if do_questions else ""
    a_str = questions_list.get_answers_str() if do_answers else ""

    # Generate Questions
    if do_questions:
        if do_txt:
            txt_path = os.path.join(output_dir, "questions.txt")
            with open(txt_path, "w", encoding="utf-8") as f:
                f.write(q_str)
            print(f"Generated TXT: {txt_path}")
        
        if do_pdf:
            pdf_path = os.path.join(output_dir, "questions.pdf")
            # Wrap in pre tag or verbatim block for markdown? 
            # Pandoc dealing with plain text input usually preserves newlines if we use specific options, 
            # but default markdown treats single newlines as spaces.
            # However, if we pass it as raw text, we might want to wrap it in a code block 
            # or use line blocks.
            # Actually, standard text file to PDF with pandoc usually works best if we treat it as markdown 
            # and wrap the content in a code block, OR use line blocks.
            # Let's wrap it in a code block ``` ``` to preserve formatting (fixed width font is important for alignment).
            
            # Wait, user specified "Cascadia Code" as mainfont.
            # If I use code block, pandoc uses 'monofont'.
            # If I use line blocks (start lines with | ), it uses main font.
            # Or I can just set monofont to Cascadia Code as well.
            
            # Simple approach: Wrap in ```text ... ```
            pdf_content = f"```text\n{q_str}\n```"
            generate_pdf(pdf_content, pdf_path)

    # Generate Answers
    if do_answers:
        if do_txt:
            txt_path = os.path.join(output_dir, "answers.txt")
            with open(txt_path, "w", encoding="utf-8") as f:
                f.write(a_str)
            print(f"Generated TXT: {txt_path}")
        
        if do_pdf:
            pdf_path = os.path.join(output_dir, "answers.pdf")
            pdf_content = f"```text\n{a_str}\n```"
            generate_pdf(pdf_content, pdf_path)


if __name__ == "__main__":
    main()
