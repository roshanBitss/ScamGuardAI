
from pathlib import Path
import sys
from pipeline.scam_detector.detector import ScamDetector
from utils import get_logger

# Add project root to path
project_root = Path(__file__).parent
sys.path.append(str(project_root))

logger = get_logger(__name__)

def main():
    """Test the scam detection system with dynamic message."""
    detector = ScamDetector()
    test_messages = str(input("enter message:"))

    try:
        logger.info("Running scam detection")
        result = detector.detect(test_messages)
    
    except Exception as e:
        logger.error("An error occurred")
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
