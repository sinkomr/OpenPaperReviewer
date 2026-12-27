### D-01: Symmetry-enforced crossings in P43

**Check.** Screw axes, lack of inversion and time reversal in P43 enforce the listed crossing classes; standard band theory, sources not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Screw axes, lack of inversion and time reversal in P43 enforce the listed crossing classes; standard band theory, sources not opened.

### D-02: Kondo pinning of Weyl points at EF

**Claim (verbatim).** "The resulting Kondo-derived heavy fermion bands are pinned close to EF , generating both the Kramers-Weyl points and the symmetry-enforced Weyl points" (Results, p.4; Fig. 1f)

**Internal evidence.** Parameters are chosen by hand (Table I); no quantitative fit to DFT is shown. The model has TK ≃ 0.2t with t ≃ eV, of order 2000 K, against 7–8 K measured.

**Literature.** C-004 (DFT+DMFT) finds CeGaGe f electrons nearly fully localized, with Weyl points from spd bands.

**Alternatives.** Localized 4f moments that only exchange-split conduction bands.

**Standard practice.** P-17: DMFT or spectroscopy for the material.

**Strongest reading.** In a P43 Anderson-lattice model with itinerant f states, crossings appear in heavy bands near EF.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Sec. VIII, Table I; C-004
- **Would settle it:** ARPES resolving a 4f quasiparticle band with crossings.
- **Summary:** Holds inside a hand-parametrised toy model; not shown for CeGaGe.

### D-03: Toy model reproduces DFT features

**Claim (verbatim).** "construct a toy model from two elementary band representations that captures the essential features of the DFT-derived band features" (Results, p.4)

**Internal evidence.** Figs. 1e and S6a use different energy windows and are not overlaid.

**Literature.** Not needed.

**Alternatives.** The model shares symmetry but not the Fermi surface.

**Standard practice.** Band overlay.

**Strongest reading.** The model has the P43 symmetry.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, S6
- **Would settle it:** Overlay near EF.
- **Summary:** No overlay or quantitative comparison between toy and DFT bands is shown.

### D-04: Toy AHC supports Kondo origin

**Claim (verbatim).** "Therefore, the toy model results support an intrinsic, Kondo-renormalized origin for the observed AHC, consistent with the σ A -σxx scaling observed experimentally below 7 K (TK )." (Results, p.7)

**Internal evidence.** Fig. 4c reaches 500 only near mM/TK = 0.05 (mM ≈ 0.01t), and has the opposite sign at small mM. For t ≃ 1 eV, 10 meV equals µB × 170 T; the paper argues the Zeeman term is amplified by exchange but gives no value for CeGaGe. A clean-limit band calculation does not address σxx scaling.

**Literature.** Not needed.

**Alternatives.** With m as a free parameter a match in magnitude is not a test.

**Standard practice.** Fix m from experiment; compute T dependence.

**Strongest reading.** In the model, f-derived bands give a larger AHC than the model without them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, SM Sec. VIII
- **Would settle it:** A calculation with m and TK fixed by measurements, predicting σA(T,H).
- **Summary:** The Zeeman scale is free, far above laboratory energies, and no σxx or temperature dependence is computed.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
