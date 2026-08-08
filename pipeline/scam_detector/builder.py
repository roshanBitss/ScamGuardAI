from llm.prompts import generate_prompt
"""Prompt building functions for scan detection."""

def build_prompt(message:str, strategy: str = "react")->str:
    """Build a prompt for the given meassge based on strategy.
    Args:
        message: The input message to create a prompt for 
        strategy: The prompting strategy to use
    Returns:
        A formatted prompt string ready for LLM execution
        """
    if strategy == "react":
        return generate_prompt(message)
    else:
        raise NotImplementedError(f"Strategy {strategy} is not implemented.")
    
