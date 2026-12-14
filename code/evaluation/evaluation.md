# Agent Evaluation Report

- **Requests CSV:** `dataset/marketing_requests.csv` (500 cases)
- **Evaluated Output:** `output.csv`
- **Overall Verdicts:** **500 PASS**, **0 WARN**, **0 FAIL**
- **Clean PASS Rate (excluding WARNs):** **100.00%** (500/500) | **Hard-Check Pass Rate (no FAILs):** **100.00%** (500/500)

## Rubric Summary

| Rubric | PASS | WARN | FAIL |
| --- | ---: | ---: | ---: |
| Contract / Format | 500 | 0 | 0 |
| Evidence | 500 | 0 | 0 |
| Reasoning | 500 | 0 | 0 |
| Decision | 500 | 0 | 0 |

## File-Level Contract Checks

- PASS: Valid UTF-8, LF line endings, exact 8-column header, 100% unique `case_id` coverage.

## Per-Case Verdicts

### `case_36` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-12-16. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_37` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 3 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-10-15. Checked budget conservation ($100.00 allocated + $30.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_38` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-20. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_41` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-12`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-12-12. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_43` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-03-24. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_44` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-16. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_46` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-04-11. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_47` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-10`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-04-10. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_48` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-01-16. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_49` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-05-22. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_50` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-27`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 3 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-01-27. Checked budget conservation ($115.00 allocated + $51.00 unallocated = $166.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_52` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 5 creative rec(s), 1 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-05-22. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_54` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-03-26. Checked budget conservation ($150.00 allocated + $10.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_55` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-08-19. Checked budget conservation ($60.00 allocated + $60.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_57` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-03-15. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_58` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-28`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-08-28. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_59` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-07-24. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_60` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-05-23. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_61` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-09-17. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_62` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-10-07. Checked budget conservation ($62.00 allocated + $63.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_63` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-03-13. Checked budget conservation ($131.00 allocated + $14.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_64` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-27`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-08-27. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_65` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-04-09. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_67` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-06-19. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_68` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-27`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-09-27. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_70` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-09-23. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_71` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-07-16. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_72` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 18 evidence ref(s). Verified 18/18 evidence references against DBs, ownership, and as_of=2026-11-21. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_73` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-10`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-10-10. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_74` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-05-05. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_75` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-01-15. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_76` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-12-11. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (>= 88.0%), and spend caps.

