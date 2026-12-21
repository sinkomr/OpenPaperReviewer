# Phase 3: Group A — Sample, electronic structure and measurement

### A-01: DFT gap of 1.2 eV "similar to measured" values

**Claim (verbatim).** "The calculated projected density of states (PDOS) using density functional theory (DFT) predicts an indirect band gap (Eg) of 1.2 eV as shown in Figure 1b, similar to measured and reported values" (p. 4)

**Internal evidence.** Fig. 1b shows a gap of about 1.0 eV between the valence and conduction PDOS on its axis, in keeping with 1.2 eV within reading error. No measured value is quoted in the paper.

**Literature.** The published calculation the paper cites for the band edges gives "about 1.1 eV" at the same level of theory and says tunnelling measurements and a hybrid functional "suggest a band gap of about 1.6 eV" [C-001]. A second source the paper cites quotes the gap of this compound as 1.58 eV [C-003]. Reference [5] itself was not reached [C-012]. So the calculated value matches other PBE calculations and is 0.4 eV (about 25%) below the measured gap.

**Alternatives.** None needed.

**Standard practice.** A semi-local functional underestimating a gap is expected; the usual practice is to say so and state any rigid shift applied (P-3, P-16). The cutoffs Eh and Ee are referenced across the gap (Eqs. S1, S2), so the gap error enters every cutoff value.

**Strongest reading.** The PBE gap is 1.2 eV and agrees with other PBE calculations; it is lower than the measured gap by about 0.4 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 1b; C-001; C-003
- **Would settle it:** quoting the measured gap beside the calculated one and stating whether a scissor shift was used in the BSE cutoffs
- **Summary:** The 1.2 eV PBE gap matches other PBE work but sits about 0.4 eV below the measured gap of about 1.6 eV, so "similar to measured" overstates.

### A-02: Indirect gap, VBM at Γ and CBM at T

