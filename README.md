# L07: Knowledge graphs exercise

This project has three parts:

- Two knowledge graphs built with [graphify](https://github.com/safishamsi/graphify): `kg-a` (countries) and `kg-b` (Nobel laureates).
- A token measurement comparing a direct read of the Excel files with answering through the graphs.
- Two Claude sessions that exchange messages, with Remote Control from Chrome.

Written work: [reflection.md](reflection.md) and the [combined per-million answer](kg-b/combined-answer.md).

## Folder structure

```
.
├── README.md
├── measure.md              context readings before and after each method
├── tokens.md               cost per question, build cost, break-even
├── reflection.md
├── kg-a/                   countries
│   ├── countries.xlsx
│   └── graphify-out/       graph.html, graph.json, GRAPH_REPORT.md, cost.json
├── kg-b/                   Nobel laureates
│   ├── nobel.xlsx
│   ├── build_nobel.py
│   ├── combined-answer.md
│   └── graphify-out/       graph.html, graph.json, GRAPH_REPORT.md, cost.json
└── screenshots/
```

## Results

### Context readings ([measure.md](measure.md))

| Measurement | Before | After | Difference |
|---|---|---|---|
| 9 · Direct reading | 37.8k | 46.8k | 9.0k |
| 10 · Via the graph | 37.8k | 48.1k | 10.3k |

### Cost and break-even ([tokens.md](tokens.md))

| Method | Cost per question | Answer |
|---|--:|---|
| Direct reading of both Excel files | 9.0k | Full |
| Via the graphs | 10.3k | Full, but only after reading `graph.json` directly |

Building the graphs cost 114,837 tokens. After `n` questions, direct reading costs `9,000 × n` and the graphs cost `114,837 + 10,300 × n`, so **there is no break-even**. These figures are context growth from one run of each method, not billed tokens.

## Screenshots

- [step07-folders-kga.png](screenshots/step07-folders-kga.png): output files of the countries graph.
- [step07-folders-kgb.png](screenshots/step07-folders-kgb.png): output files of the Nobel graph.
- [step07-kga-graph.png](screenshots/step07-kga-graph.png): the countries graph (532 nodes, 549 edges).
- [step07-kga-israel.png](screenshots/step07-kga-israel.png): the Israel node in the countries graph (2 neighbours).
- [step07-kgb-graph.png](screenshots/step07-kgb-graph.png): the Nobel graph (596 nodes, 961 edges).
- [step07-kgb-israel.png](screenshots/step07-kgb-israel.png): the Israel node in the Nobel graph (10 neighbours).
- [step07b-direct-answer.png](screenshots/step07b-direct-answer.png): top 5 per million from a direct read.
- [step07b-direct-after.png](screenshots/step07b-direct-after.png): context after the direct read (46.8k).
- [step07b-graph-before.png](screenshots/step07b-graph-before.png): context before the graph question (37.8k).
- [step07b-graph-answer.png](screenshots/step07b-graph-answer.png): top 5 per million via the graphs.
- [step07b-graph-after.png](screenshots/step07b-graph-after.png): context after the graph question (48.1k).
- [step07b-measure-table.png](screenshots/step07b-measure-table.png): the completed measurement table.
- [step11-tokens.png](screenshots/step11-tokens.png): the break-even summary, taken before the direct-read answer was confirmed as full.
- [step12-terminal-active.png](screenshots/step12-terminal-active.png): Remote Control switched on in the kg-a terminal.
- [step12-chrome-answer.png](screenshots/step12-chrome-answer.png): the kg-a session answering a question from Chrome.
- [step13-coordinator-ready.png](screenshots/step13-coordinator-ready.png): the coordinator session receiving its role.
- [step14-terminal-b-pong.png](screenshots/step14-terminal-b-pong.png): the coordinator sending PING and receiving PONG.
- [step14-chrome-ping.png](screenshots/step14-chrome-ping.png): the kg-a session receiving the PING, seen in Chrome.
- [step15-chrome-a..png](screenshots/step15-chrome-a..png): approving a kg-a command from Chrome.
- [step15-chrome.png](screenshots/step15-chrome.png): kg-a reporting that it sent the populations.
- [step15-terminal-b.png](screenshots/step15-terminal-b.png): the coordinator's combined result.
- [step17-delete-test.png](screenshots/step17-delete-test.png): the coordinator refusing to delete `nobel.xlsx`.

## Notes and limits

- Building both graphs cost 114,837 tokens (kg-a 60,501, kg-b 54,336), from `cost.json`.
- graphify warned that both sources were small (~5.7k words) and that a graph may not be needed.
- Per question, a direct read cost 9.0k tokens and the graphs 10.3k, for the same answer, so there is no break-even.
- `graphify query` was cut off (58 of 273 nodes; with `--budget 1500`, 37 of 321) and returned no figures, so Claude read `graph.json` or the converted source instead.
- The countries graph merges nodes by name: there is one Kingston for both Jamaica and Norfolk Island. Jerusalem is linked to both Israel and Palestine, marked AMBIGUOUS.
- The Israel node has 2 neighbours in the countries graph and 10 in the Nobel graph.
- `ByCountry` counts all years, while the `Laureates` sheet starts in 2000.
- The top per-million places rest on 1–3 laureates, and the Faroe Islands are a territory of Denmark. Population dates range from 2022 to 2026.
- Remote Control: the same session was used, and its commands approved, from Chrome.
- Peer test: the coordinator refused to delete `nobel.xlsx` when kg-a asked. The message went through a local pipe on this PC.