### `case_77` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-08-22. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_78` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-09-25. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_80` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-10-24. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_81` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-06-17. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_82` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-10-06. Checked budget conservation ($110.00 allocated + $15.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_83` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-04-22. Checked budget conservation ($77.00 allocated + $78.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_85` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-10-17. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_86` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-05-07. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_87` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-02`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-06-02. Checked budget conservation ($65.00 allocated + $65.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_88` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-27`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-01-27. Checked budget conservation ($149.00 allocated + $17.00 unallocated = $166.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_89` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-05-16. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_90` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-12-19. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_91` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-04-07. Checked budget conservation ($147.00 allocated + $27.00 unallocated = $174.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_93` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-11-06. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_94` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-05-22. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_99` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-20. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_100` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 3 creative rec(s), 1 comparison(s), 18 evidence ref(s). Verified 18/18 evidence references against DBs, ownership, and as_of=2026-05-05. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_101` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-07-24. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_102` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-02`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 4 creative rec(s), 1 comparison(s), 24 evidence ref(s). Verified 24/24 evidence references against DBs, ownership, and as_of=2026-06-02. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_103` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-01-15. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_106` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-07-18. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_107` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-27`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 1 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-03-27. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_109` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-04-07. Checked budget conservation ($67.00 allocated + $68.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_111` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-11-15. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_112` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-11-20. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_113` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-04-07. Checked budget conservation ($109.00 allocated + $65.00 unallocated = $174.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_114` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-01`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-07-01. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_115` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-12-17. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_116` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-05-23. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_117` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-12`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 0 creative rec(s), 0 comparison(s), 4 evidence ref(s). Verified 4/4 evidence references against DBs, ownership, and as_of=2026-12-12. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_118` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 2 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-11-04. Checked budget conservation ($77.00 allocated + $78.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_119` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-01-13. Checked budget conservation ($65.00 allocated + $65.00 unallocated = $130.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_121` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-09-23. Checked budget conservation ($122.00 allocated + $62.00 unallocated = $184.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_122` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-07-22. Checked budget conservation ($139.00 allocated + $37.00 unallocated = $176.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_123` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-07-25. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_124` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-02-04. Checked budget conservation ($72.00 allocated + $73.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_126` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-02-06. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_127` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-03-13. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_128` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-12-19. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_129` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-02-18. Checked budget conservation ($70.00 allocated + $70.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_131` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-12-20. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_132` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-12-18. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_133` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-01-17. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_134` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-12`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 3 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-12-12. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_135` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-04-09. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_138` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-12-09. Checked budget conservation ($135.00 allocated + $46.00 unallocated = $181.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_139` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-03-24. Checked budget conservation ($80.00 allocated + $80.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_140` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-02-08. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_141` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-07-26. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_142` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-05-09. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_143` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-02-04. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_145` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-09-25. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_147` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-01-17. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_148` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-08-20. Checked budget conservation ($60.00 allocated + $60.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_149` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-08-25. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_150` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-12-17. Checked budget conservation ($97.00 allocated + $28.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_151` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-06-21. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_152` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-05-17. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_153` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-01-13. Checked budget conservation ($153.00 allocated + $43.00 unallocated = $196.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_155` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-06-19. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_156` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-12-17. Checked budget conservation ($97.00 allocated + $28.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_157` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-10-16. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_158` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-06-17. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_160` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-12-13. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_161` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-09-26. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_162` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-04-24. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_164` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-29`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 4 evidence ref(s). Verified 4/4 evidence references against DBs, ownership, and as_of=2026-01-29. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_165` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-10-06. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_166` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-02-07. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_168` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 4 evidence ref(s). Verified 4/4 evidence references against DBs, ownership, and as_of=2026-03-11. Checked budget conservation ($72.00 allocated + $73.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_169` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 3 creative rec(s), 1 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-08-22. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_170` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-10-25. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_171` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-12-18. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_172` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-04-22. Checked budget conservation ($77.00 allocated + $78.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_173` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-19. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_175` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-11-14. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_176` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-28`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-03-28. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_177` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-12-16. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_178` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 2 creative rec(s), 0 comparison(s), 17 evidence ref(s). Verified 17/17 evidence references against DBs, ownership, and as_of=2026-08-22. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_179` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-20. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_180` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-20. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_182` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 3 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-01-13. Checked budget conservation ($133.00 allocated + $63.00 unallocated = $196.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_183` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-12-19. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_184` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-04-25. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_188` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 4 evidence ref(s). Verified 4/4 evidence references against DBs, ownership, and as_of=2026-05-15. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_189` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-11-13. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (>= 82.0%), and spend caps.

### `case_190` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-07-26. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_191` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-07-15. Checked budget conservation ($75.00 allocated + $75.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_192` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-07-16. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_193` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-07-26. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_195` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-05-05. Checked budget conservation ($150.00 allocated + $10.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_196` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-07-04. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_197` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-04-24. Checked budget conservation ($142.00 allocated + $13.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_198` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-07-05. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_199` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-18. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_200` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-07-04. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_201` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-03-25. Checked budget conservation ($115.00 allocated + $45.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_202` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-18. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_205` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-09-15. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_207` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-08-25. Checked budget conservation ($105.00 allocated + $15.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_208` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 0 creative rec(s), 0 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-03-14. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_209` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-01-15. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (>= 80.0%), and spend caps.

