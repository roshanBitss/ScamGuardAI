""""""
import pathlib
from random import paretovariate
import os
from pathlib import Path 
from dotenv import load_dotenv

#Get project root directory
project_root = pathlib.Path(__file__).parent

# Load .env file from project root
load_dotenv(project_root / ".env")

#GEMINI API KEY
GEMINI_API_KEY = os.getenv("google_api_key")

#Default model
DEFAULT_MODEL = "gemini-2.5-flash"

#Retry Configuration
MAX_RETRIES = 3
RETRY_DELAY = 2 

#Dataset Configuration
DEFAULT_DATASET = project_root / "scam_detection_dataset.csv"
LOGS_DIR = project_root / "logs"

#Text column names to look in datasets
TEXT_COLUMNS = {"text", "message_text", "message"}
LOGS_DIR = "label"

#Path
OUTPUT_DIR = project_root / "outputs"
LOGS_DIR = project_root / "logs"

#Create output directories if they dont exist
OUTPUT_DIR.mkdir(exist_ok = True)
LOGS_DIR.mkdir(exist_ok=True)

def get_dataset_path(filename: str)-> Path:
    """ Find dataset file in a project directory.
    Args:
        filename: Name of the dataset file
    Returns:
        Path to the dataset file
    Raises:
        FileNotFoundError: If file not found 
    
    """
    # Try direct path first
    if Path(filename).exists():
        return Path(filename)

    # Try project root
    project_path = project_root / filename
    if project_path.exists():
        return project_path

    raise FileNotFoundError(f"Dataset {filename} not found in {project_root}")
