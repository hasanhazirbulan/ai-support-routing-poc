# Alder Lane | Integration plan

## Boundary of this demo

Run both services on loopback only. There is no application authentication. Only synthetic sample IDs and four queue choices are accepted. The local UI calls FastAPI. Its review endpoint appends a sample ID, queue and timestamp to SQLite or Postgres. The comparison command is the only path to external models. No help desk is connected.

## Proposed production flow

1. Place the UI behind corporate OIDC with MFA. Validate signature, issuer, audience, expiry and tenant in the API. Agents can review assigned tickets, supervisors can adjudicate, analysts see aggregates only. Use short-lived service credentials between services.
2. Verify the help desk webhook signature and timestamp. Deduplicate on tenant, ticket and version. Fetch the minimum message text with a read-only service account. Strip attachments, quoted threads, addresses, payment details and identifiers. Route failed redactions to manual review.
3. Send sanitized text to the approved classifier through a private worker. Treat input as untrusted data. Allow only the four labels, with no tool access. Use a two-second deadline and fall back to the manual queue for timeout, unsupported intent, invalid output or provider outage.
4. Show the suggestion to an agent. Only after confirmation, use a separately scoped queue-update credential and check ticket version before writing. Record pseudonymous ticket ID, actor, model version, latency, decision, override and timestamp in Postgres. Use unique event IDs to prevent repeated writes.
5. Use migrations under a separate owner, least-privilege runtime roles, tenant isolation, encrypted backups and tested restores. Require TLS, managed disk encryption and a secrets manager. Keep raw text out of logs. Propose 30-day decision retention with deletion jobs and backup expiry, subject to customer approval.

## Security review and release

Provider use requires approval of data region, retention, training terms and subprocessors. Keep the local route enabled until review closes. Test forged webhooks, cross-tenant access, replay, prompt injection, redaction misses, timeouts and duplicate confirmations in staging. Block rollout on any data exposure. Alert on errors, queue drift, transfer rates and spend. A feature flag must disable suggestions and writes immediately while preserving manual intake. The operations lead owns rollback and incident escalation.

The optional runner uses [OpenAI Chat Completions](https://platform.openai.com/docs/api-reference/chat/create) and [Anthropic Messages](https://platform.claude.com/docs/en/api/messages/create). Confirm supported models, prices and data controls before use.
