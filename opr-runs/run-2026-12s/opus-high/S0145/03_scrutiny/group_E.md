# Group E: Interpretation and Landau model

### E-01: the DFT inversion is consistent with the experiment

**Claim (verbatim).** "This behavior is consistent with the experiment [Fig. 4 (a)]." (p. 4)

**Internal evidence.** Sign: Fig. 5(b) and Fig. 4(a) agree in sign for both branches; Table I agrees for compression only (D-06). Strain scale: the DFT has no points between 0 and ±1%, the change is a step completed by 1% and flat beyond (+59% and −25% relative to 1.98 µB), while the experiment spans 0.03–0.25% with a graded change (−22%, +14% at 0.25%). With no DFT point inside the measured range, the model's prediction at |ε| ≤ 0.25% is unknown: if the step lies between −1% and −0.25%, the model predicts no change at all in the measured range. Magnitude: converted to magnetisation (4 f.u. per (5.69 Å)³), the model gives ≈ 4.0 × 10^5 A/m at 0% and ≈ 6.3 × 10^5 A/m under compression, versus the measured 1.02 × 10^6 and 1.17 × 10^6 A/m. The measured Ms is 2.5 times the model's zero-strain value and above even its compressed value. Strain type: experiment uniaxial in-plane on an amorphous film; DFT "uniaxial" (Fig. 5) or "epitaxial" (Table I), unspecified.

**Literature.** Not applicable.

**Alternatives.** Agreement in sign alone has a 50% prior for a two-sign outcome; the model and the data disagree in absolute moment, strain scale and functional form.

**Standard practice.** Compare in the measured strain range and in absolute units, with the model's uncertainty (P-15, P-16, P-17).

**Strongest reading.** The model's total moment changes with strain in the same direction as the measured Ms. Magnitude, strain scale and absolute moment do not agree.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** C-01, D-02, D-05, D-06
- **Basis:** paper: Fig. 5(b); paper: Fig. 4(a); paper: Table I; paper: p. 4 (lattice parameter 5.69 Å)
- **Would settle it:** DFT points at ±0.03, ±0.12 and ±0.25% strain, of the strain type used experimentally, with the result converted to A/m.
- **Summary:** Only the sign agrees. The DFT change is a step at ≥ 1% strain with no points in the measured range, and the model moment is 2.5 times below the measured Ms.

### E-02: the response originates from exchange vs crystal-field competition in an inverse-Heusler-like environment

**Claim (verbatim).** "First-principles calculations reveal that this unconventional response originates from a strain-induced competition between exchange splitting and crystal-field effects in an inverse-Heusler-like local environment created by Al enrichment." (abstract)

**Internal evidence.** The chain is: (i) the films have inverse-Heusler-like local order, not shown (A-06); (ii) the ordered Al2CoFe cell represents them, asserted (D-02); (iii) the model's moment rises under compression by a Co sign change, shown as a step between solutions whose energies are not compared (D-05, D-07), with tensile suppression contradicted by Table I (D-06); (iv) the mechanism is exchange vs crystal-field competition, argued from an unseen PDOS with no splitting quantified (D-12); (v) the model matches the data, in sign only (E-01). The Landau construction (Eqs. 1–7) is explicitly "not fitted to the DFT data" (p. 5), so it does not add evidence for the mechanism. "Reveal" and "originates" are causal claims about the films; what is shown is a property of one model.

**Literature.** None cited for the mechanism in Al-rich Co–Fe–Al.

**Alternatives.** Artefacts or sample variation in Ms (C-01); a magnetovolume effect of the amorphous alloy unrelated to Heusler-like order; strain-dependent oxidation or interface effects at the Ta and Cu interfaces of a 25 nm film. None is tested.

**Standard practice.** For a tier-3 causal mechanism: element-resolved moments in the films (XMCD at Co and Fe L edges under strain) to test the predicted Co reversal; a local-structure probe; DFT in the measured strain range with configuration energies (P-12, P-13, P-28).

**Strongest reading.** In one ordered Al2CoFe DFT+U model, a Co moment that turns parallel to Fe at ≥ 1% compression raises the total moment, matching the sign of the measured Ms change. This is a candidate mechanism, not a demonstrated origin.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** A-06, C-01, D-02, D-05, D-06, D-07, D-12, E-01
- **Basis:** paper: abstract; paper: p. 4; paper: p. 5 (coefficients not fitted); paper: Table I; paper: Fig. 5(b)
- **Would settle it:** XMCD at the Co and Fe L edges of the film under ±0.25% strain, testing whether the Co moment reverses relative to Fe.
- **Summary:** One ordered model offers a candidate mechanism that matches only the sign of the data; the films' local order, the configuration energies and the exchange–crystal-field competition are not shown.

