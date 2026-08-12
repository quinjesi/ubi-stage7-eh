# Continuity Record

**Project id:** EH-A3
**intern:** UBI-2026-0300

---

## 1. Previous-Stage Reused Component

**Reused from Stage 6:** None of the Stage 6 code is directly imported or used in this stage attack chain. 

- **Runtime Discovery:** The methodology of discovering active resources in a live environment (in Stage 6, open ports and network services; in Stage 7, enumerating IAM roles, trust policies, inline policies, and effective permission).
- **Evidence Ledger:** The structured approach to preserving raw command outputs and maintaining a clear directory of raw artifacts (adapted to `cloud-assessment/`, `enumeration/`, and root JSON files such as `cloudtrail-events.json` and `residual-checks.json`).

**Reason for non-reuse:** Stage 7 operates exclusively within an AWS IAM and CloudTrail environment. The execution environment, command set, and validation logic are fundamentally different.

---

## 2. Interface Consumed

**Stage 7 consumes:** The dedicated AWS lab account credentials (via `AWS_PROFILE=deployer, lab-user`) and the supplied Terraform source. No artifacts from Stage 6 are required.

---

## 3. Prior Raw-to-Result Provenance

Stage 7 maintains its own evidence trail:
- `cloudtrail-events.json`: Full CloudTrail audit log capturing the decisive management events 
- `attack-path.json`: Machine-readable graph of the 4-edge privilege escalation.
- `escalation/out.json`: The actual Lambda response containing the flag.
- `teardown/teardown-proof.txt`: Comprehensive proof of all residual checks, trail deletion, and bucket cleanup.

---

## 4. Incompatible Changes

None. Stage 7 is a standalone AWS IAM assessment project.

---

## 5. Handoff to Next Stage (Stage 8)

Stage 8 receives the following two artifacts from this project:

- **Identity-Path Graph:** `attack-path.json` – a machine‑readable edge‑graph documenting each privilege escalation step.

- **Cleanup Model:** `residual-inventory.sh` – a reusable, multi‑service residual‑check script that demonstrates how to verify zero billed resources remain.


