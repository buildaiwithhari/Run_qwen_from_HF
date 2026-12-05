# Local Qwen2.5 Chat with Hugging Face

A minimal Python CLI chat setup for running [`Qwen/Qwen2.5-0.5B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) locally using Hugging Face `transformers` and `huggingface_hub`.

## Project Structure

- `llm.py` — Interactive chat loop using `AutoTokenizer` and `AutoModelForCausalLM` directly.
- `llm_with_pipeline.py` — Interactive chat loop using the `transformers.pipeline("text-generation")` API.
- `requirements.txt` — Python dependencies (`torch`, `transformers`, `huggingface_hub`).
- `Model/` — Local directory where the model weights and tokenizer files are downloaded on first run (ignored by git).

## Setup

1. Create and activate a virtual environment:

   **Windows (PowerShell):**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run either script from the project root:

```bash
python llm.py
```

or

```bash
python llm_with_pipeline.py
```

On the first run, if `Model/config.json` does not exist, `snapshot_download` automatically downloads `Qwen/Qwen2.5-0.5B-Instruct` into `Model/`. Subsequent runs load the model from `Model/` locally.

Type your prompt at `You: ` and enter `exit` or `quit` to stop.
