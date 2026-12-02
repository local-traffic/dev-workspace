# local-traffic dev workspace

The development workspace of [local-traffic](https://github.com/local-traffic): all components side by side as
git submodules, with what they share (the knowledge graph, the device ↔ server contracts, the end-to-end tests)
and the tagged combinations of component versions that work together.

To use local-traffic you do not need this repository: start at [github.com/local-traffic](https://github.com/local-traffic)
or [localtraffic.live](https://localtraffic.live).

## What is here

| path | what |
|---|---|
| [`edge/`](https://github.com/local-traffic/edge) | edge app on the Raspberry Pis (detection, counting, reporting), submodule |
| [`server/`](https://github.com/local-traffic/server) | localtraffic.live server (Django), submodule |
| `server-deploy/` | pyinfra deploy of the server to the VPS, private submodule |
| `tools/whylight/` | `wl`, the traceability tool for the knowledge graph, submodule |
| `knowledge_graph/` | requirements, designs, decisions and their links to code of all components |
| `docs/` | cross-component documents: the device ↔ server contracts ([report API v1](docs/report_api_v1.md), [pairing](docs/pairing.md), [zone lifecycle](docs/zone_lifecycle.md)), shared terms |
| `test/` | cross-component tests: edge and server running together, the report API definition |

The [window mount](https://github.com/local-traffic/rpi5-window-camera-mount) is not part of the workspace.

## Setup

```bash
git clone --recurse-submodules git@github.com:local-traffic/dev-workspace.git local-traffic
cd local-traffic
git submodule foreach 'git switch main'      # submodules start on a detached HEAD

# once per machine
git config --global submodule.recurse true          # pull/checkout/switch also update the submodules
git config --global push.recurseSubmodules on-demand # pushing here pushes the pinned submodule commits first
git config --global diff.submodule log               # diffs show the submodule commits, not just two shas
git config --global status.submoduleSummary true
```

`server-deploy` is private: without access to it, the clone stops there. Clone without it:
`git clone --config submodule.server-deploy.update=none --recurse-submodules …`

## Working

- Work inside a submodule like in any repo: branch, commit, push.
- When a combination works (checks of the changed repos and `wl lint` pass), record it here:
  `git add edge server && git commit -m "edge …, server …: soak passes"`.
- Back to a recorded combination: `git checkout <commit> && git submodule update`.
- Knowledge graph: `uv run --project tools/whylight wl serve`.
- Tests of components running together: `uv run python test/edge_server_e2e.py`; the report API definition:
  `uv run pytest test`.

Datasets and model weights are not kept in git.

## Versions that work together

A recorded combination that is worth naming gets an annotated tag here, `vYYYY.MM.N` (the N-th of the month,
from 1). The tag message lists the component versions, so a tag answers "which edge goes with which server":

```bash
git tag -a v2026.12.1 -m "$(git submodule status)"
git push origin v2026.12.1                 # pushing the tag needs the pinned submodule commits pushed first
git checkout v2026.12.1 && git submodule update
```

Tag only commits whose pinned submodule commits are pushed, so that anyone with access can check the tag out.
