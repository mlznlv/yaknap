# Deployment

Status: proposed installation and operation contract. No package or runnable installation guide is available yet.

## Standalone product

Yaknap is an installable versioned application. Operators choose an independently qualified platform and integrations. No particular virtualization, infrastructure-as-code, repository hosting, observability product or always-open client is required. The initial reference target is a maintained Linux LTS environment with a supervised coordinator, isolated workers and verifier, and separately privileged effect gateway. See [security design](design/security.md). Reference targets are not an exhaustive compatibility claim.

Distribute a verified wheel and locked deployment dependency closure first. Additional packaging formats may follow qualified needs. Platform prerequisites and supported capability matrix belong to release documentation. Installing Yaknap alone neither installs third-party agent harnesses nor authorizes accounts, configures privileged services or enables projects.

## Operator-owned layout

Example logical layout, with paths selected by the operator:

```text
installation/     immutable application and approved extensions
configuration/    trusted operator policy, registry, projects and workflows
state/            durable run database, migration metadata
artifacts/        scoped immutable evidence and checkpoints
```

Credentials use operator-controlled mechanisms, referenced rather than embedded. Separate permissions and identities. Candidate workspaces are disposable and outside these trust roots. Secrets never belong in the public package or example config. Actual execution isolation and service management are deployment concerns, validated by qualification. A container or process alone does not establish a security boundary.

## Intended setup

1. Install an approved version with its dependency closure and optional extensions.
2. Initialize an inactive config; select work sources, workflow, execution environment and policies.
3. Validate schema and effective configuration; run environment/identity/capability diagnostics.
4. Qualify an execution scope, including supported effects and evidence requirements.
5. Explicitly enable authorized dispatch and operate the supervised runtime.
6. Inspect state, pause/resume/cancel and export permitted evidence.

CLI names and flags will be specified by implementation. Do not publish speculative installation commands as working instructions.

## Upgrades and recovery

Separate source integration, release, qualification and activation. Pin the installed version, extensions, platform and configuration. Drain or checkpoint active work and reconcile outstanding effects before upgrade. Back up compatible state and artifact manifest; test migrations and restoration. Keep a recoverable prior deployment. Rollback must reconcile effects already accepted by remote services, not simply replay an old database. Prevent competing coordinators or stale privileged writers from acting on the same work.

A candidate cannot install itself or alter the active trust policy. A release must provide the platform and dependency evidence specified in [dependency policy](dependencies.md). See [runtime design](design/runtime-v1.md) for recovery invariants.
