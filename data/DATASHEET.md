# Datasheet: Hotsauce HS.1 Training Data

## Overview

This datasheet describes the training data used to fine-tune Hotsauce HS.1. The actual training data is not published; this document describes its composition and characteristics.

## Dataset Summary

| Attribute | Value |
|-----------|-------|
| Total Samples | 127,097 |
| Format | Instruction-response pairs |
| Languages | English (primary) |
| Collection Period | 2024-2026 |

## Data Sources

The training data was curated from the following categories:

### 1. Penetration Testing Methodologies
- Web application security techniques
- Network penetration testing procedures
- Active Directory attack chains
- Wireless security assessments

### 2. Security Tool Documentation
- Usage guides for common security tools
- Command syntax and examples
- Configuration and automation

### 3. CTF Writeups and Solutions
- Capture-the-flag challenge solutions
- Problem-solving approaches
- Technique explanations

### 4. Vulnerability Research
- CVE analysis and explanations
- Exploit development techniques
- Proof-of-concept code patterns

### 5. Red Team Operations
- Tactics, techniques, and procedures (TTPs)
- Operational security considerations
- Campaign documentation

### 6. Certification Materials
- OSCP, PNPT, CEH study content
- Practice scenarios
- Exam-style questions and answers

### 7. Real-World Scenarios
- Case studies
- Incident analysis
- Defensive countermeasures

## Data Composition (Approximate)

| Category | Percentage |
|----------|------------|
| Web Security | 22% |
| Network Security | 18% |
| Active Directory | 12% |
| Exploit Development | 10% |
| Cloud Security | 10% |
| Mobile Security | 8% |
| Red Team TTPs | 8% |
| AI/LLM Security | 5% |
| General Security | 7% |

## Data Processing

### Cleaning
- Removed duplicate entries
- Filtered low-quality responses
- Standardized formatting
- Verified technical accuracy where possible

### Formatting
- Converted to instruction-response pairs
- Applied chat template for training
- Maintained code formatting

## Licensing Considerations

The training data includes content from various sources. Some content may be subject to original authors' licenses. The training data is not republished to respect these rights.

## Limitations

- **Recency:** Knowledge cutoff applies; newest techniques may not be covered
- **Scope:** Focused on security; general knowledge may be limited
- **Bias:** Reflects available documentation and community contributions

## Privacy

No personally identifiable information (PII) was intentionally included in the training data. If PII was inadvertently included in source materials, it was not deliberately selected for.

## Contact

For questions about the training data:
- **Email:** info@amenrasecurity.com
- **GitHub:** [Issues](https://github.com/Amen-RA-Securities-LLC/hotsauce/issues)
