# Architecture

## System overview

Trace one user action from input through processing and storage to the result. Name the components involved and any external services. Link major choices to [decisions](DECISIONS.md).

## Data and access

What data is stored, where, for how long, and who can read or change it? Identify any sensitive fields and recovery needs.

## Development and delivery

- **Stack** — Record selected tools, versions and package manager.
- **Configuration** — Document variable names, purpose and safe local defaults. Keep secrets out of version control.
- **Local workflow** — Keep verified setup and test commands in the [README](../README.md).
- **Deployment** — Describe the target, cost assumptions, health check and rollback procedure when applicable.
