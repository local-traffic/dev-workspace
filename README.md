# local-traffic

Platform for street traffic measurement - traffic counting, speed, noise. 

* Privacy first - no data leaves your device 
* Extendibility
* AI accelerator gives it ability for up to 40 frames/s which allows (future) features like:
   * dangerous traffic situation detections
   * report drive trough areas
* reporting framework, report to public server, e.g. statistic, or speed histograms,report to your server, or integrate
* framework for switching different detectors and trackers



## Currently Supported HW
* Raspberry PI 5 with Cam 3 and Hailo AI accelerator in case for window attachment


| Live view | Statistics | Camera perspective |
|:---:|:---:|:---:|
| <a href="docs/images/edge_live_view.png"><img src="docs/images/edge_live_view.png" height="300" alt="Live view: lines across the street and the cars crossing them"></a> | <a href="docs/images/edge_statistics.png"><img src="docs/images/edge_statistics.png" height="300" alt="Statistics on the box"></a> | <a href="docs/images/edge_camera_perspective.png"><img src="docs/images/edge_camera_perspective.png" height="300" alt="Camera perspective: a rectangle on the road with its real size"></a> |

## The website

Have your own server or make your traffic statistis public at localtraffic.live
There they show up on a map, and anyone can open a camera and see how many vehicles passed, when the rush hours are, how fast they went and how loud they were.

<a href="docs/images/server_map_statistics.png"><img src="docs/images/server_map_statistics.png" height="300" alt="The map with the statistics of one camera"></a>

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
- Knowledge graph: `uv run --project tools/whylight wl serve`


Datasets and model weights are not kept in git.
