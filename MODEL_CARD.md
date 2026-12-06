# Model Card: Hotsauce HS.1

## Model Details

### Overview

Hotsauce HS.1 is an open-weights large language model fine-tuned specifically for cybersecurity professionals, penetration testers, and security researchers.

### Model Description

- **Model Name:** Hotsauce HS.1 (AR-Security-Pentest V3)
- **Base Model:** [DeepSeek-R1-Distill-Qwen-32B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B)
- **Architecture:** Transformer (Qwen2)
- **Parameters:** 32 Billion
- **Training Method:** QLoRA (4-bit quantization with LoRA adapters)
- **Precision:** BFloat16
- **Context Length:** 2048 tokens (training)
- **Training Samples:** 127,097

### Developers

- **Organization:** Amen-RA Securities LLC
- **Contact:** info@amenrasecurity.com
- **Website:** https://ar-sec.com

### Release

- **Version:** HS.1
- **Release Date:** December 2026
- **License:** Open weights (see base model license)

## Intended Use

### Primary Use Cases

1. **Security Professionals** — Penetration testing methodology, attack techniques, assessment reports
2. **Security Researchers** — Malware analysis, proof-of-concept exploits, vulnerability research
3. **CTF Competitors** — Challenge solving, offensive techniques, cryptographic attacks
4. **Security Students** — Learning, certification prep (OSCP, PNPT, CEH), lab practice

### Out-of-Scope Use

This model should **NOT** be used for:

- Unauthorized access to systems
- Malicious hacking activities
- Creating malware for harmful purposes
- Any illegal activities

## Training Data

### Data Sources

The model was trained on 127,097 samples from:

- Penetration testing methodologies and techniques
- Security tool documentation and usage guides
- CTF writeups and solutions
- Vulnerability research and exploit development
- Red team operations and tactics
- Security certification study materials
- Real-world security scenarios and case studies

### Data Composition

See [data/DATASHEET.md](data/DATASHEET.md) for detailed information about the training data composition, without including the actual training examples.

### Data Privacy

The training dataset is **not published**. Sources and composition are documented in the datasheet only.

## Capabilities

### Penetration Testing
- Web application security (OWASP Top 10, SQLi, XSS, CSRF, auth bypass)
- Network penetration testing (reconnaissance, enumeration, exploitation, pivoting)
- Active Directory attacks (Kerberoasting, AS-REP roasting, Pass-the-Hash, DCSync)
- Wireless security (WPA/WPA2, Evil Twin, deauthentication)

### Exploit Development
- Buffer overflow exploitation
- Return-oriented programming (ROP)
- Shellcode development
- Vulnerability analysis and PoC creation

### Cloud Security
- AWS, Azure, GCP security assessments
- Kubernetes security testing
- Container escape techniques
- Cloud misconfiguration identification

### Mobile Security
- iOS and Android application testing
- Frida instrumentation and hooking
- Mobile reverse engineering
- API security testing

### Red Team Operations
- Initial access techniques
- Persistence mechanisms
- Lateral movement strategies
- Defense evasion methods

### AI/LLM Security
- Prompt injection attacks
- Jailbreak techniques
- MCP (Model Context Protocol) security
- AI system hardening

## Evaluation

Evaluation results will be published after community testing.

## Limitations

- **Training Context:** 2048 tokens; longer contexts may reduce quality
- **Knowledge Cutoff:** Training data has a knowledge cutoff date
- **Specialization:** Optimized for security tasks; may underperform on general tasks
- **Verification Required:** Always verify commands and techniques in a safe environment

## Ethical Considerations

### Dual-Use Concerns

Security knowledge is inherently dual-use. This model is designed to help defenders understand attacker techniques, but could potentially be misused. We mitigate this by:

1. Clear responsible use guidelines
2. Gated access on Hugging Face (users must accept terms)
3. Community reporting for misuse

### Bias

The model reflects the security community's current knowledge and practices. Some techniques may become outdated or inappropriate as security practices evolve.

## Citation

```bibtex
@misc{hotsauce2026,
  author = {Amen-RA Securities LLC},
  title = {Hotsauce HS.1: Open-Weights Security AI},
  year = {2026},
  publisher = {Hugging Face},
  url = {https://huggingface.co/amenra-securities/hotsauce}
}
```

## More Information

- **Full Model Card:** [Hugging Face](https://huggingface.co/amenra-securities/hotsauce)
- **GitHub Repository:** [Amen-RA-Securities-LLC/hotsauce](https://github.com/Amen-RA-Securities-LLC/hotsauce)
- **Website:** [ar-sec.com/hotsauce](https://ar-sec.com/hotsauce)
