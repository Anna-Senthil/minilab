Secrets live in `.env` at the repo root. It is git-ignored and loaded by direnv (`.envrc`).

| Variable | Used for | Where to rotate |
| --- | --- | --- |
| `WANDB_API_KEY` | experiment tracking | W&B: User settings > API keys |
| `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` | object storage (S3 API) | Cloudflare: R2 > API Tokens |
| `AWS_ENDPOINT_URL` | object storage endpoint | fixed per account |

To rotate a key: create the new one, replace the value in `.env`, run `direnv reload`, then delete the old key.

`storage.py` exposes `push(path)` and `pull(key)` against the bucket named by `MINILAB_BUCKET` (default `minilab-data`).

Provider API keys live outside the repo: Runpod in `~/.runpod`, Vast.ai in `~/.config/vastai/vast_api_key`. Both are also in the password manager.
