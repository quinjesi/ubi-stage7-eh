# Cost Guardrail Evidence

**INtern Id:** UBI-2026-0300
**Evidence marker:** UBI-A7-22E2F4AA17E4
**Account:** 861023263505
**Region scope:** Global (Billing and Cost Management console)

This document records the cost guardrails configured **before** deploying the CloudGoat-derived range.
---

## 1. Budget Overview

- Budget name: `UBI TEST 1`
- Budget type: Fixed, cost budget
- Period: Monthly
- Renewal type: Recurring budget
- Start month: Aug 2026
- End date: No expiration
- Budgeted amount: **$5.00 USD**
- Scope: All AWS services (tracks cost from any service in the account)
- Aggregate costs by: Unblended costs
- Health status (post & pre): Healthy
- Thresholds status (post & pre): OK


## 2. Alert Thresholds

Two alerts were configured against **actual** costs.

### Alert #1
- Threshold: 60% of budgeted amount
- Trigger type: Actual
- Dollar equivalent: $3.00 of $5.00
- Notification channel: Email
- Email recipient: estheridang7@gmail.com
- Amazon SNS: Not configured
- Actions attached: 0

### Alert #2 
- Threshold: 80% of budgeted amount
- Trigger type: Actual
- Dollar equivalent: $4.00 of $5.00
- Notification channel: Email
- Email recipient: estheridang7@gmail.com
- Amazon SNS: Not configured
- Actions attached: 1 (Budget Action, see §3)

## 3. Budget Action

An AWS Budgets **Action** was attached to Alert #2 (the 80% / $4.00 threshold) to automatically restrict the lab identity once the cost ceiling is approached.

- Action type: IAM Policy
- Policy applied: `AWSDenyAll` (existing AWS-managed deny-all policy)
- Applied to: IAM user `lab-user`
- Auto-execute on threshold breach: **Yes**
- Alert settings used for action notification: Same as threshold alert (email to estheridang7@gmail.com)
- Tags: None

**Effect:** once actual spend exceeds $4.00 (80% of the $5.00 budget), AWS Budgets automatically attaches `AWSDenyAll` to `lab-user`, blocking all further API calls by that identity regardless of its other IAM policies.

## 4. Configuration Review

Confirmed via the AWS Budgets "Review":

- **Step 1 — Budget:** `UBI TEST 1`, Monthly, Start Aug 2026, no end date, $5.00 fixed amount, no additional tags.
- **Step 2 — Alerts:** Alert #1 at 60% of budgeted amount (actual costs); Alert #2 at 80% of budgeted amount (actual costs).
- **Step 3 — Actions:** Alert #1 has no actions; Alert #2 has Action #1 = IAM Policy (`AWSDenyAll` → `lab-user`, auto-run enabled).
- **Post-creation state:** Budget `UBI TEST 1` listed under Budgets > Overview with Thresholds = OK, Health status = Healthy, 1 action on standby.


**Screenshots supporting this record are retained in /cloud-assessment/budget-screenshots/ folder.**
