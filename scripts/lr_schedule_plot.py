"""Plot a linear-warmup, cosine-decay learning-rate schedule."""

import math
from pathlib import Path

import matplotlib

# Draw to files only, with no window (works on machines without a screen)
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Total steps, warmup steps, and the highest learning rate
steps, warmup, peak = 10_000, 500, 3e-4


# The learning rate at one training step
def lr_at(step):
    # During warmup, rise in a straight line from 0 to peak
    if step < warmup:
        return peak * step / warmup
    # After warmup: how far through the remaining steps we are, from 0 to 1
    progress = (step - warmup) / (steps - warmup)
    # Cosine curve from peak down to 0 as progress goes from 0 to 1
    return 0.5 * peak * (1 + math.cos(math.pi * progress))


Path("runs").mkdir(exist_ok=True)
plt.figure(figsize=(6, 3.5))
plt.plot([lr_at(s) for s in range(steps)])
plt.xlabel("step")
plt.ylabel("learning rate")
plt.title("Linear warmup, cosine decay")
plt.tight_layout()
plt.savefig("runs/lr_schedule.png", dpi=160)
