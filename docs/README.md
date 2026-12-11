# Results

One page per area: pretraining.md, evals.md, inference.md, and so on. Each page is a single table, newest row first:

| Experiment | Metric | Value (95% CI) | Seeds | Command | Commit | Date |
| --- | --- | --- | --- | --- | --- | --- |

Rules:

- Value is the mean over seeds. The CI is a bootstrap over seeds, or over eval examples for a single-run eval. Single-seed rows are marked n=1.
- Command runs from a clean checkout of Commit and prints Value.
- Metric is the one named in the experiment's pre-registration. Other metrics go in their own rows.
- Baselines use the same seeds, data and tuning budget as the method they are compared with.
- A row that later fails to reproduce stays, with "did not reproduce" and the date appended.
