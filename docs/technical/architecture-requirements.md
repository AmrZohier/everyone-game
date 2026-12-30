# Architecture questions

**Under research.** Keep engine, language, storage and hosting choices open. Start by specifying observable behavior.

| Boundary to investigate | Invariant | Measurement |
| --- | --- | --- |
| Identity and local permission | A crossing cannot confer administrative rights | Rejected unauthorized actions |
| World rules and persistence | A committed exchange survives restart exactly once | Lost or duplicate items |
| Presentation and simulation | A delayed display cannot rewrite history | Correction frequency and delay |
| Content and runtime | Turning off an experiment leaves a readable save | Restore time and mismatched records |

Compare a single process with modular boundaries before paying distributed coordination costs. Record hardware, workload, tail latency, memory, storage growth and operator effort. Set performance budgets from measured scenarios before judging feasibility. No benchmark has run.

See [multiplayer](multiplayer.md), [world simulation](world-simulation.md) and [release controls](../operations/release-management.md).
