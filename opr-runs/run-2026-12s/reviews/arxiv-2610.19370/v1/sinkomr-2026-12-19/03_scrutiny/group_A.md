# Group A: Samples and structure

### A-01: Thickness control 1L to 4L over a large area

**Claim (verbatim).** "we realize the precisely control of the TiSe2 film thickness from 1 layer (1L) to 4L in large area on SrTiO3(111) substrate via molecular beam epitaxy (MBE)" (Introduction, p. 2)

**Internal evidence.** RT-STM of a 0.95L, a ~2L and a ~4L film (Fig. 1g-i) shows atomically resolved terraces with the layer heights of 0.65 nm per layer and labelled regions of neighbouring thickness; Fig. S2 adds 3L, 5L, 6L. In Fig. 1h the film is mainly 2L with small 3L islands; in Fig. 1i the 4L film has 3L and 5L regions, and by eye the 3L regions cover a sizeable fraction of the frame. No area fractions are given for any film. The ARPES beam is about 1 mm^2 (p. 11), against STM frames of order 100 nm, and the text does not say whether the STM and ARPES samples are the same films. The paper itself says that the 4L film has 3L holes and 5L islands (p. 3) and that control beyond 6L "becomes very difficult" (SI p. 3).

**Literature.** [30] (SrTiO3(111) surface) and [31] (VSe2 on the same substrate) are cited for the substrate and the vdW epitaxy; neither was opened [unverified].

**Alternatives.** Layer-thickness mixing within the ARPES spot: odd-thickness regions in even-layer films (and the reverse) would dilute, not create, parity-specific features, but they would shift weights between spectra and blur the contrast.

**Standard practice.** A thickness-controlled series for ARPES usually reports area fractions of each layer number for the film measured, and the number of films per thickness (P-28, P-20). Neither is given.

**Strongest reading.** The substrate and growth recipe give films whose STM-visible regions are dominated by the nominal thickness, with minority regions of neighbouring thickness, for 1L to 4L.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g-i, Fig. S2, p. 3 (islands and holes stated)
- **Would settle it:** area fractions of each layer number from several STM frames per film, and the same statistics for the ARPES samples.
- **Summary:** thickness is dominated by the nominal layer but islands and holes remain; "large area" and "precisely" are not quantified.

### A-02: RHEED lattice constants

**Claim (verbatim).** "… 3.57 ± 0.03 Å for 1L, 3.54 ± 0.03 Å for 2L and 4L samples" (Results, p. 3; SI part A)

**Internal evidence.** SI Eq. (S2): a = (L_STO / L_TiSe2) x sqrt(2) a_STO, with a_STO = 3.905 Å and the printed L_STO = 62.3, L_TiSe2 = 97.9 (Fig. S1, the 1L film). Recomputed: 62.3 / 97.9 = 0.6364; sqrt(2) x 3.905 = 5.522 Å; a = 3.514 Å. A one-pixel error on L_TiSe2 gives 3.479 to 3.551 Å, and one pixel on both gives 3.458 to 3.571 Å (units of L are not stated, so "one pixel" is taken as ±1). The printed 3.57 Å lies 0.056 Å above the recomputed value and sits at the very upper edge of that range. The 2L/4L value 3.54 Å is not shown with its own inputs.

**Literature.** The bulk lattice constant 3.540 Å is taken from Riekel (SI ref. 9, 1976; not opened, not on the reading list).

**Alternatives.** Rounding of the printed pixel positions; a different RHEED azimuth factor than the one written in (S2) (the formula as written gives 3.51 Å).

**Standard practice.** A derived quantity should be reproducible from the numbers shown (P-17, P-3).

**Strongest reading.** The in-plane lattice constant of all films agrees with the bulk value to about 1 %: a = 3.51 ± 0.04 Å for 1L from the printed inputs, not 3.57 ± 0.03 Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI part A, Eq. (S2), Fig. S1 (recomputation in this block)
- **Would settle it:** the raw RHEED line profiles with peak positions and units, and the 2L/4L inputs.
- **Summary:** the 1L value recomputes to 3.514 Å, not 3.57 Å; the conclusion "same as bulk" is unaffected.

### A-03: vdW epitaxy and negligible strain

**Claim (verbatim).** "These values are same to the bulk TiSe2, and do not show obvious changing from 1L to 4L, indicating the van der Waals (vdW) epitaxy mode that can neglect lattice mismatch and interfacial stain effect." (Results, p. 3)

**Internal evidence.** The RHEED values are the same to within the stated ±0.03 Å (0.8 %) for all films, which excludes strain larger than about 1 %. The substrate surface lattice constant is 5.52 Å (sqrt(2) x 3.905 Å) against 3.54 Å, a ratio 1.56 that is not commensurate, which is the usual signature of vdW epitaxy. Charge transfer from the 0.7 % Nb-doped substrate is not a strain effect and is not excluded by RHEED; the paper itself invokes "interfacial charge transfer" for the VB shift of 1L (SI p. 5) and "interface-induced suppression of band folding" for the missing folding of 1L (p. 4).

**Literature.** [32] (a transport paper) is cited for the bulk value; not opened [unverified].

**Alternatives.** None for the lattice statement; interface effects on the electronic structure other than strain are open.

**Standard practice.** RHEED lattice constants at a precision of about 1 % are routine; claims that interface effects are negligible usually need an electronic probe (P-29).

**Strongest reading.** Strain from the lattice mismatch is below about 1 % for all films. The paper's own text shows that other interface effects (charge transfer, suppressed CDW folding in 1L) are not negligible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; p. 4; SI p. 5
- **Would settle it:** carrier densities of each film from k_F (Luttinger counting), to show whether the substrate doping depends on layer number.
- **Summary:** strain below ~1 % is shown; "interfacial effects" in general are not negligible by the paper's own text.

### A-04: STM morphology of the ~2L film

**Check.** Fig. 1h shows a film that is mostly 2L with small 3L regions, in line with the sentence, with the 0.65 nm layer height and a 0.22 nm substrate step. "Mainly" and "a few tiny" are not quantified, which is noted in A-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1h agrees with the description; area fractions are not given.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (the thickness labels behind every spectrum in groups B to F)
- Registry changes made in this phase: none
