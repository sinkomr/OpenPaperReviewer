# Phase 3: Group D, Calculations and structural evidence

### D-01: Computed charge transfer

**Claim (verbatim).** "a significant electron transfer from WTe2 to CGT of ~ 2 × 10" (p. 13)

-0.189 e/cell on CGT and +0.186 on WTe2, consistent with the work functions in Fig. S15. The value belongs to the strained, short-spacing model cell; no uncertainty or functional dependence is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. S15
- **Summary:** Bader values and band alignment agree in sign and size, within this model cell.

### D-02: Charge transfer makes CGT conductive

**Claim (verbatim).** "interfacial charge transfer renders CGT conductive" (Abstract)

**Internal evidence.** The support is computational. The abstract says 'experiments and theoretical calculations demonstrate'; no measurement separates CGT conduction from WTe2 conduction. The intro adds that this 'dominates the transport response', yet Rxx(T) is metallic for bulk WTe2, rises on cooling for 2L and is flat for 1L (Fig. S11b), and the AHE signal is smallest where WTe2 is thickest, both as expected if current flows mainly in WTe2.

**Literature.** [C-001] finds the WTe2 resistance increases on contact with CGT and excludes transfer-induced CGT conduction; [C-002] (preprint) finds current flows mostly in WTe2. Neither used this anneal.

**Strongest reading.** DFT predicts electron transfer into the interfacial CGT.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. S11b; C-001; C-002
- **Would settle it:** Transport in a geometry that contacts CGT and WTe2 separately, or a CGT flake extending beyond WTe2 probed across the boundary.
- **Summary:** DFT predicts the transfer; no measurement shows CGT conducts, and device resistances vary with WTe2 thickness as if WTe2 carries the current.

### D-03: Distortion from the heterostructure environment

**Claim (verbatim).** "heterostructure environment induces an inhomogeneous biaxial distortion in the CGT layer" (p. 13)

**Internal evidence.** SI p. 17 gives +2.29% (a) and +4.45% (b) using a rectangular CGT cell. The supercell, layer numbers, twist and cell constraints are not stated. The devices have an uncontrolled twist (SI pp. 8-9: the imaging zone axes differ by 12-15 deg).

**Estimate (calculation).** CGT a = 6.83 Å [C-013], rectangular cell 6.83 × 11.83 Å (11.83 = 6.83 × sqrt 3). WTe2 a = 3.477 Å, b = 6.249 Å [C-012]. A 2×2 WTe2 match is 6.954 × 12.498 Å, a mismatch of +1.8% and +5.6%. The computed expansions have the same signs and order and the same average size (3.4% against 3.7%). That the model used this cell is my inference.

**Alternatives.** The distortion is then a boundary condition of periodic DFT, not an effect a twisted vdW contact would produce. 'Self-consistent relaxation' does not remove it, because a periodic cell fixes commensurability.

**Strongest reading.** In a commensurate model cell, CGT is stretched by a few per cent. That narrower statement holds; that a twisted WTe2 contact induces this distortion in the devices is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI pp. 5, 17; C-012; C-013
- **Would settle it:** Publish the cell; repeat with CGT in-plane constants fixed by a large twisted supercell or for several commensurate choices.
- **Summary:** Holds for the unspecified model cell only; the computed strain is about what a commensurate, untwisted cell would impose (inference).

### D-04: STEM confirms distortion

**Claim (verbatim).** "HAADF-STEM analysis reveals a smaller, but qualitatively consistent, tensile lattice modulation in CGT near the interface, confirming that the distortion is predominantly located in the CGT layer" (p. 13)

**Internal evidence.** Fig. S9b falls almost linearly from 1.000 to about 0.993 over 42 atomic planes with no plateau, as the SI says. The reference is internal to the same image. No scan-distortion or drift correction, repeat image, second device or uncertainty is given; the WTe2 null result is not shown.

**Alternatives.** Scan drift or magnification gradient, lamella bending or thickness variation, and relaxation near the thin capped top can give a monotonic sub-per-cent trend (hypotheses). A strain persisting across some twenty vdW gaps is hard to reconcile with a short-range interfacial cause. The value is about a quarter of the 3.4% in DFT, though the SI notes that it had not fully relaxed at 42 planes, so the total could be larger.

