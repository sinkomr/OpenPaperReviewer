# Group E: System-level simulation

### E-01: MP-SGD accuracy

**Check.** Table II, three seeds; a plausible value for a 784-256-128-10 MNIST network. It is a simulation result and was not reproduced.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Summary:** The simulated 97.0 ± 0.1 % for both chips is reported as such; code is not available.

### E-02: Simulated accuracy gain

**Claim (verbatim).** "In simulated MNIST training, this raises the accuracy of an analog SGD implementation with state-aware drivers by 13 percentage points" (Sec. IV)

**Internal evidence.** 82.0 − 69.0 = 13.0. The fitted curves are those of Fig. 6(b), whose 450 °C version includes a long dead range (D-07). The noise parameters are taken equal for both chips, although the measured cycle-to-cycle values differ (below 1 % against 2.3 %). The "real" values (dw_min_dtod 0.494, w bounds 0.11) are not traced to measurements. Seeds: 3; the meaning of ± is not given. The text says weights update "at each training example" with batch size 64.

**Literature.** In the toolkit, device parameters are set by the user [C-006].

**Alternatives.** The gap may mostly reflect pulses spent in the dead range of the 450 °C sweep.

**Standard practice.** Derive parameters per chip and match windows (P-17).

**Strongest reading.** With these fitted shapes and equal assumed noise, the simulated 500 °C curve trains better by 13 points.

**Defence pass (Phase 7).** Sec. III-D states openly that noise is held equal to isolate the curve shape, and the claim is explicitly about simulation. That answers the noise point as a design choice, but not the dependence of the fitted shapes on the voltage windows (D-07), on which the 13 points and "this raises" rest. Severity stays Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II; paper: Fig. 6(b); C-006
- **Would settle it:** Rerun with matched windows and per-chip measured variability.
- **Summary:** The 13 points follow from Table II, but depend on the unmatched voltage windows and on equal, untraced noise parameters.

### E-03: Processing to system performance

**Claim (verbatim).** "Small changes in processing conditions therefore propagate directly to system-level performance" (Sec. IV)

**Internal evidence.** Two chips, one per temperature; MP-SGD shows no difference (97.0 % both). The effect appears only in SGD, with the reservations of E-02.

**Literature.** Not needed.

**Alternatives.** Chip-to-chip variation or window choice.

**Standard practice.** Replicate chips (P-11).

**Strongest reading.** Differences in update-curve shape can change simulated analog SGD accuracy; MP-SGD is insensitive here.

**Defence pass (Phase 7).** Sec. III-D reports that MP-SGD gives 97 % for both chips and says processing "can significantly impact" performance. The Summary drops that scope ("propagate directly"), and this is the paper's closing conclusion, so it must be weakened: Major stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II; paper: Sec. III-D
- **Would settle it:** Several chips per temperature with matched windows.
- **Summary:** One chip per temperature and one simulation with window-dependent input do not establish the general link.

### E-04: Trade-off illustrated

**Check.** As an illustration the statement is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II
- **Summary:** Table II presents the described simulations; the strength of the trade-off is judged in E-02.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