**Check.** Fig. 1c shows the highest valence band at Γ and the lowest conduction band near T. The cited calculation reports the same: "an indirect band gap between the valence band maximum at Γ ... and the conduction band minimum at T2" [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1c and the cited calculation (read in full) both place the VBM at Γ and the CBM at T.

### A-03: Orbital character of the bands

**Claim (verbatim).** "The CBs are predominantly composed of Re 6d orbitals, while the VBs are hybridized with Re 6d and Se 4p orbitals." (Fig. 1 caption, p. 3)

**Internal evidence.** Fig. 1b shows the conduction PDOS dominated by the Re d projection and the valence PDOS shared between Re d and Se p with a Cl p part; Fig. 1c agrees. The orbital label "6d" is used in the text, the caption and the figure legend.

**Literature.** The valence d shell of rhenium is 5d: a source the paper cites describes "Re-based 5d compounds" [C-008].

**Alternatives.** Not applicable.

**Standard practice.** Correct orbital labels (P-16).

**Strongest reading.** The statement holds with "Re 5d" in place of "Re 6d".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1b, 1c and caption, p. 3; C-008
- **Would settle it:** relabelling the Re valence states as 5d
- **Summary:** The orbital character is as shown in Fig. 1, but the Re valence shell is mislabelled 6d; it is 5d.

### A-04: Fluence and carrier density

**Claim (verbatim).** "The excitation fluence used in transient XUV experiments was ~9 mJ/cm2, resulting in an excited carrier density of ~4.1 × 1021 cm-3." (p. 4)

**Internal evidence.** Both numbers are asserted; no absorption coefficient, surface reflectivity, pump angle or spot size is given, and neither number has an uncertainty. Recomputed: 9 mJ/cm² at 3.1 eV is 1.81 × 10¹⁶ photons/cm²; 4.1 × 10²¹ cm⁻³ then requires an absorbed-fraction-times-absorption-coefficient of 2.3 × 10⁵ cm⁻¹ (a 44 nm depth if nothing is reflected). That is an ordinary value well above a gap, so the density is plausible as a linear-absorption estimate. With the paper's own cell (16 atoms, a = b = c = 6.67 Å, so at most 297 Å³), the density is about 1.2 electron–hole pairs per Re6Se8Cl2 formula unit.

**Literature.** The SI cites its reference 6 for the density; that source was not reached [C-012]. The spectrometer paper used 1.74 mJ/cm² for 5.41 × 10²⁰ cm⁻³ in ZnTe [C-004].

**Alternatives.** At about one pair per cluster, saturation of the absorption or two-photon absorption could make the true density differ from a linear estimate in either direction; nothing in the paper addresses this.

**Standard practice.** State the inputs and the uncertainty of a derived density (P-3, P-4, P-17), and place an unusually high value against known limits (P-15). What this density implies for the interpretation is taken up under F-03 and in the methods review; here only the number is judged.

**Strongest reading.** The fluence is as stated; the density is a plausible linear-absorption estimate whose inputs are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; SI Note 2, p. 16; SI Note 4.A, p. 18
- **Would settle it:** the absorption coefficient, reflectivity, pump angle and spot size used, with the resulting uncertainty
- **Summary:** The density is plausible for linear absorption but its inputs and uncertainty are not given; it amounts to about one electron–hole pair per cluster.

### A-05: Both edges measured at once

**Claim (verbatim).** "The XUV pulse simultaneously measures the Re O2 and Se M4,5 edges, revealing the local chemical environment around Re and Se sites" (p. 4)

**Internal evidence.** Transient maps are shown for 40–49 eV (Fig. 2a) and 55–62 eV (Fig. 3a), with different time axes (to 1.85 ps and to 2.75 ps) and different noise, and static reflectivity is shown at both windows with a calculation for each edge (Fig. S3). The static minima near 44.8 eV and 55 eV fall where the Re 5p and Se 3d calculations put them. The probe spans 40–60 eV (SI Note 2), so one pulse covers both windows.

**Literature.** The spectrometer paper describes the same 10° reflection geometry and broadband probe [C-004].

**Alternatives.** Whether another rhenium core level (the 4f levels) also contributes in the 40–49 eV window could not be checked in this run: the binding-energy table needed could not be opened, so this is left as a question for a specialist and does not enter the verdict.

**Standard practice.** An energy calibration and resolution would normally be stated (P-5); they are not. The reading of reflectivity changes as absorption changes (P-22) concerns the interpretation claims, not this one.

**Strongest reading.** The claim as written: one probe pulse records element-specific signals at a Re core edge and at the Se 3d edge.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3a, S3; SI Note 2
- **Summary:** Transient and static spectra are shown at both edges from one 40–60 eV probe; calibration details are missing but the measurement itself is shown.

### A-06: Ground-state calculation against measured reflectivity

**Claim (verbatim).** "the BSE calculated ground state agrees well with the measured ground state reflectivity of the sample." (SI p. 18)

**Internal evidence.** Fig. S3a (Re edge): both curves have their minimum near 44.8 eV; the calculated dip is deeper and narrower, and the measured shoulder at 46–47 eV is broader than the calculated one. Fig. S3b (Se edge): calculated minimum at 55.2 eV, measured at 54.7 eV with a plateau to 56.5 eV; above 57.7 eV the measured curve falls steeply to 0.874 at 60 eV while the calculation stays near 0.892. The disagreement above 58 eV covers the region where the transient features at 58.1 and 59.3 eV are later assigned. Both axes are "Normalized Intensity (a.u.)"; the normalisation is not described.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A stated energy shift and a quantitative measure of agreement (P-18, P-26).

**Strongest reading.** The calculation reproduces the position of the main reflectivity minimum at both edges; line shapes differ, and at the Se edge the two curves diverge above about 57.7 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3, p. 18
- **Would settle it:** the normalisation and any energy shift used, and an explanation of the measured fall above 57.7 eV
- **Summary:** Minimum positions agree at both edges, but line shapes differ and the Se-edge curves diverge above 57.7 eV, where transient features are assigned.

### A-07: Se 3d spin–orbit doublet

**Claim (verbatim).** "The Se M4,5 edge consists of … two spin-orbit separated Se 3 core levels, 3d3/2 and 3d5/2, with ~ 1 eV energy spacing." (p. 8)

**Internal evidence.** The paper's own calculation shows two Se 3d core lines (Fig. 1b) and the assigned transient features are 1.0 and 1.2 eV apart (56.5/57.5 and 58.1/59.3 eV). The measured static spectrum (Fig. S3b) does not resolve a doublet.

**Literature.** The reference cited for this sentence is a study of Ir L2 and L3 edges in iridium compounds [C-008]; its abstract contains nothing on selenium or on 3d core levels. It does not support the sentence.

**Alternatives.** Not applicable.

**Standard practice.** A core-level table or a selenide photoemission study would be the usual citation.

**Strongest reading.** A Se 3d doublet of roughly 1 eV is what the paper's calculation gives; the citation attached to it is the wrong one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 1b; C-008
- **Would settle it:** replacing reference [36] with a source for the Se 3d splitting
- **Summary:** The doublet is consistent with the paper's own calculation, but reference [36] is about Ir L-edges and does not support the statement.

### A-08: What the SI contains

**Claim (verbatim).** "Details about sample preparation and characterization, the transient XUV spectrometer, spectral analysis, and theoretical modeling of excited state spectra using DFT and the BSE can be found in the Supplementary Information." (p. 11)

**Internal evidence.** The SI gives the growth procedure (Note 1), the spectrometer (Note 2), the SVD (Note 3) and the modelling (Note 4). For characterisation it shows one photograph (Fig. S1): no diffraction, composition, Raman or optical data on the crystals measured. The spectrometer note omits time resolution, pump geometry, number of scans and energy calibration; the analysis note omits the singular values, the fit functions and the Fourier-transform procedure. There is no data or code statement.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-1, P-2, P-5, P-9, P-20.

**Strongest reading.** Preparation and the outline of the methods are in the SI; characterisation of the measured crystals and several parameters needed to repeat the analysis are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Notes 1–4, pp. 16–20
- **Would settle it:** characterisation data for the measured crystals and the missing acquisition and analysis parameters
- **Summary:** The SI covers preparation and outlines the methods, but shows no sample characterisation beyond a photograph and omits key acquisition and analysis parameters.

## Group A summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (D-03), A-05 (F-02), A-07 (C-03)
- Registry changes made in this phase: none
