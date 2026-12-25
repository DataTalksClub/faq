---
id: bbf4cc6dce
question: My judge pass rate is almost zero (e.g., 1 of 200 PASS). Is my run broken?
sort_order: 13
---

Not necessarily—your run can be working even if the judge verdicts are almost all `RETRY`. In this course’s evaluations, common reasons for failures are usually content-constraint violations or prompt mismatch, such as:

- Disallowed text/logos/markings: e.g., the generated image contains a small signature-like scribble or other lettering in a corner, even if the prompt said “no signatures”.
- Age/person details that contradict the brief: e.g., if the child looks much younger than the target age, or if you included the child’s age in a way that leads the model to render an age-inconsistent result.

What to do:
1. Open a rejected sample and inspect it for the exact “Must not show” items from your brief (lettering, logos, signatures, etc.).
2. Check whether you accidentally introduced required/forbidden details in the prompt (for example, putting the child’s age in the prompt when the brief implies a different constraint).
3. Run again only after you adjust the brief/prompt to comply with the “Must not show” rules; don’t loosen the brief just to increase PASS rates.
4. If your homework requires honest reporting, report your measured pass rate in your write-up (and note if it’s below your own minimum), even if the low pass rate indicates quality/compliance issues.

If you want, test whether a different prompt/brief phrasing removes the specific triggering artifacts you found in the rejected examples.