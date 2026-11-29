# local-traffic

Umbrella repository of the Local Traffic project. Each component is its own git repository, included here as a
git submodule; a commit of this repository pins the combination of component versions that works together.

| path | what |
|---|---|
| `edge/` | edge app on the Raspberry Pis (detection, counting, reporting) |
| `server/` | localtraffic.live server (Django) |
| `server-deploy/` | pyinfra deploy of the server to the VPS |
| `tools/whylight/` | `wl`, the traceability tool for the knowledge graph |
| `knowledge_graph/` | requirements, designs, decisions and their links to code of all components (part of this repo) |
| `docs/` | cross-component documents: the device ↔ server contracts, shared terms (part of this repo) |
| `e2e/` | cross-component tests: edge and server running together (part of this repo) |

## Setup

```bash
git clone --recurse-submodules git@github.com:local-traffic/local-traffic.git
cd local-traffic
git submodule foreach 'git switch main'      # submodules start on a detached HEAD

# once per machine
git config --global submodule.recurse true          # pull/checkout/switch also update the submodules
git config --global push.recurseSubmodules on-demand # pushing here pushes the pinned submodule commits first
git config --global diff.submodule log               # diffs show the submodule commits, not just two shas
git config --global status.submoduleSummary true
```

## Working

- Work inside a submodule like in any repo: branch, commit, push.
- When a combination works (checks of the changed repos and `wl lint` pass), record it here:
  `git add edge server && git commit -m "edge …, server …: soak passes"`.
- Back to a recorded combination: `git checkout <commit> && git submodule update`.
- Knowledge graph: `uv run --project tools/whylight wl outline` (works from inside any submodule with
  `--project` pointing at `tools/whylight`).

## Cross-component tests

`uv run pytest e2e` (under a second): the report API definition `docs/report_api_v1.openapi.yaml` is valid and
rejects what `docs/report_api_v1.md` rejects.

Edge and server together: the edge counts a test video and reports to a local server; every bucket on the server must equal the edge's own
counts. Needs `uv sync` in `edge/` and `server/`, the server's Postgres (`server/scripts/dev.sh db`) and
`edge/test_videos/`.

```bash
uv run python e2e/edge_server_e2e.py                                   # first buckets after ~8 min
uv run python e2e/edge_server_e2e.py --soak_minutes 60 --fps_limit 15 --rough_speed_calibration
```

Datasets and model weights are not kept in git.
