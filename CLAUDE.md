# CLAUDE.md (local-traffic, all repos below)

## Claude never deploys
Claude writes and changes deployment code (pyinfra, Quadlet units, Caddyfile, scripts) but never runs it.
The user runs every deploy.

- Never run `pyinfra` against a real host, never `ssh`, `scp` or `rsync` to the VPS or to the Raspberry Pis.
- This includes "harmless" steps: status checks, migrations, restarts, backups, `--dry` runs.
- When a command must run on a server, write it in a code block and ask the user to run it
  (they can type `! <command>` to show the output here).

## Layout
`local-traffic/` is the umbrella git repo; the components are git submodules (own repos, own remotes):
- `edge/` edge app (Raspberry Pis), `server/` the localtraffic server, `server-deploy/` deploys `server` to the
  Contabo VPS (its README says where everything runs), `tools/whylight/` the `wl` tool.
- `knowledge_graph/` belongs to the umbrella: requirements, designs and decisions of all components, see its
  `AGENTS.md`. `wl` finds it from inside any submodule (`uv run --project tools/whylight wl outline` from here).
- `rpi5-case/` and `old/` are not part of the umbrella (gitignored).

## Working across repos
- A task touching several repos gets a branch of the same name in each of them, the umbrella included when the
  graph changes. Commit in the submodules first, then in the umbrella.
- The submodule pins in the umbrella are the known-good combination: bump them (`git add edge server …` and commit
  in the umbrella) only after the checks of the bumped repos and `wl lint` pass. Never push or merge, the user does.
