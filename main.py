import yaml
import sys
import os
from src.mathx import generate, GENERATORS

def load_config(path="config.yaml"):
    if not os.path.exists(path):
        print(f"Error: Config file '{path}' not found.")
        return None
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def main():
    config = load_config()
    if config is None:
        return

    settings = config.get("settings", {})
    if not settings:
        print("No settings found in config.yaml.")
        print("Available generators:")
        for key in GENERATORS:
            print(f"  - {key}")
        return

    c = config.get("c", 3)
    t = config.get("t", 25)

    questions = generate(settings, c, t)
    # Shuffle if needed? config doesn't have shuffle option, but maybe it should?
    # The original code didn't call shuffle in generate, but QuestionList has shuffle method.
    # Let's just print for now.
    
    print(questions)

if __name__ == "__main__":
    main()
