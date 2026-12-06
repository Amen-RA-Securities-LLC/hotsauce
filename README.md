# Hotsauce HS.1

**Open-weights 32B security AI model for penetration testing, red teams, and security researchers.**

Hotsauce HS.1 is fine-tuned from DeepSeek-R1-Distill-Qwen-32B using QLoRA on 127,097 security-focused training samples. It provides detailed, technically accurate guidance for authorized security testing and research.

## Quick Start

### Hugging Face

```bash
# Download the model
huggingface-cli download amenra-securities/hotsauce

# Or use with transformers
from transformers import AutoModelForCausalLM, AutoTokenizer

model = AutoModelForCausalLM.from_pretrained("amenra-securities/hotsauce")
tokenizer = AutoTokenizer.from_pretrained("amenra-securities/hotsauce")
```

### Ollama

```bash
ollama run hotsauce
```

### llama.cpp

```bash
./llama-cli -m hotsauce.gguf -p "Your security question here"
```

## Model Details

| Attribute | Value |
|-----------|-------|
| Base Model | DeepSeek-R1-Distill-Qwen-32B |
| Parameters | 32 Billion |
| Training Samples | 127,097 |
| Training Method | QLoRA (4-bit + LoRA adapters) |
| Precision | BFloat16 |
| Context Length | 2048 tokens (training) |
| License | Open weights (free) |

## Capabilities

- **Penetration Testing** — Web apps, networks, Active Directory, wireless
- **Exploit Development** — Buffer overflows, ROP chains, shellcode, PoC creation
- **Cloud Security** — AWS, Azure, GCP, Kubernetes assessments
- **Mobile Security** — iOS/Android testing, Frida, reverse engineering
- **Red Team Operations** — Initial access, persistence, lateral movement, evasion
- **AI/LLM Security** — Prompt injection, jailbreaks, MCP security

## Downloads

| Format | Location | Use Case |
|--------|----------|----------|
| Full BF16 weights | [Hugging Face](https://huggingface.co/amenra-securities/hotsauce) | Training, fine-tuning |
| GGUF (Q4_K_M, Q8_0) | [Hugging Face](https://huggingface.co/amenra-securities/hotsauce) | Ollama, llama.cpp |

## Documentation

- [Model Card](MODEL_CARD.md) — Architecture, training, evaluation, limitations
- [Responsible Use](RESPONSIBLE_USE.md) — Authorized use policy
- [Training](training/) — QLoRA config and fine-tuning scripts
- [Inference](inference/) — Usage examples for different platforms
- [Evaluation](eval/) — Test prompts and scoring
- [Datasheet](data/DATASHEET.md) — Training data composition

## Responsible Use

Hotsauce is designed for **authorized security testing only**. Users must:

- Only test systems they own or have explicit written permission to test
- Follow responsible disclosure practices
- Comply with all applicable laws and regulations

See [RESPONSIBLE_USE.md](RESPONSIBLE_USE.md) for the full policy.

## Community

- [Discussions](https://github.com/Amen-RA-Securities-LLC/hotsauce/discussions) — Q&A, ideas, show and tell
- [Issues](https://github.com/Amen-RA-Securities-LLC/hotsauce/issues) — Bug reports, wrong answers, feature requests
- [Hugging Face Community](https://huggingface.co/amenra-securities/hotsauce/discussions) — Model-specific questions

## Roadmap

- **HS.1** (Current) — Free open-weights release, community feedback
- **HS.1.x** — Bug fixes and improvements based on user input
- **HS.2 / Hotsauce Pro** — Additional training data, longer context, specialized variants

## About

Hotsauce is developed by [Amen-RA Securities LLC](https://ar-sec.com), advancing AI capabilities for cybersecurity applications.

Our mission is to democratize access to security knowledge and empower defenders with the same level of AI assistance available to attackers.

## License

This model is released under open weights. Please review the base model license ([DeepSeek-R1-Distill-Qwen-32B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B)) and comply with its terms.

---

**Disclaimer:** This model is provided for educational and authorized security testing purposes only. The developers are not responsible for any misuse of this technology.