### E-03: a sublattice-dependent state with strain-induced reconfiguration of Co and Fe moments

**Claim (verbatim).** "This leads to a highly sensitive, sublattice-dependent magnetic state, consistent with a strain-induced reconfiguration of Co and Fe moments." (abstract)

**Internal evidence.** In the model, the Co moment changes sign and the Fe moment changes by 30–45% between 0% and ±1% (Table I), so the model state is sublattice-dependent and strain-sensitive. In the films, only the total Ms is measured; no element-resolved data exist. The data are "consistent with" the model only in the sense of E-01.

**Literature.** Not applicable.

**Alternatives.** As for E-02.

**Standard practice.** An element-resolved measurement (XMCD) to test sublattice reconfiguration (P-13).

**Strongest reading.** The DFT model has a strain-sensitive, sublattice-dependent state; that the films do is untested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** D-02, D-07, E-01
- **Basis:** paper: Table I; paper: Fig. 4(a) (total Ms only)
- **Would settle it:** XMCD of the films under strain.
- **Summary:** True of the model; the films' sublattice moments are not measured, so the reconfiguration in the films is untested.

### E-04: a one-order-parameter Landau theory cannot capture it

**Check.** True for the DFT result, a sign change of one sublattice moment needs two order parameters. But the measured observable, the total Ms, rising under compression and falling under tension, is captured by a single order parameter with a(ε) = a0 + αε and α > 0 (M² = −a/b decreases as ε increases). The two-sublattice model is motivated by the DFT, not by the data (calculation).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; paper: Eqs. (1)–(2)
- **Would settle it:** An element-resolved measurement showing that the experiment needs two order parameters.
- **Summary:** Correct for the DFT sublattice sign change, but the measured total-Ms inversion alone fits a one-order-parameter theory with the opposite-sign strain coefficient.

### E-05: Eq. (5) and the role of the free-energy curvature

**Check.** Differentiating Eq. (3) with respect to ε gives a′Co mCo + (aCo + 3bCo mCo²) m′Co + J′ mFe + J m′Fe = 0, and likewise for Eq. (4); this is Eq. (5) with the Hessian of Eq. (6) (recomputed). The statement follows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eqs. (5)–(6) follow from Eqs. (3)–(4), and the response is set by both the explicit strain derivatives and the Hessian.

### E-06: tension can reduce the net moment by increasing aCo or through J

**Claim (verbatim).** "Tensile strain can therefore reduce the net moment either by increasing the effective Co stiffness aCo (ε), by enhancing the tendency toward antiparallel alignment through J(ε), or through a combination of both." (p. 6)

**Internal evidence.** From Eq. (7), mCo ≈ −(J/aCo) mFe, so M = mCo + mFe ≈ mFe(1 − J/aCo). In the antiparallel state that the DFT gives under tension (J > 0, mCo < 0), increasing aCo reduces J/aCo and so increases M. Increasing aCo reduces M only while J < 0 (parallel state), where M = mFe(1 + |J|/aCo). The sign of mCo, which the paper's mechanism rests on, is set by the sign of J alone (aCo > 0), so the reversal needs J to change sign; aCo cannot do it (calculation).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Tension reduces the net moment through J becoming antiparallel; the aCo route works only in the parallel state, and cannot reverse the Co moment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (7); paper: Table I
- **Would settle it:** Not needed; a correction of the sentence.
- **Summary:** Within Eq. (7), increasing aCo raises the net moment in the antiparallel (tensile) state; only the J route gives the stated reduction and the Co sign change.

### E-07: Co2FeAl in a robust basin, Al2CoFe near a soft compensation instability

**Check.** Qualitatively consistent with the DFT (stable moments in Co2FeAl; a switch between solutions near zero strain in Al2CoFe). The Hessian and coefficients are not computed, and the paper states that the construction is "a minimal interpretive framework rather than a quantitative fit" (p. 6), a stated limitation. Whether Al2CoFe "lies close to" an instability would need configuration energies (D-05).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** D-05, D-06, D-07
- **Basis:** paper: p. 6; paper: Table I
- **Would settle it:** The energy difference between the parallel and antiparallel configurations versus strain, giving the curvature.
- **Summary:** A qualitative reading of the DFT that the paper itself says is not quantitative; no stiffness or energy is computed.

## Group E summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03
- Registry changes made in this phase: none
