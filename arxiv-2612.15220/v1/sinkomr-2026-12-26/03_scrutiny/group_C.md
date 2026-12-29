# Group C

### C-01: Synthetic recall

**Check.** Table I averages to 0.9719 and matches Fig. A4. These are synthetic-data results, as the text says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** High
- **Summary:** Recomputed and consistent.

### C-02: Accuracy saturates with data size

**Check.** Fig. A3 shows it for one training run per size. The same nominal 200k setting gives 97.91 % on the common test set and 97.19 % in Fig. A4, so run-to-run or test-set differences of order 0.7 points are larger than the 0.14-point step quoted for 200k to 400k.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** Medium
- **Summary:** Plateau visible; small steps are within run variation.

### C-03: CNN better than MLP in every class

**Check.** Fig. A4 shows it (97.19 % vs 66.85 %). Fig. A3 gives about 71 % for the MLP at 200k, so the MLP value varies by a few points between runs or test sets; the ranking is unaffected. No non-neural waveform baseline is included.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** High
- **Summary:** Large margin in every class.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
