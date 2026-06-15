from fastapi import FastAPI
from pydantic import BaseModel
from llama_cpp import Llama
import time 

app = FastAPI()

class GenerateRequest(BaseModel):
    prompt: str
    max_tokens: int = 128

class GenerateResponse(BaseModel):
    response: str
    tokens_generated: int
    tokens_per_sec: float

llm = Llama(
    model_path="mistral-7b-Q4_K_M.gguf",
    n_gpu_layers=-1,
    n_ctx=512,
    verbose=False
)

@app.post("/generate", response_model=GenerateResponse)
def generate(request: GenerateRequest):
    start = time.time()
    output = llm(request.prompt, max_tokens=request.max_tokens, echo=False)
    end = time.time()
    tokens = output['usage']['completion_tokens']
    time_taken = end - start
    return GenerateResponse(
        response=output['choices'][0]['text'],
        tokens_generated=tokens,
        tokens_per_sec=round(tokens / time_taken, 2)
    )

@app.get("/health")
def health():
    return {"status": "ok"}
