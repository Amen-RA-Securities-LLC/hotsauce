# Training Configuration

This directory contains the configuration and scripts used to fine-tune Hotsauce HS.1.

## Training Details

| Parameter | Value |
|-----------|-------|
| Base Model | DeepSeek-R1-Distill-Qwen-32B |
| Method | QLoRA |
| LoRA Rank (r) | 32 |
| LoRA Alpha | 64 |
| LoRA Dropout | 0.05 |
| Learning Rate | 1e-4 |
| Batch Size | 2 per device |
| Gradient Accumulation | 4 steps |
| Epochs | 1 |
| Precision | BFloat16 |
| Context Length | 2048 tokens |

## Target Modules

LoRA adapters were applied to:
- `q_proj`, `k_proj`, `v_proj`, `o_proj` (attention)
- `gate_proj`, `up_proj`, `down_proj` (MLP)

## Hardware

Training was performed on:
- 2x NVIDIA DGX Spark (121GB unified memory each)
- 200Gbps fiber interconnect
- Distributed training with HuggingFace Accelerate

## Files

- `config.yaml` — Training configuration
- `train.py` — Fine-tuning script (coming soon)

## Reproducing Training

The training script will be released after model validation. The training data is not published.

To fine-tune your own version, you would need:
1. Your own security-focused training dataset
2. Access to sufficient GPU memory (~80GB+ for 32B model with QLoRA)
3. The configuration from this directory
