# Group E: Scaling and order of percolation

Re-read: p. 3 (scaling section), Fig. 3 and inset, SM VI (Eqs. S6-S12, Table S1), p. 4 discussion, Conclusions, note [91]. Reviewer calculation: GEM curves (Eq. 1, t = 2.25, h = 4.7e-4) with pc from 0.38 to 0.62 were put through the Fig. 3 procedure (pc defined by sigma~ = sqrt(h); x = (p - pc) h^{-1/2.6}; y = sigma~ h^{-1/2}).

### E-01: sigma~(pc) ~ sqrt(h) in 2D

**Check.** Straley [C-005] states that a 2D dual transformation gives s = t and u = 1/2 for the 2D bond problem, which is what sigma~(pc) ~ sqrt(h) requires; Efros and Shklovskii [C-004] supply the finite-contrast framework. The value t = s ~ 1.3 attributed to [77] was not visible at abstract level [C-006] but is not needed for u = 1/2.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Scaling collapse observed

**Check.** Fig. 3 shows all 14 curves on one line for x in [-1, 1], and the inset shows reasonable overlap over the whole range. As a description of the plot the claim holds. What the collapse can and cannot show is judged in E-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: The collapse indicates critical percolation

**Claim (verbatim).** "The Efros-Shklovskii-Straley scaling collapse of the data indicates a critical percolative transition, despite the hysteresis." (Abstract; p. 4)

**Internal evidence.** Four features of the construction limit what Fig. 3 can test (P-23, A-2). (1) All curves share essentially one h (~4.7e-4, "slightly dependent" on rate), so the h-dependence of the scaling form, which is its content, is never probed; the factors h^{-t/(t+s)} and h^{-1/(t+s)} are constant rescalings. (2) pc for each curve is defined by sigma~(pc) = sqrt(h), so every curve passes through (x, y) = (0, 1) by construction. (3) t = s = 1.3 are fixed at 2D values, not fitted, and no sensitivity to them is shown. (4) The window |x| <= 1 is |p - pc| <~ h^{1/2.6} ~ 0.05 (recomputed), within which a smooth curve is nearly linear in log sigma~. The collapse therefore tests only that the curves have similar local slope at their sqrt(h) crossing. Reviewer calculation: GEM curves with t = 2.25 and pc from 0.38 to 0.62, put through the same procedure, give y(x = -1) = 0.53-0.55 and y(x = +1) = 1.82-1.90, a collapse within ~4%. A family of curves with a non-percolation exponent collapses as well, so the collapse does not discriminate.

**Literature.** Efros-Shklovskii [C-004] and Straley [C-005] provide the scaling form; their content lies in the joint dependence on (p - pc) and h.

**Alternatives.** Any family of similarly shaped sigmoids, including the symmetric-shift alternative of D-02, collapses under this procedure. The paper itself notes that with finite h "there are no singularities" (p. 3).

**Standard practice.** Vary the scaling field (here h, e.g. through films of different contrast or through temperature) or fit exponents and pc with uncertainties and show the collapse degrades for wrong values (CL-PHASE-TRANSITIONS 5). Needed for a tier-3 claim.

**Strongest reading.** The curves are consistent with, but do not test, 2D percolation scaling in a narrow window around their sqrt(h) crossing.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 3 definitions, Eq. 1; C-004; C-005
- **Would settle it:** a collapse across samples or conditions with substantially different h, with t, s and pc fitted and their uncertainties reported.

### E-04: The collapse rules out first-order percolation

**Claim (verbatim).** "The observed scaling collapse seems to rule out first-order percolation; the hysteresis-like curves [e.g., Fig. 2] probably only indicate different pathways for the forward and the backward transitions." (Conclusions)

**Internal evidence.** The only evidence is the collapse (E-03), which does not discriminate between exponents and is built at a single finite h at which no transition, continuous or discontinuous, can be sharp. The "different pathways" reading inherits the open alternatives of B-03.

**Literature.** The first-order percolation scenario it addresses [C-013] predicts abrupt percolative transitions; a test would need data near h -> 0, which a finite-contrast collapse cannot reach.

**Alternatives.** Rounded first-order percolation at finite h, and measurement lag (B-03), are not excluded.

**Standard practice.** As E-03.

**Strongest reading.** The data show no abrupt step in sigma~(p) at the measured contrast; the order of the underlying percolation is not determined.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 3, Conclusions; C-013
- **Would settle it:** as for E-03, plus the behaviour of sigma~(p) as h is reduced.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none outside the group
- Registry changes made in this phase: none
