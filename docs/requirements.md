# Business requirements
Sponsor: fictional retail banking executive committee. Owner: analytics manager. Decision: prioritise cost, retention and credit-loss investigations.

| Requirement | Acceptance criterion |
|---|---|
| Annual performance | Revenue, cost, credit loss and contribution reconcile to monthly facts |
| Segment profitability | Segment/product contribution reconciles to annual total |
| Retention | Closed cohort active-at-start divided by initial cohort; exits counted once |
| Quality | No orphan, duplicate, negative or post-exit records |
| Reporting | CSV marts with documented grain and units; repeatable seed |

Out of scope: statutory accounts, causal attribution, acquisition, real customer data, live deployment. Finance owns KPI definitions; Risk validates loss assumptions; Operations owns cost investigation; Product owns retention experiments. Proposed delivery: agree definitions week 1, validate marts week 2, review findings week 3, agree pilot and monitoring week 4. Risks: misleading synthetic assumptions, aggregation errors, unsupported benefit claims. Sign-off is simulated, not actual stakeholder approval.
