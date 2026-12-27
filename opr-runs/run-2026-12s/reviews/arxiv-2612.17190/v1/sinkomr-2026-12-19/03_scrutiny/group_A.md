# Group A: Samples, structure and Tc

### A-01: Which films superconduct

**Check.** Table I lists Tc < 1.9 K for the 49, 58 and 75 Å films and measured Tc for 90 and 122 Å; Fig. 1b shows the same. Consistent between abstract, Sec. II and Table I.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table I and Fig. 1b agree: only the 122 and 90 Å films have Tc above 1.9 K.

### A-02: Tc and its distance from bulk

**Check.** Tc = 3.189(3) and 2.125(1) K from the H50 line (Table I; S3, with ±10 mK and ±3 mK window dependence). Recomputed against 5.4 K: (5.4 − 3.189)/5.4 = 40.9% and (5.4 − 2.125)/5.4 = 60.6%, matching 41% and 61%. The bulk value agrees with the source opened in this run (C-008: 5.379 ± 0.004 K). This Tc is the H50 intercept; for the 90 Å film it lies roughly 15–30 mK below the zero-field midpoint seen in Fig. 5a (read ±5 mK); this does not change a percentage.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Percentages recompute from Table I and the bulk Tc of C-008.

### A-03: Out-of-plane lattice parameter of the 90 Å film exceeds the elastic prediction

**Claim (verbatim).** "The 122 Å film has this value within 0.002 Å [Table I and Fig. 1(b)], whereas the measured c of the 90 Å film exceeds it by 0.021 Å, and that of the thinner films by up to 0.124 Å." (Sec. IV, p. 7)

**Internal evidence.** Table I gives c = 3.080 Å (122 Å) and 3.099 Å (90 Å); against 3.078 Å, differences are 0.002 and 0.021 Å, as stated (75 Å: 3.202 − 3.078 = 0.124 Å, as stated). Δc/a_V recomputes from c and a_V = 3.027 Å (e.g. (3.099 − 3.027)/3.027 = 2.38%). No uncertainty is given for c. The 122 Å film agreeing within 0.002 Å suggests that the resolution is about that size. The in-plane parameter was not measured, but partial in-plane relaxation would lower c, so an excess over the coherent-elastic value cannot come from relaxation.

**Literature.** The elastic constants come from [51] (C-006, abstract: 4.2 K values; the prediction is unchanged to 0.001 Å with them). The XRD data are in the thesis [1], which could not be opened (C-018).

**Alternatives.** An excess of c can come from interstitial impurities (hydrogen, oxygen), from interface strain by the Pd cap, or from a sample-dependent defect state; the paper itself says films of similar thickness differ in c by up to 0.055 Å (A-03 is about the 90 Å film's own value, not about a trend, which the paper declines to claim).

**Standard practice.** An uncertainty on c, the diffraction scan itself, and a reciprocal-space map for the in-plane lattice (P-3, P-28). The paper gives none of them for the films shown, though Ref. [1] may.

**Strongest reading.** The tabulated c of the 90 Å film lies 0.021 Å (0.7%) above the coherent-elastic value and that of the 122 Å film equals it; with the uncertainty of c unstated and the diffraction data not shown, the size of the difference cannot be judged from the paper alone, but relaxation cannot explain the sign. The paper itself says that films of similar thickness differ in c by up to 0.055 Å [1] (Sec. IV, p. 7), more than the 0.021 Å excess, and that the difference between the two superconducting films may be sample-to-sample scatter; so the excess is established as a tabulated difference for this film, not as a thickness trend, and its size against the unstated measurement uncertainty cannot be judged here (Phase 7 note).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** c values and differences recompute; uncertainty and raw XRD are missing, but the sign excludes relaxation.

### A-04: Coherent-elastic c = 3.078 Å

**Check.** Eq. (S4): c = a_V + (2C12/C11)(a_V − a_s) with a_s = 4.212/√2 = 2.978 Å. Recomputed with C11 = 231.0 and C12 = 120.2 GPa: 3.027 + 1.0407 × 0.049 = 3.0780 Å. With the 4.2 K constants of C-006 (237.0 and 122.0 GPa) I get 3.0774 Å. Volumes (Phase 7 recomputation): a_s²c/a_V³ − 1 = −1.49% for the measured c = 3.080 Å (122 Å; −1.56% for c = 3.078 Å) and −0.89% for c = 3.099 Å (90 Å), matching the stated 1.5% and 0.9% (the Phase 3 figures −1.55% and −0.88% were rounded differently).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed to 3.078 Å; insensitive to the choice of elastic constants.

### A-05: Laue oscillations as evidence of coherent growth

**Claim (verbatim).** "...the Laue oscillations of the V(002) reflection, clear up to 122 Å and absent at 197 Å and above, are evidence of coherent growth below a critical thickness of 122–197 Å [1]." (Sec. IV, p. 7)

**Internal evidence.** Asserted from Ref. [1]; no diffraction scan is shown. The paper states that the in-plane lattice parameter was not measured. Laue oscillations on (002) show structural coherence along the growth direction (uniform thickness), not that the in-plane lattice is locked to the substrate. Indirect support is that c(122 Å) equals the coherent-elastic value (A-03, A-04).

**Literature.** The source, Ref. [1], was not reached (C-018).

**Alternatives.** Oscillations can appear for a relaxed epitaxial film as long as the thickness is uniform; the coherent state is then inferred, not shown.

**Standard practice.** A reciprocal-space map or an in-plane (asymmetric) reflection (P-28).

**Strongest reading.** The thesis is said to show Laue oscillations up to 122 Å; they would show uniform thickness and out-of-plane order, which is consistent with, but does not demonstrate, in-plane coherence with the substrate.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** A reciprocal-space map of the (103)-type reflection of the measured films.
- **Basis:** paper: Sec. IV, p. 7 (in-plane parameter not measured); C-018
- **Summary:** The evidence is in an inaccessible thesis, and Laue fringes alone would not show in-plane coherence.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04 (Group F)
- Registry changes made in this phase: none
