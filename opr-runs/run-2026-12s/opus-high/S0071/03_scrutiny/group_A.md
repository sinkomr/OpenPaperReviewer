# Phase 3, Group A: Samples, excitation and theory set-up

### A-01: Single crystals by CVT

**Check.** The synthesis follows an established chemical-vapour-transport route (SI refs. 1, 2). The crystals are shown only as a photo (Fig. S1), with no diffraction, Raman or composition data in this paper (P-20: the number of crystals measured is not stated). The ground-state XUV reflectivity shows Re O2 and Se M4,5 features where the BSE puts them (Fig. S3), which is consistent with the compound. For a routine growth of a known compound this is enough; a diffraction check would be good to have.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established CVT route for a known compound; identity consistent with the XUV edges, though no diffraction is shown.

### A-02: Carrier density ~4.1 × 10²¹ cm⁻³ at ~9 mJ/cm²

**Claim (verbatim).** "The excitation fluence used in transient XUV experiments was ~9 mJ/cm2, resulting in an excited carrier density of ~4.1 × 10^21 cm-3." (p. 4; SI p. 16)

**Internal evidence.** Asserted, citing Zhong et al. The absorption coefficient, reflectance, spot size and pump angle are not given (P-24). Recomputed (calculation):
- Photon fluence: 9 × 10⁻³ J cm⁻² / (3.1 eV × 1.602 × 10⁻¹⁹ J/eV) = 1.81 × 10¹⁶ cm⁻².
- n = F(1−R)/δ gives 4.1 × 10²¹ cm⁻³ for δ ≈ 27–31 nm (R = 0.3–0.4). That depth is plausible for a dark semiconductor, so the order of magnitude can be reproduced.

