# Local Traffic: cross-component documents

The rules that more than one component implements: the edge app on the devices, the server and its website.
Requirements, designs and decisions are nodes in the knowledge graph (`../knowledge_graph/`, `wl outline`); the
SR nodes cite the rules of these documents by ID. Component-only documents stay in their repo
(`server/docs/` for the website API, the architecture and the runbook).

| document | answers |
|---|---|
| [report_api_v1.md](report_api_v1.md) | the device → server contract: authentication, endpoints, bodies, errors, versions |
| [report_api_v1.openapi.yaml](report_api_v1.openapi.yaml) | the same contract as an interface definition (OpenAPI 3.1): request and answer shapes |
| [pairing.md](pairing.md) | how a device joins an owner, and how it leaves |
| [zone_lifecycle.md](zone_lifecycle.md) | how zone changes on a device map onto public counting points; merge |
| [analysis_external_traffic_data.md](analysis_external_traffic_data.md) | external traffic count sources to show next to the devices' counts (UR-30) |

## Rule IDs
Rules keep their ID in bold, e.g. **RPT-AUTH-2**; rule IDs are never reused. Prefixes: `RPT-` report_api_v1.md,
`PAIR-` pairing.md, `ZONE-` zone_lifecycle.md; the server's own prefixes are listed in `server/docs/README.md`.
A change that is not additive within v1 of the report API needs the user's approval first.

## Terms
| term | meaning |
|---|---|
| **device** | one edge camera (Raspberry Pi running the `local-traffic` edge app), identified by `device_id` |
| **owner** | the signed-in user a device is paired to |
| **operator** | the person running the server (Django staff user) |
| **zone** | a counting line or polygon drawn on a device's camera image, identified by its name on that device |
| **zone set** | all zones of a device at one moment, identified by its hash |
| **bucket** | counts of one zone over one 5-minute window |
| **counting point** | the public unit: one place on a road, placed on the map, holding one or more zones over time |
| **badge** | trust level of a device shown publicly: *new*, *verified*, *flagged* |
| **local view** | a named map area (`/kodanska-group`) showing the public counting points inside it |
