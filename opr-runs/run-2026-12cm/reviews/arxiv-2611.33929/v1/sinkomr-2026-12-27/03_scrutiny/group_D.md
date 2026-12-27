# Scrutiny, group D: Selenium defects

### D-01: Extra W 4f doublets indicate Se defects

**Claim (verbatim).** "in Au/WSe2 and Pd/WSe2 samples, additional doublets are observed. These doublets serve as evidence of selenium (Se) defect formation" (Experimental validation, p. 9; Figs. 5a, S4)

**Internal evidence.** A lower-binding-energy component is fitted for Au and Pd, about 0.4 eV below the main line. For Au a shoulder is visible; for Pd the separation is mostly the fit. No Se 3d spectra, stoichiometry or fit uncertainties are given, and the Pt and Bi fits have one component. The SI Fig. S4 caption says doublets were seen in 'Au/WSe2 and Pt/WSe2', contradicting the panels. Ref. [32] concerns natural MoS2 crystals.

**Literature.** Refs. [29]-[30] on interface chemistry were not opened.

**Alternatives.** Metal-selenide or W-metal interfacial reaction products, or a laterally inhomogeneous Fermi level, can also give a second W 4f component.

**Standard practice.** Se 3d and metal core levels and a Se:W ratio would normally accompany the assignment (P-7). Items: P-7.

**Strongest reading.** A second W 4f component appears for Au and Pd, consistent with Se-deficient WSe_x.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; paper: Fig. S4
- **Would settle it:** Se 3d spectra and Se:W ratios for all metals.
- **Summary:** Second component is plausible as Se deficiency but not isolated from interfacial reaction; SI caption names the wrong metal.

### D-02: Defects pin the Fermi level in DFT

**Claim (verbatim).** "With the introduction of Se defects, the electron barrier for Au/WSe2, Pd/WSe2, and Pt/WSe2 shifts to 0.89 eV, 0.90 eV, and 0.95 eV, respectively, indicating that the Fermi level becomes pinned." (Defect paragraph, p. 10; Fig. 5b)

**Internal evidence.** Barriers go from 0.77, 1.01, 1.03 (pristine) to 0.89, 0.90, 0.95 eV: the spread falls from 0.26 to 0.06 eV. The defect concentrations (7.1%, 5.5%, 5.5%) and supercells differ between metals. The pristine values quoted are those of particular strain variants (Table 4), not those of Table 1 (0.83, 0.98, 0.88).

**Literature.** Defect-induced pinning is established experimentally [C-010].

**Alternatives.** With other pristine supercells (Table 1) the starting spread is 0.15 eV.

**Standard practice.** A pinning factor needs the metal WF range; only three similar metals are used. Items: P-9.

**Strongest reading.** For these three cells, vacancies narrow the spread of calculated barriers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; paper: Table 1; paper: Table 4
- **Would settle it:** Same supercells with and without vacancies for a wider set of metals.
- **Summary:** Barriers converge for three similar metals in selected supercells.

### D-03: Depth of the defect band

**Claim (verbatim).** "a defect-induced band is observed at 0.25 eV, 0.30 eV, and 0.53 eV below the conduction band minimum, as depicted in Figure 5b." (Defect paragraph, p. 10)

**Internal evidence.** Read at 400 dpi (± 0.02 eV): Au 0.89 - 0.64 = 0.25 eV; Pd 0.90 - 0.62 = 0.28 eV; Pt 0.95 - 0.55 = 0.40 eV, not 0.53.

**Literature.** Not applicable.

**Alternatives.** The Pt marker could be misplaced rather than the number wrong.

**Standard practice.** Not applicable. Items: P-10.

**Strongest reading.** Au and Pd values agree with the figure; Pt does not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** Correct the number or the marker.
- **Summary:** Fig. 5b shows 0.40 eV for Pt, not 0.53 eV.

### D-04: eWF converges with defects, so defects drive extrinsic pinning

**Claim (verbatim).** "An increase in Se defect concentration leads to the calculated effective work function (eWF) for Pt/WSe2, Pd/WSe2, and Au/WSe2 consistently converging to approximately 4.49 eV (Figure S6). This convergence implies that extrinsic Fermi Level Pinning (FLP) is primarily driven by Se defects." (Defect paragraph, p. 10; Fig. S6)

**Internal evidence.** In Fig. S6 Pd and Pt are already at 4.50-4.51 eV with no vacancies, dip slightly near 6% and return to 4.49-4.50 eV at 11%. Only Au moves (4.25 to 4.49 eV). The defect-free Au value there (4.25) differs from Table 1 (4.33). The convergence is therefore mostly present before any defect is added.

**Literature.** Not needed.

**Alternatives.** Pd and Pt coincide without defects because their pristine eWFs in these cells are equal. The rise of the Au value from 4.25 to 4.49 eV does fit the authors' reading, for that one metal.

**Standard practice.** Metals with clearly different pristine eWF would be needed to show pinning. Items: P-9, P-11.

**Strongest reading.** Adding 14% vacancies raises the Au eWF to the Pd/Pt value in DFT.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6
- **Would settle it:** Defect series for metals whose defect-free eWFs differ by several tenths of an eV.
- **Summary:** Pd and Pt have the converged value at zero defects; only Au changes.

### D-05: Se vacancies are the main cause of the WSe2 deviations

**Claim (verbatim).** "Beyond the S/Se defect which we identify as a main cause for deviations in WSe2 data (Figure 4d), other factors may also contribute." (Defect paragraph, p. 10; Conclusion)

**Internal evidence.** The paper's defect calculation moves the Pd barrier from 1.01 to 0.90 eV, further from the STS 1.26 eV (from Table 1's 0.98 eV too), and Pt from 1.03 to 0.95 eV, away from the STS 1.03 eV. Only Au moves toward STS (0.77 to 0.89, against 1.19 eV). Against the same supercells, the rms miss over the three metals is 0.28 eV both without and with vacancies. Pt deviates from the Table 1 value in Fig. 4d but shows no defect component in XPS. In the paper's favour, Au and Pd, the two WSe2 contacts with that component (Fig. 5a) and STM vacancies (Fig. S5), also deviate most from Table 1 (+0.36 and +0.28 eV). The defective cells still obey eWF - SBH of about 3.5 eV (3.47-3.56 with Fig. S6 eWFs), whereas STS with UPS gives 3.19-3.20 eV for Au and Pd.

**Literature.** Defects pinning contacts is established in general [C-010]; it does not show the cause here.

**Alternatives.** STS band-edge error, tip-induced band bending, metal-derived residues, oxidation or transfer damage.

**Standard practice.** A causal claim needs samples with varied defect density, or a calculation that reproduces the measured barriers. Items: P-7, P-11.

**Strongest reading.** Se-deficiency signatures accompany the two largest deviations, which makes vacancies a candidate; they are not shown to produce the measured barriers.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; paper: Table 3; paper: Fig. 5a
- **Would settle it:** STS barriers against measured vacancy density on WSe2 with one metal.
- **Summary:** XPS signatures coincide with the largest deviations, but the paper's defect calculation does not reproduce the measured barriers.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
