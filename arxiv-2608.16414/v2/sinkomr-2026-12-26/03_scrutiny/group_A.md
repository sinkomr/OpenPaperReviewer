# Group A: Samples, baseline and data

### A-01: PtTe2 is a centrosymmetric type-II Dirac semimetal

**Check.** Yan et al. report type-II Dirac fermions in bulk PtTe2 by ARPES and calculation [C-009]; the statement is standard. [20] and [21] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited ARPES paper reports exactly this for bulk PtTe2.

### A-02: Semiconducting, highly doped channel

**Claim (verbatim).** "the Fermi level in our devices lies far from the Dirac point, resulting in a highly doped transport channel with semiconducting behavior." (p. 2)

**Internal evidence.** No transport measurement of the normal state is shown in the main text or SI. SI Table S2 takes density, mobility and mass from bulk quantum-oscillation and Hall studies, not from these flakes. 'Semiconducting behavior' is not defined, and it sits oddly with a 'semimetal' with 'highly doped' carriers, which would normally give metallic R(T).

**Literature.** The sources in SI Table S2 describe bulk crystals [C-009 calls bulk PtTe2 semimetallic]. Sivakumar et al. do not supply data for these devices; their supplement reports a 30 nm PtTe2 flake that stays metallic down to 20 mK [C-003].

**Alternatives.** The word may be a slip for 'metallic'; nothing in the paper decides it.

**Standard practice.** A junction paper normally gives the normal-state resistance and its temperature dependence. (P-9)

**Strongest reading.** The flakes carry a supercurrent over 0.8 to 1.6 um; their carrier type and R(T) are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; SI Table S2
- **Would settle it:** R(T) and Hall (or normal-state resistance and density) of the measured flakes.
- **Summary:** No R(T), Hall, gate or normal-state resistance data for any device are shown.

### A-03: Symmetric Fraunhofer pattern at zero in-plane field

**Check.** Fig. 1(a): central lobe about 33 uA, first side lobes about 7.5 and 7.8 uA (reading +-0.5 uA). Only the positive current branch is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1(a) shows central and side lobes symmetric within the plot resolution.

### A-04: Field-offset calibration

**Claim (verbatim).** "This procedure removes the residual perpendicular-field component induced by angular misalignment and establishes a common field reference for the full angle-dependent data set." (SI Sec. 1.2, Fig. S1)

**Internal evidence.** Boff(theta) in Fig. S1(b) is close to sinusoidal, from about -1.4 to +0.75 mT at Bin = 40 mT, as expected for a tilt of the field axes: an amplitude of about 1.05 mT gives asin(1.05/40) = 1.5 deg. That supports the correction. But the offset is taken angle by angle from the position of the central maximum, so a real displacement of that maximum (from self-field, a phase shift with asymmetry, or the dipole itself) is set to zero by construction. In Fig. 4(c) the I+, theta = 0 panel has its central maximum at Bz = -0.25 mT while the two partner panels have it at 0.00 mT, about 0.4 of a lobe period apart.

**Literature.** None needed.

**Alternatives.** A smooth sinusoid fitted to all angles at once would separate tilt from a theta-dependent peak shift; this was not done.

**Standard practice.** Calibrate the tilt once and apply it to every data set; show the residual. (P-4, P-7, P-8)

**Strongest reading.** The procedure removes a tilt-induced offset of order 1 mT from the angle series; it cannot establish that the pattern has no intrinsic shift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 1.2, Fig. S1, Fig. 4(c)
- **Would settle it:** Offsets for all four (current sign, field sign) combinations from one fit of a tilted plane (Bz offset linear in Bin), and the raw traces.
- **Summary:** Centring each trace on its fitted central peak also removes any intrinsic peak shift; the reference is not shown to be common to all figures.

### A-05: Data are openly available

**Claim (verbatim).** "The data supporting the findings of this study are openly available in Zenodo at https://doi.org/10.5281/zenodo.23252653" (p. 9, Data availability)

**Internal evidence.** The statement gives a DOI and says the data are openly available.

**Literature.** The record exists with this title and creators, is dated 2026-10-09, and reports access_right 'restricted'; its file list is empty to an anonymous request [C-004]. Its description names text files for Figs. 1 and 2 and others.

**Alternatives.** The authors may intend to open the record on journal publication; the record may have changed after 2026-12-26.

**Standard practice.** Open deposit of the plotted data. (P-1)

**Strongest reading.** A deposit has been created; its contents could not be obtained.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Making the files public.
- **Summary:** The Zenodo record was marked restricted, with no files listed, on 2026-12-26.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
