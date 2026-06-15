import torch
import time

from transformers import AutoModelForCausalLM, AutoTokenizer

model_name = "mistralai/Mistral-7B-Instruct-v0.3"

prompts = [
    "Explain quantum computing in simple terms.",
    "What are the main causes of climate change?",
    "Write a short poem about the ocean.",
    "What is the difference between RAM and ROM?",
    "Explain how the internet works."
]

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    dtype=torch.float16,
    device_map="auto"
)

model.eval()
results = []

for prompt in prompts:
    torch.cuda.reset_peak_memory_stats()
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    input_length = inputs['input_ids'].shape[1]

    start = time.time()
    with torch.no_grad():
        outputs = model.generate(**inputs, max_new_tokens=128, do_sample=False)
    end = time.time()

    tokens_generated = outputs.shape[1] - input_length
    time_taken = end - start
    tokens_per_sec = tokens_generated / time_taken
    peak_mem_gb = torch.cuda.max_memory_allocated() / 1e9

    results.append({
        "prompt": prompt[:40],
        "tokens_generated": tokens_generated,
        "time_sec": round(time_taken, 2),
        "tokens_per_sec": round(tokens_per_sec, 2),
        "peak_mem_gb": round(peak_mem_gb, 2)
    })

    print(f"✓ {prompt[:40]}")
    print(f"  tokens/sec: {tokens_per_sec:.2f} | time: {time_taken:.2f}s | peak VRAM: {peak_mem_gb:.2f}GB\n")

print("\n=== BASELINE FP16 RESULTS ===")
for r in results:
    print(r)
