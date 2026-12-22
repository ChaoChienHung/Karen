# Chat

Answers a prompt with a chosen model. No pipeline has been chosen yet; the first one is copied here after it wins in [`experiments/Pipeline/Chat/`](../../experiments/Pipeline/Chat/README.md).

- **Request**: `{"prompt": "..."}`
- **Result**: `{"text": "..."}`

Until then, the Sandbox in [`web/`](../web/README.md) talks to `experiments/scripts/serve_local.py`, which previews a training run and is not part of the app.