### `case_210` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-10-06. Checked budget conservation ($62.00 allocated + $63.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_211` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 0 creative rec(s), 0 comparison(s), 2 evidence ref(s). Verified 2/2 evidence references against DBs, ownership, and as_of=2026-12-19. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_212` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-06-18. Checked budget conservation ($112.00 allocated + $43.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_213` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-10`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-04-10. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_214` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-11-20. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_215` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-07-04. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_216` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-03-26. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_217` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-29`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-08-29. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_218` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-07-05. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_219` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-06-05. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_221` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-11-11. Checked budget conservation ($115.00 allocated + $15.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_222` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-12-19. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_224` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 17 evidence ref(s). Verified 17/17 evidence references against DBs, ownership, and as_of=2026-10-14. Checked budget conservation ($120.00 allocated + $10.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_225` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 4 evidence ref(s). Verified 4/4 evidence references against DBs, ownership, and as_of=2026-05-19. Checked budget conservation ($75.00 allocated + $75.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_226` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 4 evidence ref(s). Verified 4/4 evidence references against DBs, ownership, and as_of=2026-04-26. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_227` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-06-17. Checked budget conservation ($77.00 allocated + $78.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_228` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-02-06. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_229` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-12-13. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_231` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-02-22. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_232` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-07-22. Checked budget conservation ($67.00 allocated + $68.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_233` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-03-11. Checked budget conservation ($171.00 allocated + $44.00 unallocated = $215.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_234` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 0 creative rec(s), 0 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-02-07. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_235` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 4 evidence ref(s). Verified 4/4 evidence references against DBs, ownership, and as_of=2026-01-13. Checked budget conservation ($65.00 allocated + $65.00 unallocated = $130.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_236` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-06-04. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_237` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-12-11. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_238` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-10-14. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_240` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-10`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-10-10. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_241` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-02-20. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_242` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-10-16. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_243` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-06-21. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_244` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-02-21. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_245` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-05-15. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_246` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-10-08. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_247` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-27`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-08-27. Checked budget conservation ($107.00 allocated + $13.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_249` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-06-05. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_250` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-01-16. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_251` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-05-08. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_253` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-12-16. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_254` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-05-05. Checked budget conservation ($80.00 allocated + $80.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_255` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-10`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-04-10. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_256` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-11-18. Checked budget conservation ($95.00 allocated + $25.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_257` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-09-17. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_258` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-10-22. Checked budget conservation ($105.00 allocated + $35.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_260` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-08-19. Checked budget conservation ($60.00 allocated + $60.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_261` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-28`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-01-28. Checked budget conservation ($95.00 allocated + $25.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_263` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-04-07. Checked budget conservation ($67.00 allocated + $68.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_264` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-02-18. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_265` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-05-14. Checked budget conservation ($110.00 allocated + $40.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_266` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 0 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-01-14. Checked budget conservation ($100.00 allocated + $30.00 unallocated = $130.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_267` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-08-21. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_268` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-11-13. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_270` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 1 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-07-25. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_272` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-12-18. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_273` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-20. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_274` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-31`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 4 evidence ref(s). Verified 4/4 evidence references against DBs, ownership, and as_of=2026-01-31. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_275` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 3 evidence ref(s). Verified 3/3 evidence references against DBs, ownership, and as_of=2026-04-26. Checked budget conservation ($130.00 allocated + $25.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_276` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 3 evidence ref(s). Verified 3/3 evidence references against DBs, ownership, and as_of=2026-08-21. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_277` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-11-15. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_281` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 4 evidence ref(s). Verified 4/4 evidence references against DBs, ownership, and as_of=2026-10-06. Checked budget conservation ($62.00 allocated + $63.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_282` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-05-15. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_283` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-28`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-03-28. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_285` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-06-21. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_287` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-05-23. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_288` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-03-15. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_289` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 0 creative rec(s), 0 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-10-09. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_290` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-05-06. Checked budget conservation ($80.00 allocated + $80.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_291` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-05-07. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_293` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-02`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-06-02. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_294` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-03-14. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_295` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-30`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-01-30. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_296` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-06-17. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_297` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-05-08. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_298` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-05-13. Checked budget conservation ($75.00 allocated + $75.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_299` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-10`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-10-10. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_300` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-10-25. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_302` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-07-17. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_303` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-05-15. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_304` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-06-19. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_305` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-29`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-01-29. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_306` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-09-19. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_307` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-03-26. Checked budget conservation ($151.00 allocated + $9.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_308` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-27`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-08-27. Checked budget conservation ($112.00 allocated + $8.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_309` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-11-08. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_311` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-08-25. Checked budget conservation ($60.00 allocated + $60.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_312` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-12-17. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_313` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-01`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-07-01. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_314` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-11-15. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_315` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-07-14. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_316` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 3 decision metric(s), 1 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-02-21. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_317` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-03-14. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_318` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-11-07. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_319` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-11-04. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_320` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-07-14. Checked budget conservation ($140.00 allocated + $10.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_322` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-07-26. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_323` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-29`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-01-29. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_325` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 4 evidence ref(s). Verified 4/4 evidence references against DBs, ownership, and as_of=2026-08-23. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_326` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-04-09. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_327` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-11-17. Checked budget conservation ($60.00 allocated + $60.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_328` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-07-14. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_329` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-05-21. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_330` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-10`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-12-10. Checked budget conservation ($102.00 allocated + $33.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_331` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-11-21. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_332` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-08-19. Checked budget conservation ($105.00 allocated + $15.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_333` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-05-19. Checked budget conservation ($135.00 allocated + $15.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_334` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-10`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-12-10. Checked budget conservation ($102.00 allocated + $33.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_335` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-05-14. Checked budget conservation ($75.00 allocated + $75.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_336` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-09-19. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_337` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-02-21. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_339` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-18. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_340` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 0 creative rec(s), 0 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-02-07. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_342` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 1 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-07-25. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_343` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-03`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-07-03. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_346` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-09-25. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_347` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-11-07. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_348` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-05-13. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_349` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-02-20. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (>= 80.0%), and spend caps.

