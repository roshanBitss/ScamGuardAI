from pathlib import Path
from utils import load_file

PROMPTS_DIR = Path(__file__).parent / "prompts"

def load_prompts(filename : str) -> str:
    """ Load a prompt template from file. """
    return load_file(PROMPTS_DIR/filename)

PROMPT = load_prompts("react.md") 

def generate_prompt(user_input : str) -> str:
    template = PROMPT
    return f"{template} \n\n User Message:\n{user_input.strip()}"
    