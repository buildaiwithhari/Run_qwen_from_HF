from pathlib import Path
from huggingface_hub import snapshot_download
from transformers import pipeline

MODEL_DIR = Path(__file__).parent / "Model"
MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"

if not (MODEL_DIR / "config.json").exists():
    snapshot_download(MODEL_ID, local_dir=MODEL_DIR)

pipe = pipeline(
    "text-generation",
    model=str(MODEL_DIR),
    tokenizer=str(MODEL_DIR)
)

SYSTEM_PROMPT = "You are a helpful assistant. Keep answers short and clear."

while True:
    q = input("You: ")

    if q.lower() in ("exit", "quit"):
        break

    msgs = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": q},
    ]

    out = pipe(msgs, max_new_tokens=256)

    print("Qwen:", out[0]["generated_text"][-1]["content"])