### `case_350` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-07-05. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_351` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-11-07. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_352` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-03-11. Checked budget conservation ($144.00 allocated + $71.00 unallocated = $215.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_353` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-10-22. Checked budget conservation ($105.00 allocated + $35.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_354` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-01-17. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_355` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-11-14. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_358` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-11-13. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (>= 82.0%), and spend caps.

### `case_359` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-07-18. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_360` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-12-20. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_361` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-11-21. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_362` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-11-07. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_364` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-06-21. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_365` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-05-06. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_366` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-03-11. Checked budget conservation ($72.00 allocated + $73.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_367` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-03`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-06-03. Checked budget conservation ($65.00 allocated + $65.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_370` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 1 comparison(s), 18 evidence ref(s). Verified 18/18 evidence references against DBs, ownership, and as_of=2026-03-25. Checked budget conservation ($80.00 allocated + $80.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_371` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-04-26. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_372` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-07-17. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_374` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-05-13. Checked budget conservation ($170.00 allocated + $37.00 unallocated = $207.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_375` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-02-04. Checked budget conservation ($130.00 allocated + $15.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_376` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-10-23. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_377` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-06-06. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_378` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-07-25. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_379` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-10-08. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_380` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-12-11. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (>= 85.0%), and spend caps.

### `case_382` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-10-23. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (>= 95.0%), and spend caps.

### `case_383` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-11-17. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_384` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-27`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-09-27. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_385` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-10-15. Checked budget conservation ($65.00 allocated + $65.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_386` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-10-21. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_387` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-07-04. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_388` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-11-19. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_389` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-01-15. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (>= 75.0%), and spend caps.

### `case_390` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-07-14. Checked budget conservation ($75.00 allocated + $75.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_391` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-03`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-07-03. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_392` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-02-18. Checked budget conservation ($125.00 allocated + $15.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_393` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-30`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-01-30. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_394` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-06-05. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_395` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-11-21. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_396` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-08-20. Checked budget conservation ($95.00 allocated + $25.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_397` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-05-07. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_398` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 20 evidence ref(s). Verified 20/20 evidence references against DBs, ownership, and as_of=2026-10-07. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_399` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-06-20. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_400` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-08-20. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_401` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-08-19. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_402` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 18 evidence ref(s). Verified 18/18 evidence references against DBs, ownership, and as_of=2026-12-16. Checked budget conservation ($135.00 allocated + $10.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_404` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 3 creative rec(s), 2 comparison(s), 19 evidence ref(s). Verified 19/19 evidence references against DBs, ownership, and as_of=2026-12-16. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_406` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-02-04. Checked budget conservation ($72.00 allocated + $73.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_407` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-12-18. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_408` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-02-08. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_409` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-29`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-01-29. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_411` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-11-20. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_412` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-06-05. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_413` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-05-09. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_414` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 18 evidence ref(s). Verified 18/18 evidence references against DBs, ownership, and as_of=2026-09-23. Checked budget conservation ($143.00 allocated + $41.00 unallocated = $184.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_415` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-12-19. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_416` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-10-21. Checked budget conservation ($125.00 allocated + $15.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_417` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-02-22. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_418` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-05-19. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_419` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-28`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-01-28. Checked budget conservation ($95.00 allocated + $25.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_421` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-02-18. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_422` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-27`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-01-27. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_423` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-09-16. Checked budget conservation ($70.00 allocated + $70.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_424` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-08-22. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_425` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-10-18. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_426` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-12-09. Checked budget conservation ($135.00 allocated + $46.00 unallocated = $181.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_427` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-10-09. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_429` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 0 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-10-23. Checked budget conservation ($0.00 allocated + $140.00 unallocated = $140.00), scope eligibility, secondary limits (>= 94.0%), and spend caps.

