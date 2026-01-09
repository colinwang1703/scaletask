# Math Question Generator Upgrade Plan

I will upgrade the project to support PDF generation, separate answer sheets, and flexible output control.

## 1. Refactor Core Logic (`src/mathx.py`)

*   **Update `form` function**: Now calculates the result and returns both the question string and the answer string.
*   **Update Generators**: Adapt all generator functions to return the structured data from `form`.
*   **Enhance `QuestionList`**:
    *   Add support for storing questions with answers.
    *   Add methods to export formatted strings for:
        *   Questions only (TXT & Markdown)
        *   Answers only (TXT & Markdown)

## 2. Implement Output Control (`main.py`)

*   **CLI Arguments**: Add command-line arguments using `argparse` for flexibility:
    *   `--format`: Choose output formats (pdf, txt, all).
    *   `--content`: Choose content (questions, answers, all).
    *   `--output-dir`: Specify custom output directory.
*   **Output Handling**:
    *   Create a timestamped folder (e.g., `output/20231027_103000/`) to store files.
    *   Generate 4 files:
        1.  `questions.txt`
        2.  `answers.txt`
        3.  `questions.pdf`
        4.  `answers.pdf`
*   **PDF Generation**:
    *   Use `subprocess` to call `pandoc`.
    *   Apply settings: A4
        *   **Font**: "Cascadia Code"
        *   **Margins**: Narrow (using `geometry:margin=1cm`)
        *   **Engine**: Use `xelatex` (required for system fonts).

## 3. Configuration Update

*   While CLI args provide flexibility, I will respect `config.yaml` for default math settings (columns, width, problem counts).

## 4. Execution Steps

1.  Modify `src/mathx.py` to handle answers.
2.  Rewrite `main.py` to handle arguments, file generation, and Pandoc integration.
3.  Verify PDF generation (using `pandoc` with `xelatex`).
4.  Commit changes to Git.