# Interview guide
Practice explaining the implementation, then reproduce it yourself. Do not present this fictional engagement as employer experience.

1. **Why did contribution fall?** Reconcile revenue change minus cost change minus loss change; see executive report.
2. **Why not call contribution net profit?** Funding, tax and other expenses are absent.
3. **What is the fact grain?** One customer-month, enforced by composite primary key.
4. **How do you prevent double counting?** Join facts to unique customer dimension; keep aggregate marts separate.
5. **Why LAG?** Compare prior year or prior 12 months without self joins.
6. **Why DENSE_RANK?** Rank segment/product contribution with equal ranks for ties.
7. **How is rolling contribution calculated?** Three-row window on contiguous monthly aggregates.
8. **What is retention?** Active-at-start cohort divided by initial cohort; not acquisition-adjusted.
9. **How would you validate the data?** Reconcile totals, check orphan and duplicate keys, negative values and post-exit records.
10. **How would you scale?** Partition by month in a warehouse, incremental models, query plans and data contracts.
11. **How would you prove retention impact?** Randomised pilot, predefined outcome and confidence interval, incremental net benefit.
12. **How do you prioritise?** Compare expected benefit, effort, risk and confidence; agree owners and review dates.
13. **How would you handle conflicting KPI definitions?** Document grain and numerator/denominator, obtain Finance and Risk agreement.
14. **How would you present to executives?** Lead with decision and contribution bridge, then risks and actions.
15. **What are the limitations?** Synthetic assumptions, closed cohort, one product, no causal or statutory claims.

## Practice tasks
Add regional drill-down; calculate cost per active customer-month; write a SQL reconciliation for cohort exits; add tests for a deliberately corrupted input; design a retention experiment. For behavioural interviews, use genuine personal examples and describe this repository separately as practice.
