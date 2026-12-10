# Hotsauce HS.1 Training Documentation

## Training Summary

| Metric | Value |
|--------|-------|
| Model | Qwen 2.5 32B |
| Method | QLoRA (4-bit quantization) |
| Training samples | 127,097 |
| Total steps | 7,944 |
| Epochs | 1 |
| Batch size | 16 (2 x 4 x 2 GPUs) |
| Trainable params | 268M / 17.4B (1.54%) |
| Final loss | 0.4875 |
| Training time | 5 days, 5 hours, 23 minutes |
| Completion date | December 2026 |

## Infrastructure

### Hardware
- **Cluster**: 2x NVIDIA DGX Spark
- **GPUs**: 2x GB10 Superchip (1 per node)
- **Memory**: 121GB unified memory per node
- **Interconnect**: 200Gbps fiber (GPUDirect RDMA)

### Software Stack
- **Framework**: Hugging Face Accelerate + PyTorch Distributed
- **Optimizer**: Unsloth (2x faster fine-tuning)
- **Backend**: NCCL 2.30.7 + CUDA 13.3
- **Precision**: BF16 mixed precision
- **Torch**: 2.14.1+cu130

## Distributed Training Setup

### What Worked Well

1. **Accelerate + NCCL**: Simple setup, reliable multi-node training
2. **200Gbps fiber interconnect**: Fast gradient sync between nodes
3. **GPUDirect RDMA**: Low-latency GPU-to-GPU communication
4. **Unsloth optimizations**: Significant speedup with padding-free training
5. **QLoRA**: Enabled 32B model training on available memory

### Network Configuration

```bash
export NCCL_SOCKET_IFNAME=enp1s0f0np0  # 200Gbps fiber interface
export NCCL_IB_DISABLE=0               # Enable RoCE/RDMA
export NCCL_NET_GDR_LEVEL=2            # GPUDirect RDMA
export NCCL_P2P_DISABLE=0              # Enable peer-to-peer
export GLOO_SOCKET_IFNAME=enp1s0f0np0  # Gloo backend on fiber
```

### Launch Command

```bash
accelerate launch \
  --num_processes 2 \
  --num_machines 2 \
  --machine_rank $NODE_RANK \
  --main_process_ip 10.100.16.1 \
  --main_process_port 29500 \
  --mixed_precision bf16 \
  scripts/train_v3_distributed.py
```

## Training Configuration

```python
# Key training parameters
max_seq_length = 8192
per_device_train_batch_size = 2
gradient_accumulation_steps = 4
num_train_epochs = 1
learning_rate = 2e-4
lr_scheduler_type = "cosine"
warmup_ratio = 0.03
weight_decay = 0.01

# LoRA configuration
lora_r = 64
lora_alpha = 16
lora_dropout = 0.05
target_modules = ["q_proj", "k_proj", "v_proj", "o_proj",
                  "gate_proj", "up_proj", "down_proj"]
```

## Output

- **LoRA adapters**: `/home/pjames409/v3_training/ar-security-v3-lora-distributed`
- **Checkpoints**: Saved every 500 steps

## Lessons Learned

1. NCCL environment variables are critical for multi-node performance
2. 200Gbps fiber makes distributed training nearly as fast as single-node
3. QLoRA + Unsloth is an effective combo for large model fine-tuning
4. 5+ day training runs are stable with proper setup
5. Padding-free training significantly improves throughput

## Next Steps

1. Merge LoRA adapters with base model
2. Run evaluation benchmarks
3. Upload to Hugging Face
4. Release announcement
