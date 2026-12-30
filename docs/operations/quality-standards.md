# Quality standards

| Work | Minimum evidence | Hold when |
| --- | --- | --- |
| Documentation | English prose, working links, status and scope | A proposal reads as approved |
| Research | Primary source, date, limitations and counterexample | A claim cannot be traced |
| Experiment | Consent plan, comparison, stop rule and observations | Outcomes were selected after seeing results |
| Future software | Automated regression checks, dependency review and measured budgets | Performance or compatibility is unknown |
| Future persistent changes | Migration rehearsal, rollback test and recovery owner | A previous save cannot be restored |

The local checker lints heading structure, whitespace and fences, checks inline local links and simple heading anchors, and requires indexed documentation. Review external references and rendered diagrams manually. Never treat passing automation as approval.
