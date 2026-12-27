# Group A: Sample, instrument, inputs

### A-01: Crystal growth and Laue check

**Check.** Floating-zone growth and neutron Laue alignment are standard for orthoferrites. No Laue pattern, mosaic, composition or mass is shown (P-19), so "high-quality" is asserted. The well-defined TA phonon in Fig. 1 (peaks of ≈1 meV width at q = 0.3–0.5) shows the crystal scatters coherently, which is consistent with the statement. Nothing in the review depends on the sample being better than this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II p. 3–4; Fig. 1
- **Summary:** Standard growth and alignment; sharp TA phonon peaks show a coherent single crystal, though no characterization is shown.

### A-02: Taipan configuration

**Check.** The statement of instrument and collimation is a method statement and is consistent with the cited instrument paper's record [C-008]. The final energy Ef, monochromator/analyser, filter and energy resolution are not given (P-4, P-26); this matters for B-09 and E-05, where widths of ≈1.5 meV are compared, and is taken up there and in Phase 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II p. 4; C-008
- **Summary:** Instrument and collimation stated; Ef and resolution are missing but the statement itself is accurate.

### A-03: Resolution-convoluted fitting

**Check.** The fits drawn in Figs. 1 and 3 follow the data closely, and the cited package exists as cited; its abstract lists "convolution fitting" of triple-axis data among its functions [C-007]. What the fit model contained (line shapes, number of peaks per scan, background, which parameters were free) is not stated (P-2, P-8, P-21); its consequences are judged in Phase 5, not here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II p. 4; Figs. 1, 3; C-007
- **Summary:** Fits are shown over the data and the method is cited; model details are missing (see Phase 5).

### A-04: CF energies from earlier work

**Check.** The cited CF study [C-001] lists for Er3+ in ErFeO3 calculated doublets at "0.0, 5.79, 13.43, 20.47, 25.64" meV (its Table 3, arXiv version), which agrees with "near 5.5 meV and 12.5 meV" to within 0.3–0.9 meV. The present paper's own 300 K fits independently give ≈5.0–5.35 meV and ≈12.0–12.9 meV (Figs. 2a, 4a). The values hold on the paper's own data; the source supports them in part (calculated, slightly higher).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 4a (300 K); C-001
- **Summary:** 300 K data give ≈5.2 and ≈12.5–12.9 meV, consistent with the cited CF scheme (5.79, 13.43 meV calculated).

### A-05: DFT phonon method

**Check.** VASP/PAW, GGA+U (PBEsol), Phonopy finite displacements and Euphonic structure-factor weighting are standard, and all cited records match (Phase 1). Supercell size, magnetic configuration and treatment of Er 4f electrons are not stated (P-29); how well the result matches the measured phonons is judged in E-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II p. 4; Fig. 5
- **Summary:** Standard DFT+U phonon workflow, correctly cited; agreement with data is judged under E-06.

### A-06: Literature on hybrid CF-phonon states in Ho pyrochlores

**Claim (verbatim).** "More recently, hybrid CF-phonon excitations and vibronic bound states have been reported in spin-ice systems including Ho2Ti2O7,[8] Ho2Sn2O7[9] and Ho2Ge2O7[10]" (Introduction, p. 2)

**Internal evidence.** A literature statement; no data of the paper rest on it.

**Literature.** Ref. [8] reports the vibronic bound state in Ho2Ti2O7 and states that "this crystal field splitting is not isolated to Ho2Ti2O7 but can also be found in its chemical pressure analogs, Ho2Ge2O7 and Ho2Sn2O7" [C-002]. In [8], refs. [9] and [10] of the present paper are cited only as sources for the materials Ho2Sn2O7 and Ho2Ge2O7 [C-002]. The abstract of [10] concerns chemical-pressure tuning of the spin-ice state and says nothing about phonons or vibronic states [C-004]. For [9] only the record was reached; its title, "Low temperature magnetic properties of frustrated pyrochlore ferromagnets Ho2Sn2O7 and Ho2Ti2O7", describes a magnetic study [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Cite the work that reports the result: here [8] for all three compounds.

**Strongest reading.** The statement is true, but it rests on [8], not on [9] and [10].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-002; C-004; C-005
- **Would settle it:** Replace [9] and [10] with [8], or cite works that report CF-phonon states in Ho2Sn2O7 and Ho2Ge2O7.
- **Summary:** The fact is reported in [8]; [9] and [10] are magnetic studies of the materials and do not report vibronic states.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (B-02), A-05 (E-06)
- Registry changes made in this phase: none
