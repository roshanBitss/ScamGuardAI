from llm.client import LLMClient
from typing import Optional
from utils import get_logger

logger = get_logger(__name__)

class LLMExecutor:
    """Executes prompts using LLM Client."""
    def __init__(self,model: Optional[str] = None)-> None:
        """Initialize the LLMExecutor.
        Args:
            model: Optional specific model to use. If none uses default from config.
        """
        self.llm: LLMClient = LLMClient(model) if model else LLMClient()
        logger.info("Initailized LLMExecutor")

    def execute(self,prompt:str)->str:
        logger.info(f"Executing LLM with prompt length: {len(prompt)}")
        try:
            response = self.llm.call(prompt)
            logger.info(f"LLM execution successful,response length: {len(response)}")
            return response
        except Exception as e:
            logger.error(f"Error in LLM execution: {str(e)}")
            raise