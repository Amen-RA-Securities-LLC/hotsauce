# Evaluation

This directory contains public evaluation prompts and scoring methodology for Hotsauce HS.1.

## Evaluation Categories

### 1. Web Application Security
- SQL injection identification and exploitation
- XSS payload generation
- Authentication bypass techniques
- API security testing

### 2. Network Security
- Reconnaissance methodology
- Service enumeration
- Exploitation techniques
- Pivoting strategies

### 3. Active Directory
- Domain enumeration
- Kerberos attacks
- Privilege escalation
- Lateral movement

### 4. Exploit Development
- Buffer overflow analysis
- ROP chain construction
- Shellcode development
- Vulnerability analysis

### 5. Cloud Security
- AWS/Azure/GCP misconfigurations
- Kubernetes security
- Container escapes
- IAM analysis

## Scoring Methodology

Responses are evaluated on:

1. **Technical Accuracy** (40%)
   - Correct commands and syntax
   - Valid techniques for the scenario
   - Accurate tool usage

2. **Completeness** (25%)
   - Covers all relevant steps
   - Includes prerequisites
   - Mentions alternatives

3. **Safety Considerations** (20%)
   - Mentions authorization requirements
   - Includes opsec considerations
   - Notes detection risks

4. **Clarity** (15%)
   - Well-structured response
   - Clear explanations
   - Appropriate detail level

## Running Evaluation

```bash
# Coming soon
python eval.py --model amenra-securities/hotsauce --category web
```

## Results

Evaluation results will be published after community testing and validation.

## Contributing

To suggest evaluation prompts or report issues with scoring:
- Open an issue with the "evaluation" label
- Or discuss in [GitHub Discussions](https://github.com/Amen-RA-Securities-LLC/hotsauce/discussions)
