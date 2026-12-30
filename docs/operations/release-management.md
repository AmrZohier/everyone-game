# Proposed release policy

World events should be ordinary state changes under existing rules. A new treaty can change history without a client download. A change to how treaties work may require versioned software and migration.

```mermaid
flowchart LR
    A[Continuous submissions] --> B[Weekly triage]
    B --> C[Design review]
    C --> D[Isolated experiment]
    D --> E[Integration checks]
    E --> F[Human release decision]
    H[Emergency fix] --> E
    F --> G[Staged rollout]
    G --> I[World simulation]
    I --> J[Events and saves]
    J --> I
```

Initially allow at most three active experiments. Once playable software exists, consider optional weekly experimental builds and at most one regular stable release per month. Emergency fixes may bypass the calendar with focused testing and independent review.

Track dependencies and compatibility across modules. Keep experiments behind removable feature flags. Rehearse save migration on copies and test restoration before rollout. Pause on corruption, unexplained divergence or budget overruns. Restore a compatible snapshot and reconcile subsequent events before reopening. Review generated changelogs for omissions and spoilers.

Revisit the cadence using queue age, reviewer workload, failures and recovery time. No deployment automation is authorized.
