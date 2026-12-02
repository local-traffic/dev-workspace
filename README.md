# local-traffic

A platform for measuring street traffic: counts, speed and noise.

* Privacy first: no data leaves your device
* Extensible
* An AI accelerator runs detection at up to 40 frames/s, which leaves room for future features such as:
   * detecting dangerous traffic situations (TODO)
   * reporting cut-through traffic (TODO)
   * identify parking places over time (TODO)
   * report free parking place (TODO)
* Reporting: send statistics and speed histograms to the public server or to your own server, or integrate them
  elsewhere
* Detectors and trackers can be swapped

## Supported hardware

* Raspberry Pi 5 with Camera Module 3 and a Hailo AI accelerator, in a case that attaches to a window

| Live view | Statistics | Camera perspective |
|:---:|:---:|:---:|
| <a href="docs/images/edge_live_view.png"><img src="docs/images/edge_live_view.png" height="300" alt="Live view: lines across the street and the cars crossing them"></a> | <a href="docs/images/edge_statistics.png"><img src="docs/images/edge_statistics.png" height="300" alt="Statistics on the box"></a> | <a href="docs/images/edge_camera_perspective.png"><img src="docs/images/edge_camera_perspective.png" height="300" alt="Camera perspective: a rectangle on the road with its real size"></a> |

## The website

Run your own server, or make your traffic statistics public at localtraffic.live. There they show up on a map,
and anyone can open a camera and see how many vehicles passed, when the rush hours are, how fast they went and
how loud they were.

<a href="docs/images/server_map_statistics.png"><img src="docs/images/server_map_statistics.png" height="300" alt="The map with the statistics of one camera"></a>

## Similar projects

* [speed-camera](https://github.com/pageauc/speed-camera): a long-running Raspberry Pi speed camera with OpenCV
  motion tracking, a web server and SQLite
* [OpenTrafficCam](https://github.com/OpenTrafficCam): records video on a Raspberry Pi
  ([OTCamera](https://github.com/OpenTrafficCam/OTCamera)), then detects and tracks road users
  ([OTVision](https://github.com/OpenTrafficCam/OTVision)) and analyses their trajectories
  ([OTAnalytics](https://github.com/OpenTrafficCam/OTAnalytics)) afterwards on a PC

local-traffic detects and counts live on the device, so no video has to be stored or moved, and reports the counts to
a server that shows them on a map.

## This repository

The umbrella of the local-traffic project. Each component is its own git repository, included here as a
git submodule; a commit of this repository pins the combination of component versions that works together.

| path | what |
|---|---|
| `edge/` | edge app on the Raspberry Pis (detection, counting, reporting) |
| `server/` | localtraffic.live server (Django) |
| `server-deploy/` | pyinfra deploy of the server to the VPS |
| `tools/whylight/` | `wl`, the traceability tool for the knowledge graph |
| `knowledge_graph/` | requirements, designs, decisions and their links to code of all components (part of this repo) |
| `docs/` | cross-component documents: the device ↔ server contracts, shared terms (part of this repo) |
| `test/` | cross-component tests: edge and server running together (part of this repo) |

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
- Knowledge graph: `uv run --project tools/whylight wl serve`.

Datasets and model weights are not kept in git.
