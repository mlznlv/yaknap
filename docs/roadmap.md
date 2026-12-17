# Roadmap

Status: proposed public capability milestones, not implemented features. Issues own execution status.

| Milestone | Outcome | Acceptance |
| --- | --- | --- |
| Foundation | Installable core, versioned contracts and configuration | Reproducible wheel; dependency and compatibility evidence; inactive default |
| Runtime | Durable bounded workflows, admission and capacity | Two distinct configured workflows; exact state and recovery evidence |
| Extensibility | Registered integrations and separately packaged extension | New compatible implementation works without core edits; contract and import-boundary tests |
| Execution | Qualified isolated agent and deterministic step capabilities | Config-only roles, bounded resource waits, typed outcomes and negative security tests |
| Delivery | Verified outcomes and policy-controlled effects | Trusted independent evidence; no unauthorized or duplicate effects; qualified approval policy |
| Operation | Multi-project scheduling, operator controls and observability | Fair capacity handling, current state and durable history, tested upgrade and restore |
| Evolution | Additional qualified capabilities, execution patterns and platforms | Compatibility matrix and measured need; versioned migration and rollback |

The first release may support a bounded subset of these capabilities. Do not infer universal integration support, arbitrary graphs or automatic delivery from the design. Distributed coordination, hosted service and additional execution patterns require evidence and reviewed design.

See [architecture](architecture.md), [implementation sequence](implementation-v0.1.md) and [dependency policy](dependencies.md).
