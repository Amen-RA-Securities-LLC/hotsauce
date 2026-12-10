#!/usr/bin/env python3
"""
Merge LoRA adapters with base model for Hotsauce HS.1

This script merges the trained LoRA adapters with the base Qwen 2.5 32B model
to create a standalone model ready for deployment.

Usage:
    python merge_lora.py --lora_path /path/to/lora --output_path /path/to/merged
"""

import argparse
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel
import os

def merge_lora(
    base_model_name: str = "Qwen/Qwen2.5-32B-Instruct",
    lora_path: str = "/home/pjames409/v3_training/ar-security-v3-lora-distributed",
    output_path: str = "/home/pjames409/v3_training/hotsauce-hs1-merged",
    push_to_hub: bool = False,
    hub_repo: str = "Amen-RA-Securities-LLC/hotsauce-hs1"
):
    """
    Merge LoRA adapters with base model.

    Args:
        base_model_name: HuggingFace model ID for base model
        lora_path: Path to trained LoRA adapters
        output_path: Path to save merged model
        push_to_hub: Whether to push to HuggingFace Hub
        hub_repo: HuggingFace repo ID if pushing
    """
    print("=" * 60)
    print("HOTSAUCE HS.1 - LoRA MERGE")
    print("=" * 60)

    # Load tokenizer
    print(f"\n[1/5] Loading tokenizer from {base_model_name}...")
    tokenizer = AutoTokenizer.from_pretrained(
        lora_path,
        trust_remote_code=True
    )

    # Load base model
    print(f"\n[2/5] Loading base model: {base_model_name}...")
    print("      This may take a few minutes...")
    base_model = AutoModelForCausalLM.from_pretrained(
        base_model_name,
        torch_dtype=torch.bfloat16,
        device_map="auto",
        trust_remote_code=True,
    )

    # Load LoRA adapters
    print(f"\n[3/5] Loading LoRA adapters from {lora_path}...")
    model = PeftModel.from_pretrained(
        base_model,
        lora_path,
        torch_dtype=torch.bfloat16,
    )

    # Merge adapters
    print("\n[4/5] Merging LoRA adapters with base model...")
    model = model.merge_and_unload()

    # Save merged model
    print(f"\n[5/5] Saving merged model to {output_path}...")
    os.makedirs(output_path, exist_ok=True)
    model.save_pretrained(output_path, safe_serialization=True)
    tokenizer.save_pretrained(output_path)

    print("\n" + "=" * 60)
    print("MERGE COMPLETE!")
    print("=" * 60)
    print(f"\nMerged model saved to: {output_path}")

    # Optionally push to hub
    if push_to_hub:
        print(f"\nPushing to HuggingFace Hub: {hub_repo}...")
        model.push_to_hub(hub_repo, safe_serialization=True)
        tokenizer.push_to_hub(hub_repo)
        print(f"Model pushed to: https://huggingface.co/{hub_repo}")

    return model, tokenizer


def main():
    parser = argparse.ArgumentParser(description="Merge LoRA adapters with base model")
    parser.add_argument(
        "--base_model",
        type=str,
        default="Qwen/Qwen2.5-32B-Instruct",
        help="Base model name or path"
    )
    parser.add_argument(
        "--lora_path",
        type=str,
        default="/home/pjames409/v3_training/ar-security-v3-lora-distributed",
        help="Path to LoRA adapters"
    )
    parser.add_argument(
        "--output_path",
        type=str,
        default="/home/pjames409/v3_training/hotsauce-hs1-merged",
        help="Path to save merged model"
    )
    parser.add_argument(
        "--push_to_hub",
        action="store_true",
        help="Push merged model to HuggingFace Hub"
    )
    parser.add_argument(
        "--hub_repo",
        type=str,
        default="Amen-RA-Securities-LLC/hotsauce-hs1",
        help="HuggingFace repo ID"
    )

    args = parser.parse_args()

    merge_lora(
        base_model_name=args.base_model,
        lora_path=args.lora_path,
        output_path=args.output_path,
        push_to_hub=args.push_to_hub,
        hub_repo=args.hub_repo
    )


if __name__ == "__main__":
    main()
