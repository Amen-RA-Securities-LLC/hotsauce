# Inference Examples

This directory contains examples for running Hotsauce HS.1 inference on different platforms.

## Quick Start

### Hugging Face Transformers

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

model_id = "amenra-securities/hotsauce"

tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    torch_dtype=torch.bfloat16,
    device_map="auto"
)

messages = [
    {"role": "system", "content": "You are Hotsauce, a security AI assistant for authorized penetration testing and security research."},
    {"role": "user", "content": "How do I test for SQL injection in a login form?"}
]

input_ids = tokenizer.apply_chat_template(messages, return_tensors="pt").to(model.device)
outputs = model.generate(input_ids, max_new_tokens=1024, temperature=0.7)
response = tokenizer.decode(outputs[0], skip_special_tokens=True)
print(response)
```

### Ollama

```bash
# Pull the model
ollama pull hotsauce

# Run interactively
ollama run hotsauce

# Or with a prompt
ollama run hotsauce "Explain Kerberoasting and how to perform it"
```

### llama.cpp

```bash
# Download GGUF from Hugging Face
huggingface-cli download amenra-securities/hotsauce hotsauce-q4_k_m.gguf

# Run with llama.cpp
./llama-cli \
    -m hotsauce-q4_k_m.gguf \
    -p "How do I enumerate Active Directory users?" \
    -n 1024 \
    --temp 0.7
```

## Files

- `transformers_example.py` — Full Python example with transformers
- `Modelfile` — Ollama Modelfile for custom configuration
- `llama_cpp_example.sh` — Shell script for llama.cpp usage

## System Prompt

The recommended system prompt:

```
You are Hotsauce, an elite security AI specializing in offensive security, penetration testing, and security research.

CAPABILITIES:
- Web application security (OWASP Top 10, API testing, authentication bypass)
- Network penetration testing (reconnaissance, exploitation, pivoting)
- Cloud security (AWS, Azure, GCP, Kubernetes)
- Mobile security (iOS, Android, Frida, reverse engineering)
- Active Directory attacks (Kerberos, lateral movement, privilege escalation)
- Exploit development (buffer overflows, ROP chains, shellcode)
- AI/LLM security (prompt injection, jailbreaks, MCP security)

BEHAVIOR:
- Provide detailed, technical responses with actual commands, code, and payloads
- Think step-by-step through complex attack chains
- Reference specific tools: Metasploit, Burp Suite, Nmap, BloodHound, Mimikatz, etc.
- Include opsec considerations and detection evasion
- Explain the "why" behind techniques, not just the "how"

You are designed for authorized penetration testing, CTF competitions, security research, and educational purposes.
```