Against established limits (P-15):
- There is one cluster per 16-atom cell. The measured cell (a ≈ 6.57, b ≈ 6.62, c ≈ 8.80 Å [C-009]) gives ≈ 383 Å³, i.e. 2.6 × 10²¹ clusters cm⁻³.
- The stated density is therefore ≈ 1.6 electron–hole pairs per cluster (≈ 1.2 with the paper's DFT cell).
- It is ~2,000–9,000 times the (0.45–1.8) × 10¹⁸ cm⁻³ "critical density range" above which exciton-to-polaron conversion saturates in this material [C-004]; neither the regime nor a fluence dependence is discussed.

**Literature.** The Zhong et al. abstract [C-001] gives no absorption coefficient; the full text was not reachable. Auger recombination in Re6Se8Cl2 shows a "cubic dependence of the Auger rate on carrier density" [C-008]. Comparable XUV work derives the density from tabulated optical constants and checks the Auger timescale [C-012].

**Alternatives.** Not applicable to the value. The regime bears on B-04, B-06, C-04 and C-07: Auger, plasma screening, lattice heating.

**Standard practice.** A derivation with stated optical constants (needed) and a fluence series (good to have) (P-24).

**Strongest reading.** An order of magnitude of 10²¹–10²² cm⁻³ is plausible. The precise value is not derived.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; paper: SI p. 16; C-009; C-004
- **Would settle it:** The optical constants and spot size used, plus spectra at two or three lower fluences.
- **Summary:** Order of magnitude reproducible, but derivation not given; it implies more than one e–h pair per cluster, a regime the paper does not discuss.

### A-03: PBE gap "similar to measured" values

**Claim (verbatim).** "The calculated projected density of states (PDOS) using density functional theory (DFT) predicts an indirect band gap (Eg) of 1.2 eV as shown in Figure 1b, similar to measured and reported values" (p. 4)

**Internal evidence.** Fig. 1c gives VBM ≈ −0.72 and CBM ≈ +0.45 eV, so Eg ≈ 1.17 ± 0.07 eV (read off the plot), consistent with 1.2 eV.

**Literature.**
- Zhong et al. [C-001] report an electronic gap of 1.58 eV and an indirect optical gap of 1.48 eV.
- Shih & Berkelbach [C-003] obtain ~1.1 eV with PBE and note measurements "suggest a band gap of about 1.6 eV".
- So 1.2 eV agrees with other PBE calculations but is 0.3–0.4 eV (20–25 %) below the measured values, the usual semilocal underestimate.

**Alternatives.** None needed.

**Standard practice.** State the underestimate, and say whether a scissor shift was applied before the cutoffs Eh and Ee were referenced to the DFT band edges (P-16).

**Strongest reading.** The gap agrees with prior PBE values and is about 25 % below experiment. "Similar to measured" overstates the agreement. This matters a little because Eh and Ee are referenced to the DFT band edges, which shifts the excess-energy budget by ~0.3–0.4 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c, p. 4; C-001; C-003
- **Would settle it:** A statement that PBE underestimates the measured 1.48–1.58 eV gap, and whether the cutoffs were corrected for it.
- **Summary:** Matches other PBE results but sits 0.3–0.4 eV below the measured 1.48–1.58 eV gap; "similar" overstates it.

### A-04: VBM at Γ, CBM at T

**Check.** Fig. 1c shows the VBM at Γ and the CBM at T. An independent PBE calculation at the experimental lattice finds "an indirect band gap between the valence band maximum at Γ … and the conduction band minimum at T2" [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; C-003
- **Summary:** Shown in Fig. 1c and matches the cited independent DFT.

### A-05: CBs mainly Re, VBs hybridized Re–Se

**Check.** In Fig. 1c the conduction bands are blue (Re) throughout. The valence bands mix blue and red, with Se-rich states at Γ near the VBM and deeper (≈ −1.2, −1.7, −2.0 eV); Fig. 2e and Fig. 3e show the same projections. The composition statement is shown. The orbital label is judged separately (A-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The projected band structure shows Re-dominated CBs and mixed Re/Se VBs as stated.

### A-06: Re valence orbitals labelled "6d"

**Claim (verbatim).** "The valence states are composed of Re 6d, Se 4p, and Cl 3p orbitals." (Fig. 1b caption)

**Internal evidence.** The paper labels Re valence states "Re 6d" (Fig. 1b legend; Fig. 1 caption; p. 4) while labelling the core level probed at the O2 edge "Re 5p". Rhenium is a 5d transition metal, and the O2 edge is 5p1/2 → 5d.

**Literature.** XAS of "Re-based 5d compounds" [C-010] treats Re as a 5d element.

**Alternatives.** A typographical slip carried through the figure legend.

**Standard practice.** Not applicable.

**Strongest reading.** The projections are correct as Re-d character; the principal quantum number is wrong. No conclusion depends on it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1b legend and caption, p. 4; C-010
- **Would settle it:** Relabel as Re 5d.
- **Summary:** Re valence states are 5d, not 6d; a labelling error that affects no conclusion.

### A-07: DFT cell "a = b = c = 6.67 Å"

**Claim (verbatim).** "Geometry optimizations employed an input Re6Se8Cl2 unit cell containing 16 atoms and were based upon the lattice parameters a = b = c = 6.67 Å." (SI p. 18)

**Internal evidence.** Asserted, with no angles, no source and no relaxed values given. The text says the structures were "fully relaxed".

**Literature.** Single-crystal diffraction of Re6Se8Cl2 [C-009, Supp. Fig. 13] gives a ≈ 6.57, b ≈ 6.62 and c ≈ 8.80 Å, read ± 0.03 Å. Shih & Berkelbach keep "the lattice parameters fixed at their experimental values" [C-003]. A third cell edge of 6.67 Å is ≈ 24 % shorter than the measured stacking repeat of ≈ 8.8 Å. No choice of triclinic setting can make all three edges shorter than the third-shortest lattice vector.

**Alternatives.**
- A typographical error for the in-plane parameters only.
- A cell setting I have not identified.
- If the stated cell was used, interlayer spacing is compressed, which mainly alters dispersion along the stacking direction.

**Standard practice.** State the cell, angles and source, and whether the cell was relaxed (P-2, P-16).

**Strongest reading.** The calculated gap (1.2 eV) and the band-edge locations agree with an independent calculation at the experimental lattice [C-003], so the in-plane electronic structure the conclusions use is probably not much affected. The stated cell is still inconsistent with the measured one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Note 4.A, p. 18; C-009
- **Would settle it:** The full cell (a, b, c, α, β, γ) used, before and after relaxation, compared with the diffraction values.
- **Summary:** The stated cell (c = 6.67 Å) conflicts with the measured c ≈ 8.8 Å; band-edge results agree with DFT at the real lattice.

### A-08: XUV separates electron and hole dynamics

**Check.** The cited review [27] was not opened. That element-specific XUV transient spectroscopy separates hole and electron signals is shown in work opened in this run, e.g. Te [C-006] and Si [C-012]. The general statement is established, with the caveat (A-09, C-06) that the separation depends on the model used here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-012
- **Summary:** Established capability of the technique, shown in other opened XUV studies; the cited review itself was not opened.

### A-09: Reflectivity decrease equals absorption increase

**Claim (verbatim).** "In this definition, a positive signal (Fig. 2a, yellow) represents a transient … decrease in XUV reflectivity, which corresponds to an increase in XUV absorption." (p. 5)

**Internal evidence.** Measured at 10° grazing incidence (80° from normal, Supp. Note 2), where reflectivity depends on both the real and the imaginary parts of the refractive index. The SI says the ground state was calculated as "reflectivity" (p. 18). The excited states are compared as "differential absorption between the calculated ground state and the calculated excited state spectra" (p. 19). How the calculated spectra were turned into ΔOD of a reflected beam is not stated (P-25).

**Literature.** The method paper this work builds on converts the OCEAN absorption to a reflectivity before comparing with a measured reflectivity spectrum [C-007].

**Alternatives.** At grazing incidence a change in the real part can shift or reshape a feature, so part of an apparent blueshift (B-01, B-04) or a crossing (D-03) could be dispersive and not a change in absorption. Nothing in the paper rules this out for the transient spectra.

**Standard practice.** A Fresnel conversion of the computed transient susceptibility at the experimental angle (P-25). Needed for quantitative shifts; optional for the sign of large features.

**Strongest reading.** For strong, isolated features the sign mapping is a reasonable first approximation, and the ground-state reflectivity comparison (Fig. S3) is in reflectivity. As a general identity, and for peak positions and shifts of ~0.4 eV, it is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; paper: Supp. Note 2, p. 16; paper: SI p. 19; C-007
- **Would settle it:** The transient BSE results converted to reflectivity at 80° from normal, compared with the measured ΔOD at both edges.
- **Summary:** At 10° grazing incidence reflectivity mixes real and imaginary parts; the absorption equivalence is assumed, not shown.

### A-10: BSE ground state "agrees well"

**Claim (verbatim).** "As shown in Figure S3, the BSE calculated ground state agrees well with the measured ground state reflectivity of the sample." (SI p. 18)

**Internal evidence.** Fig. S3, read at 300 dpi:
- At Re the reflectivity minimum falls at ≈ 45.0 eV in theory and ≈ 44.9 ± 0.2 eV in experiment, with similar shape (theory deeper).
- At Se the minimum falls at ≈ 55.2 eV in theory and ≈ 54.8 eV in experiment.
- Above 57 eV the experiment peaks at ≈ 57.7 eV and then falls to 0.873 by 60 eV, while the theory stays at ≈ 0.892. That is the region of the 58.1 and 59.3 eV electron features (C-02).
- No quantitative metric is given (P-28).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A residual or metric, and the energy alignment or shift applied.

**Strongest reading.** Agreement is good at the Re O2 edge and at the Se onset. Above ≈ 57 eV at the Se edge, which holds the conduction-band transitions, the theory misses the measured shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Would settle it:** Residuals for both edges, and a discussion of the Se mismatch above 57 eV.
- **Summary:** Good at Re and at the Se onset; above 57 eV at Se, where the CB features lie, theory and experiment diverge.

## Group A summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (regime for B/C kinetics), A-09 and A-10 (basis of every BSE assignment)
- Registry changes made in this phase: none
