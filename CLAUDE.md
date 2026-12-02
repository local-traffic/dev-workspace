# CLAUDE.md (local-traffic, all repos below)

## Claude never deploys
Claude writes and changes deployment code (pyinfra, Quadlet units, Caddyfile, scripts) but never runs it.
The user runs every deploy.


## Layout
`local-traffic/` is the umbrella git repo (on GitHub `local-traffic/dev-workspace`, the development workspace);
the components are git submodules (own repos, own remotes):
- `edge/` edge app (Raspberry Pis), `server/` the localtraffic server, `server-deploy/` deploys `server` to the
  Contabo VPS (its README says where everything runs), `tools/whylight/` the `wl` tool.
- `knowledge_graph/` belongs to the umbrella: requirements, designs and decisions of all components, see its
  `AGENTS.md`. `wl` finds it from inside any submodule (`uv run --project tools/whylight wl outline` from here).
- `docs/` belongs to the umbrella: documents more than one component implements (report API, pairing, zone
  lifecycle, shared terms). Component-only documents stay in the component's `docs/`.
- `test/` belongs to the umbrella: tests of components running together (`uv run python test/edge_server_e2e.py`,
  see `README.md`) and of the report API definition (`uv run pytest test`, keep it green when changing `docs/`). Tests of one component stay in that component.
- `org-profile-github/` is the org's `.github` repo (github.com/local-traffic page, its pictures): own repo,
  gitignored here. The project pitch lives there, the umbrella `README.md` is for development only.
- `rpi5-case/` and `old/` are not part of the umbrella (gitignored).

## Working across repos
- A task touching several repos gets a branch of the same name in each of them, the umbrella included when the
  graph changes. Commit in the submodules first, then in the umbrella.
- The submodule pins in the umbrella are the known-good combination: bump them (`git add edge server …` and commit
  in the umbrella) only after the checks of the bumped repos and `wl lint` pass. Never push or merge, the user does.
- Named combinations are annotated tags `vYYYY.MM.N` in the umbrella (README, Versions that work together); the
  user tags.
