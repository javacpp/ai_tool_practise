# Dummy Agent Project

This project contains a simple agent that can interact with a large language model to answer questions.

## Setup

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configure the model:**

    Open `dummy_agent.py` and choose which model you want to use.

    *   **For local Ollama:**
        *   Make sure you have Ollama installed and running.
        *   Pull the desired model, for example: `ollama pull qwen3:30b`
        *   Set `MODEL_NAME` to your Ollama model, e.g., `"ollama/qwen3:30b"`.

    *   **For Google Gemini:**
        *   Uncomment the Gemini lines in the script.
        *   Replace `"YOUR_GEMINI_API_KEY_HERE"` with your actual Gemini API key.

3.  **Run the agent:**
    ```bash
    python dummy_agent.py
    ```
