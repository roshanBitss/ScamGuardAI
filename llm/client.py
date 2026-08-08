import time
from google import genai
from config import GEMINI_API_KEY , DEFAULT_MODEL, MAX_RETRIES, RETRY_DELAY
from utils import get_logger

logger = get_logger(__name__)

class LLMClient:
    """Gemini API Client"""
    def __init__(self,model_name= DEFAULT_MODEL, max_retries= MAX_RETRIES, retry_delay= RETRY_DELAY):
        self.model_name = model_name
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def call(self, prompt:str , **kwargs)->str:
        """Send a prompt to Gemini API"""
        for attempt in range(self.max_retries):
            try:
                response = self.client.models.generate_content(
                    model=self.model_name,
                    contents=prompt,
                    **kwargs
                )
                if response and response.text:
                    return response.text
                else:
                    raise Exception("Empty response from Gemini")
            except Exception as e:
                if attempt == self.max_retries:
                    raise Exception(f"Call failed after {self.max_retries + 1} attempts : {e}")
                time.sleep(self.retry_delay * (2 ** attempt))
            