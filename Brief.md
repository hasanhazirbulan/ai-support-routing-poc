# Alder Lane | Support routing pilot

**Decision requested** — Authorize a limited evaluation of queue suggestions for English-language support tickets. Alder Lane is a fictional online retailer. All volumes, costs and workflow details are assumptions for discovery.

## The problem

A shopper writes “Waiting for refund after return.” An agent skimming the inbox sees “return” and sends the ticket to Returns. That team can confirm the parcel arrived, but only Billing can trace the refund. The shopper waits through another handoff. The operations manager has to balance the time spent reading every message against the cost of those mistakes.

At an assumed 12,000 tickets a month, even ten seconds per message represents 33 hours of staff time. We don’t yet know how much of that time is recoverable. Before a pilot, measure the interval from first opening a ticket to assigning the correct queue, including downstream corrections. Separate active handling from time spent waiting in the queue.

## Proposed workflow

An agent sees a suggested destination beside each new message and can accept or override it. Delivery owns parcel tracking, Returns owns exchanges and damage, Billing owns payments and refunds, and Account handles access. Ambiguous, sensitive and unsupported cases stay with a human. The pilot excludes replies, refunds and account changes.

## What would justify expansion?

The support lead owns queue definitions and disputed labels. Engineering owns reliability and audit logs. Finance validates whether recovered hours reduce overtime or absorb growth. Start in shadow mode. Proceed to assisted routing only after an independent quality review. Expand if net handling time improves, repeat transfers stay flat or fall, and realized capacity covers all costs. The base case assumes 40 seconds saved per assisted ticket. Below 15.2 seconds the first year loses value at 70% adoption.