**Strongest reading.** In one image the in-plane Te spacing is up to about 0.8% larger near the interface than far from it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S9; SI pp. 11-12
- **Would settle it:** Drift-corrected orthogonal-scan STEM or 4D-STEM strain maps with an off-WTe2 region of the same flake as reference.
- **Summary:** One image, 0.8%, a near-linear gradient with no relaxation and no drift correction or uncertainty.

### D-05: Reproduces experiment

**Claim (verbatim).** "Our calculations successfully reproduce the experimental findings, yielding a TC >150 K in the heterostructure" (p. 14)

Fig. 5a gives about 175 K for the heterostructure, 1.7-1.9 times the Table 1 values of four devices; only FL (155 K) is near. The model is a single layer with 50×50×1 nm sampling, compared with 7-19 nm flakes. It predicts a large enhancement, comparable with the FL device, not the values of the other four.

**Authors' reply.** The text compares with 'TC >150 K', the FL maximum, and model TCs are rarely exact. That supports the narrower statement only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; Table 1
- **Would settle it:** State the comparison as qualitative, or compute for the measured geometry and twist.
- **Summary:** The model gives a large enhancement near the FL value (computed about 175 K), but four of five devices are at 93-105 K.

### D-06: Strain dominates in the model

**Claim (verbatim).** "enhancement of TC originates primarily from WTe2-induced strain in the CGT lattice, which strongly modifies the leading exchange parameters" (p. 14)

**Internal evidence.** Table S2: J1 4.66 to 10.79 meV on distortion. That supports strain sensitivity within the model. However Fig. S16 at zero doping reads J1 = 4.32, J2 = -0.31, J3 = -0.83 meV (±0.03), while Table S2 and Fig. 5b give pristine 4.66, +0.11, +0.11. The doped entry of Fig. 5b (4.21, 0.19, 0.84) matches the ±2e13 points of S16 in J1 and roughly in J2 and J3 magnitude only if signs are dropped (at +2e13: 4.27, -0.26, -0.85). The sign of J3 decides whether doping raises TC (Fig. 5a: 63 to 85 K).

Under either reading of the sign, the tabulated distortion effect is much larger than the doping effect, so 'primarily strain' holds within the model.

**Literature.** Strong strain sensitivity of CGT exchange is also found in other DFT work [C-013].

**Strongest reading.** In this model a few-per-cent distortion raises J1 and TC strongly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; Table S2; Fig. S16
- **Would settle it:** Reconcile S16 with Table S2, state signs, and give cell, U and k-mesh per calculation.
- **Summary:** J1 doubles with distortion, but the doping series does not reproduce the tabulated pristine exchanges.

### D-07: MAE preserved by strain

**Claim (verbatim).** "strain enhances the MAE to a level sufficient to preserve the out-of-plane easy axis despite the electron doping introduced by interfacial charge transfer" (p. 14)

Text: 131 µeV/Cr pristine, 304 in the heterostructure. Fig. 5c keeps pristine CGT perpendicular at 2e13 (about +60 µeV), so strain is not required for sign. Distorted CGT alone is about 5200 µeV at zero doping (right axis), seventeen times the heterostructure value; the paper says that auxiliary model is not meant to reproduce it (p. 16). The easy axis is also described as triaxial, without values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Would settle it:** MAE for pristine, doped, distorted and distorted-plus-doped cells at the same carrier sign and density.
- **Summary:** The heterostructure MAE of 304 µeV may well be enhanced, but Fig. 5c shows no need for strain to keep the axis.

### D-08: Two ingredients reproduce heterostructure

**Claim (verbatim).** "the results fully reproduce those of the heterostructure" (p. 16)

Fig. 5b has pristine, doped, distorted and heterostructure. Fig. 5a's caption calls the dotted curve both the doping-plus-distortion result and the heterostructure, and the legend labels it 'heterostructure'. No independent combined run is tabulated, and the MAE evidently does not reproduce (D-07).

**Authors' reply.** Fig. 5a, b: distorted CGT alone already lies close to the heterostructure (about 178 against 175 K; J1 10.79 against 10.13 meV), so the conclusion that distortion dominates in the model does not depend on the combined run.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; Fig. 5b
- **Would settle it:** Add the fifth case to Fig. 5 and Table S2.
- **Summary:** Fig. 5 shows four cases and no separate distorted-plus-doped calculation.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04, D-06
- Registry changes made in this phase: none