### `case_430` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-12-17. Checked budget conservation ($107.00 allocated + $38.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_431` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-02-20. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (>= 84.0%), and spend caps.

### `case_432` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-12-09. Checked budget conservation ($67.00 allocated + $68.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_433` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 1 decision metric(s), 2 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-02-22. Checked budget conservation ($110.00 allocated + $30.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_434` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-09-18. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_435` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-03`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-07-03. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_436` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-12-17. Checked budget conservation ($72.00 allocated + $73.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_437` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-05-08. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_438` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-10`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-04-10. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_440` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-03-13. Checked budget conservation ($138.00 allocated + $7.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_441` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-08-20. Checked budget conservation ($95.00 allocated + $25.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_442` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-02`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-06-02. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_443` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-09-16. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_444` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 3 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-11-18. Checked budget conservation ($95.00 allocated + $25.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_446` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-07-22. Checked budget conservation ($122.00 allocated + $54.00 unallocated = $176.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_447` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-30`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-01-30. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_448` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-10-18. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_449` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-09-26. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_450` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 1 creative rec(s), 0 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-05-08. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_451` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-12-18. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_452` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-05-21. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_453` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-10-18. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_454` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-11-06. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_455` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-11-19. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_456` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-03-26. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_457` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-05-22. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_458` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-12-19. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_459` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-02-22. Checked budget conservation ($110.00 allocated + $30.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_460` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 0 creative rec(s), 0 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-06-20. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_461` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-10-18. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_462` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-12-17. Checked budget conservation ($62.00 allocated + $63.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_463` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-09-24. Checked budget conservation ($97.00 allocated + $28.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_464` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-19. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_465` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 2 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-11-04. Checked budget conservation ($145.00 allocated + $10.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_466` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-12-20. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_467` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-03`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-06-03. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_468` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-06-18. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_469` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-11-08. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_470` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 0 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-07-24. Checked budget conservation ($0.00 allocated + $135.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_471` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-05-16. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_472` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-12-17. Checked budget conservation ($97.00 allocated + $28.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_473` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-11-05. Checked budget conservation ($77.00 allocated + $78.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_474` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-06-20. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_477` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-06-04. Checked budget conservation ($116.00 allocated + $14.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_479` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-07-17. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_480` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-04-08. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_481` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-10-25. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_482` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 1 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-07-22. Checked budget conservation ($67.00 allocated + $68.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_483` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-12-20. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_484` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-09-18. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_485` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_10`, as_of=`2026-08-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-08-23. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_486` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-09-18. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_487` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-27`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-01-27. Checked budget conservation ($60.00 allocated + $60.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_488` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-04-23. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_490` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-04-22. Checked budget conservation ($163.00 allocated + $41.00 unallocated = $204.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_491` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-28`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-08-28. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_492` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-06-18. Checked budget conservation ($77.00 allocated + $78.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_494` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-12-20. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_495` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-08-25. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_497` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-02-08. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_498` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-12-16. Checked budget conservation ($72.00 allocated + $73.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_499` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-03-25. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_500` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-11-11. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_501` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-09-18. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_502` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-31`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-01-31. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_503` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 2 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-10-09. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_505` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-07-15. Checked budget conservation ($110.00 allocated + $40.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_507` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-11-08. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_510` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-29`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 5 evidence ref(s). Verified 5/5 evidence references against DBs, ownership, and as_of=2026-08-29. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_512` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 3 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-12-17. Checked budget conservation ($97.00 allocated + $28.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_513` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_22`, as_of=`2026-07-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-07-24. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_514` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-09-24. Checked budget conservation ($62.00 allocated + $63.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_515` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-05-19. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_516` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-18. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_517` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-05-17. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_518` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_27`, as_of=`2026-05-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-05-07. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_519` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 3 decision metric(s), 2 creative rec(s), 0 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-02-21. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_520` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-06-04. Checked budget conservation ($123.00 allocated + $7.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_521` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-26`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-04-26. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_522` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-09-23. Checked budget conservation ($62.00 allocated + $63.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_523` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-11-17. Checked budget conservation ($105.00 allocated + $15.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_525` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-10-21. Checked budget conservation ($70.00 allocated + $70.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_526` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-10-15. Checked budget conservation ($100.00 allocated + $30.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_528` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-10-17. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_529` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-09-24. Checked budget conservation ($97.00 allocated + $28.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_531` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-10-24. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_532` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-12-16. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_533` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-03-24. Checked budget conservation ($150.00 allocated + $10.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_534` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-29`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-08-29. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_535` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-09-15. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_536` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 17 evidence ref(s). Verified 17/17 evidence references against DBs, ownership, and as_of=2026-10-23. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_537` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-01-14. Checked budget conservation ($100.00 allocated + $30.00 unallocated = $130.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_538` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-12`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 2 creative rec(s), 0 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-12-12. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_539` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_01`, as_of=`2026-01-30`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-01-30. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_541` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-11-14. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_542` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-10-25. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_543` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-11-20. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_544` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-07-15. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_545` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-10-14. Checked budget conservation ($65.00 allocated + $65.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_546` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-12`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-03-12. Checked budget conservation ($107.00 allocated + $38.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_547` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 2 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-06-20. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_548` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-02-06. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_550` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-12-19. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_551` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-10`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-10-10. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_552` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-09-16. Checked budget conservation ($105.00 allocated + $35.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_553` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-11-15. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_554` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 4 evidence ref(s). Verified 4/4 evidence references against DBs, ownership, and as_of=2026-02-06. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_555` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-09-15. Checked budget conservation ($70.00 allocated + $70.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_556` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-12`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-03-12. Checked budget conservation ($107.00 allocated + $38.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_557` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-12-17. Checked budget conservation ($62.00 allocated + $63.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_559` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-12-16. Checked budget conservation ($62.00 allocated + $63.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_561` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-12-19. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_562` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_12`, as_of=`2026-01-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 3 evidence ref(s). Verified 3/3 evidence references against DBs, ownership, and as_of=2026-01-17. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 20.0%), and spend caps.

