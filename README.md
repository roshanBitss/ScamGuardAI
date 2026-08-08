# 🛡️ ScamGuard AI

ScamGuard AI is an advanced, AI-powered system designed to analyze and detect fraudulent and scam messages. By leveraging **Gemini 2.5 Flash** (via the new `google-genai` SDK) and a structured **ReAct (Reasoning and Acting)** prompting strategy, ScamGuard AI identifies red flags, classifies message safety, and explains its reasoning in real-time.

The project features both a **Command Line Interface (CLI)** for raw pipeline execution/model evaluation, and an interactive **Streamlit Dashboard** for single message classification and bulk dataset evaluations.

---

## ✨ Features

*   **🔍 Single Message Analysis**: Classifies any suspicious text message as `Scam`, `Not Scam`, or `Uncertain` with detailed reasoning, detected intent, and specific risk factors.
*   **📊 Dataset Evaluation**: Upload or evaluate labeled datasets (CSV format) to calculate overall accuracy and evaluate model performance at scale.
*   **🤖 ReAct Prompting Strategy**: Employs reasoning loops to systematically analyze semantic contexts and detect psychological triggers (urgency, authority, greed, etc.).
*   **⚡ Gemini API & Robust Architecture**: Built with automated exponential-backoff retries, JSON output extraction/validation, and structured logging.

---

## 📂 Project Architecture

```
ScamGuardAI/
├── config.py                  # Project-wide settings (API keys, models, file paths)
├── evaluate.py                # Dataset metrics evaluation CLI script
├── main.py                    # Simple CLI application entry point
├── utils.py                   # Helper functions (logging, JSON extraction, file loading)
├── pyproject.toml / requirements.txt # Project dependency configurations
│
├── llm/                       # LLM Client and Core Prompt Logic
│   ├── client.py              # Google GenAI wrapper with retry logic
│   ├── parser.py              # Pydantic schemas for LLM output structure
│   ├── validator.py           # Output validation utility
│   ├── prompts.py             # Utility to load and format prompt templates
│   └── prompts/               # Prompt templates (react.md, fewshort.md, etc.)
│
├── pipeline/                  # Scam Detection Pipeline Orchestrator
│   └── scam_detector/
│       ├── builder.py         # Prompt composer based on strategy
│       ├── detector.py        # Core ScamDetector orchestrator (supports batching)
│       ├── executor.py        # Pipeline executor calling LLMClient
│       └── parser.py          # Output parser to clean and structure responses
│
└── streamlit/
    └── app.py                 # Streamlit UI dashboard
```

---

## 🚀 Getting Started

### 📋 Prerequisites
*   Python **3.11** or higher.
*   A **Google Gemini API Key** (from Google AI Studio).

### 🔧 Installation

1.  **Clone the workspace** and navigate to the directory:
    ```bash
    cd ScamGuardAI
    ```

2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv .venv
    # On Windows (PowerShell)
    .venv\Scripts\Activate.ps1
    # On macOS/Linux
    source .venv/bin/activate
    ```

3.  **Install dependencies**:
    Using `pip`:
    ```bash
    pip install -r requirements.txt
    ```
    Or using `uv` (recommended):
    ```bash
    uv pip install -r requirements.txt
    # or
    uv sync
    ```

4.  **Set up environment variables**:
    Create a `.env` file in the root directory:
    ```env
    google_api_key=your_actual_gemini_api_key_here
    ```

---

## 💻 Usage

### 🖥️ Run the Streamlit Dashboard
The web application provides an intuitive graphical interface for analyzing text and running model performance evaluations.

```bash
streamlit run streamlit/app.py
```
*Once launched, access the dashboard at `http://localhost:8501`.*

*   **Tab 1 (Single Message)**: Enter a SMS/Email message and click **Analyze Message** to see predictions, intent, risk factors, and AI reasoning.
*   **Tab 2 (Dataset Evaluation)**: Drag and drop a labeled CSV dataset (must contain `text` or `message_text` and `label` columns) to compute overall accuracy, correct vs incorrect predictions, and detailed evaluation summaries.

---

### 📊 Run Command Line Evaluation
Evaluate model performance directly from the command line using `evaluate.py`.

```bash
python evaluate.py --dataset scam_detection_dataset.csv --limit 50 --batch_size 10 --verbose
```

#### CLI Parameters:
*   `--dataset`: Path to the CSV file (contains labeled data).
*   `--limit`: Maximum number of messages to evaluate (useful for rapid testing).
*   `--batch_size`: Batch size for querying the LLM.
*   `--verbose`: If flag is present, displays individual predictions (Actual vs. Predicted) in real-time.

---

### 🧪 Simple CLI Entry Point
Run a simple input-prompt detection test:

```bash
python main.py
```
You will be prompted to enter a message, and the system will output the classification log via terminal.

---

## ⚙️ Configuration
All configurations can be customized in [config.py](file:///d:/ScamGaurdAI/config.py):
*   `DEFAULT_MODEL`: The model identifier used (defaults to `"gemini-2.5-flash"`).
*   `MAX_RETRIES` & `RETRY_DELAY`: Configure API request resilience.
