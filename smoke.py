"""GPU smoke test: one matmul on CUDA, one scalar to W&B, one file in runs/."""

import time
from pathlib import Path

import torch
import wandb

assert torch.cuda.is_available(), "no CUDA device"
gpu = torch.cuda.get_device_name(0)

x = torch.randn(4096, 4096, device="cuda")
start = time.perf_counter()
y = x @ x
torch.cuda.synchronize()
ms = (time.perf_counter() - start) * 1e3

config = {"gpu": gpu, "torch": torch.__version__}
with wandb.init(project="minilab", job_type="smoke", config=config) as run:
    run.log({"smoke/matmul_ms": ms})

Path("runs").mkdir(exist_ok=True)
Path("runs/smoke.txt").write_text(f"{gpu} {ms:.1f} ms\n")
print(f"ok: {gpu}, {ms:.1f} ms")