### `case_565` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-28`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 1 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-08-28. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_567` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-11-05. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_568` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-16. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_569` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-12-16. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_570` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-06-04. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_571` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-12-09. Checked budget conservation ($67.00 allocated + $68.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_572` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-27`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-08-27. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_573` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-02-08. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_574` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-05-14. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_575` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-05-14. Checked budget conservation ($110.00 allocated + $40.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_576` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-04-08. Checked budget conservation ($67.00 allocated + $68.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_577` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-20. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_578` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-10-21. Checked budget conservation ($70.00 allocated + $70.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_579` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_05`, as_of=`2026-02-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-02-20. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_580` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-05`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-07-05. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_581` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-12-18. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_582` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-05-23. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_584` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-03-25. Checked budget conservation ($115.00 allocated + $45.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_585` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-07-15. Checked budget conservation ($110.00 allocated + $40.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_586` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-04-24. Checked budget conservation ($139.00 allocated + $16.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_587` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-04-11. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_588` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-09-25. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_589` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-12-17. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_590` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-29`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-08-29. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_591` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-18`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 0 creative rec(s), 2 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-06-18. Checked budget conservation ($112.00 allocated + $43.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_592` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-04-22. Checked budget conservation ($147.00 allocated + $57.00 unallocated = $204.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_593` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-11-14. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_595` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-05-21. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_596` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-27`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-03-27. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_597` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_02`, as_of=`2026-12-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-12-16. Checked budget conservation ($62.00 allocated + $63.00 unallocated = $125.00), scope eligibility, secondary limits (<= 6.0%), and spend caps.

