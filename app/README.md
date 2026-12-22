# Karen app

The part that can be used directly. The runner needs only Python 3.9+; each node may need its own packages.

```sh
python3 cli.py <Feature> <request.json>     # use - to read the request from stdin
```

| Feature | Description |
| --- | --- |
| [`Chat`](Chat/README.md) | Answer a prompt with a chosen model |

## Files

- `<Feature>/`: one feature, with its README and its own pipeline.
  - `pipeline.json`: the pipeline in use. There is only one per feature.
  - `nodes/<Stage>/<Family>/<variant>/node.py`: adopted nodes, with `run(request, inputs, params, context)`.
- `models/<Stage>/<Family>/<variant>/<run>/`: adopted weights, shared by all features, each with a `release.json` naming its source run. Weights are not in git.
- `core/`: what features share: `runner.py`, which runs any `pipeline.json`, and helpers. When a second feature needs the same node, move it to `core/nodes/`; features look there after their own `nodes/`.

Features do not import from each other.

## Web

[`web/`](web/README.md) is the dashboard: model hub, leaderboard, articles, and a sandbox that streams answers side by side. Run it with `cd web && npm install && npm run dev`.