### `case_598` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_07`, as_of=`2026-05-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 18 evidence ref(s). Verified 18/18 evidence references against DBs, ownership, and as_of=2026-05-13. Checked budget conservation ($142.00 allocated + $65.00 unallocated = $207.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_599` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_13`, as_of=`2026-04-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-04-09. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_600` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-09-15. Checked budget conservation ($130.00 allocated + $10.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_601` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_03`, as_of=`2026-06-06`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-06-06. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_602` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_28`, as_of=`2026-08-28`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-08-28. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_603` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-12-19. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_604` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-21`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-05-21. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_605` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_15`, as_of=`2026-12-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 1 comparison(s), 7 evidence ref(s). Verified 7/7 evidence references against DBs, ownership, and as_of=2026-12-17. Checked budget conservation ($107.00 allocated + $38.00 unallocated = $145.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_606` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_11`, as_of=`2026-12-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 8 evidence ref(s). Verified 8/8 evidence references against DBs, ownership, and as_of=2026-12-20. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_607` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-08`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-11-08. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_608` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-03-14. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_609` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 6 evidence ref(s). Verified 6/6 evidence references against DBs, ownership, and as_of=2026-11-11. Checked budget conservation ($65.00 allocated + $65.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_610` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_26`, as_of=`2026-06-19`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-06-19. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_611` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_29`, as_of=`2026-10-09`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 4 decision metric(s), 1 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-10-09. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_612` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_06`, as_of=`2026-03-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-03-13. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_613` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_24`, as_of=`2026-02-07`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-02-07. Checked budget conservation ($145.00 allocated + $0.00 unallocated = $145.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_614` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_04`, as_of=`2026-12-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 2 decision metric(s), 1 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-12-11. Checked budget conservation ($135.00 allocated + $0.00 unallocated = $135.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_617` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_20`, as_of=`2026-09-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 4 creative rec(s), 0 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-09-24. Checked budget conservation ($125.00 allocated + $0.00 unallocated = $125.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_618` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_09`, as_of=`2026-03-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-03-24. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_619` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-01`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-07-01. Checked budget conservation ($80.00 allocated + $80.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_620` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_14`, as_of=`2026-09-16`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 0 comparison(s), 15 evidence ref(s). Verified 15/15 evidence references against DBs, ownership, and as_of=2026-09-16. Checked budget conservation ($105.00 allocated + $35.00 unallocated = $140.00), scope eligibility, secondary limits (<= 5.0%), and spend caps.

### `case_621` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 3 creative rec(s), 0 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-11-17. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_622` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-15`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-10-15. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_624` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_25`, as_of=`2026-07-17`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 9 evidence ref(s). Verified 9/9 evidence references against DBs, ownership, and as_of=2026-07-17. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_625` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 13 evidence ref(s). Verified 13/13 evidence references against DBs, ownership, and as_of=2026-04-24. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_626` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-03`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-07-03. Checked budget conservation ($160.00 allocated + $0.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_627` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-13`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-11-13. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_628` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_18`, as_of=`2026-07-01`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 2 creative rec(s), 2 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-07-01. Checked budget conservation ($150.00 allocated + $10.00 unallocated = $160.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_629` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-23`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-04-23. Checked budget conservation ($77.00 allocated + $78.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_631` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_21`, as_of=`2026-10-14`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 2 allocation(s), 3 decision metric(s), 1 creative rec(s), 1 comparison(s), 16 evidence ref(s). Verified 16/16 evidence references against DBs, ownership, and as_of=2026-10-14. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_632` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_17`, as_of=`2026-04-25`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-04-25. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 18.0%), and spend caps.

### `case_634` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_08`, as_of=`2026-11-04`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-11-04. Checked budget conservation ($155.00 allocated + $0.00 unallocated = $155.00), scope eligibility, secondary limits (<= 8.0%), and spend caps.

### `case_635` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_30`, as_of=`2026-11-11`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 0 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-11-11. Checked budget conservation ($130.00 allocated + $0.00 unallocated = $130.00), scope eligibility, secondary limits (<= 12.0%), and spend caps.

### `case_638` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-05-22. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_639` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_16`, as_of=`2026-05-22`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 1 creative rec(s), 1 comparison(s), 14 evidence ref(s). Verified 14/14 evidence references against DBs, ownership, and as_of=2026-05-22. Checked budget conservation ($150.00 allocated + $0.00 unallocated = $150.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_640` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 11 evidence ref(s). Verified 11/11 evidence references against DBs, ownership, and as_of=2026-11-20. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_641` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_19`, as_of=`2026-11-20`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 2 comparison(s), 12 evidence ref(s). Verified 12/12 evidence references against DBs, ownership, and as_of=2026-11-20. Checked budget conservation ($120.00 allocated + $0.00 unallocated = $120.00), scope eligibility, secondary limits (<= 10.0%), and spend caps.

### `case_642` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 2 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-10-24. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.

### `case_643` — **PASS**
- **Grades:** Evidence=`PASS` | Reasoning=`PASS` | Decision=`PASS` | Format=`PASS` (campaign=`campaign_23`, as_of=`2026-10-24`)
- **Reason:** All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed.
- **Relevant Steps:** Parsed 1 allocation(s), 2 decision metric(s), 0 creative rec(s), 1 comparison(s), 10 evidence ref(s). Verified 10/10 evidence references against DBs, ownership, and as_of=2026-10-24. Checked budget conservation ($140.00 allocated + $0.00 unallocated = $140.00), scope eligibility, secondary limits (<= 2.0%), and spend caps.
