# Group B: Resistivity and transport quality

### B-01: Record RRR

**Claim (verbatim).** "We achieved a residual resistivity ratio of 45.5 in a 60 nm-thick film, the highest reported for this orientation" (Abstract; Sec. III.C, Fig. 6(b))

**Internal evidence.** Fig. 6(b) shows 45.5 at 60 nm, defined as ρxx(300 K)/ρxx(2 K); Fig. 6(a) is consistent with it (about 240 and 5 μΩcm).

**Literature.** Lee et al. report about 9 [C-004]; Ryu et al. about 19 [C-006]; Grutter et al. 3.5 to 5 [C-003]; Le et al. 3.0 for a film on a sacrificial layer [C-012]. One web search found no higher (111) value; that search is not exhaustive.

**Alternatives.** None for the measured number; the van der Pauw / Hall-bar geometry does not affect a ratio.

**Standard practice.** One film per thickness (P-1); no replicate.

**Strongest reading.** As written, within the literature checked.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b); C-004; C-006
- **Summary:** Measured value exceeds every (111) value found in the sources opened here.

### B-02: Previous maximum RRR of about 9

**Claim (verbatim).** "the maximum residual resistivity ratio (RRR) reported for SRO (111) films on STO (111) is only ~9,21" (Sec. I, p. 3)

**Internal evidence.** Asserted by citation.

**Literature.** [21] does report about 9 for its own (111) film [C-004]. Ryu et al. (arXiv:2002.04256) report PLD SrRuO3 on (111) SrTiO3 with RRR about 19 in the thickest film [C-006].

**Alternatives.** The authors may count only peer-reviewed values; the text says "reported".

**Standard practice.** Cite the best prior value (P-6).

**Strongest reading.** Prior values were far below 45.5 (at most about 19 in the sources found). B-01 is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; C-004
- **Would settle it:** Cite the higher prior value.
- **Summary:** A (111) film on STO(111) with RRR about 19 had been reported.

### B-03: Fermi-liquid behaviour

**Claim (verbatim).** "Temperature-dependent resistivity confirms Fermi-liquid transport below ~15 K in both coherently strained (t = 10, 20 nm) and strain-relaxed (t = 60 nm) films" (Abstract; Sec. III.C, Fig. 6(e))

**Internal evidence.** Fig. 6(e): TF about 16 K (10 nm), 15 K (20 nm), 28 K (60 nm), each ±1 K. TF is where ρxx departs by 0.1 μΩcm from a T² fit. Only the 60 nm fit is shown.

**Literature.** T² resistivity below such temperatures is usual for SrRuO3; no outside source is needed.

**Alternatives.** Magnon scattering in a ferromagnet can also give a near-T² term, so T² alone does not isolate electron-electron scattering. The fit window is not varied.

**Standard practice.** Show all three fits, the coefficients and the sensitivity of TF to the threshold (P-7).

**Strongest reading.** ρxx of the three films follows T² at low temperature. The strain labels are a separate claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(e)
- **Summary:** TF values of about 16, 15 and 28 K are plotted; the "relaxed" label is judged under A-04.

### B-04: 2 nm film and growth quality

**Claim (verbatim).** "our high-quality SRO (111) film with t = 2 nm remains conductive. This indicates that fine-tuning the growth conditions by ML-MBE suppresses disorders due to Ru vacancies and other defects.61" (Sec. III.C, p. 9)

**Internal evidence.** Fig. 6(a): the 2 nm film has ρxx of about 3000 μΩcm and an upturn below 69 K.

**Literature.** Rastogi et al. state that their (111) films become insulating at about 2.3 nm [C-007].

**Alternatives.** Thickness calibration (the 2 nm thickness comes from a rate calibrated on a 60 nm film), substrate preparation, and different criteria for "insulating" (the present film also has dρ/dT < 0 at low T). None is excluded. [61] was not opened.

**Standard practice.** Measure composition or compare films differing only in growth optimisation (P-1).

**Strongest reading.** The 2 nm film is more conductive than the reported 2.3 nm film and still localises at low temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); C-007
- **Would settle it:** Thickness of the 2 nm film measured directly, with a composition measurement.
- **Summary:** The 2 nm film turns up below 69 K; the cause of the difference from the 2.3 nm PLD film is not isolated.

### B-05: Interface disorder

**Claim (verbatim).** "The RRR decreases with decreasing t, suggesting that there is disorder near the interface between SRO and STO substrates, which is rather insensitive to cross-sectional STEM measurements." (Sec. III.C, p. 9)

**Internal evidence.** Three points: RRR about 8, 16, 45.5 at 10, 20, 60 nm.

**Literature.** No outside source is needed.

**Alternatives.** Boundary scattering at both surfaces (mean free path comparable with thickness), and the structural variants seen at 60 nm. Neither is excluded.

**Standard practice.** A thickness model separating surface and interface terms.

**Strongest reading.** Extra scattering grows as the films get thinner; interface disorder is one candidate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b)
- **Would settle it:** A fit of ρ(2 K) against thickness with a boundary-scattering term.
- **Summary:** Surface scattering in thinner films would give the same trend.

### B-06: TC unchanged by (111) strain

**Claim (verbatim).** "This contrasts with SRO (001) films on STO (001), where compressive epitaxial strain reduces TC to 152 K;7,46–48 here, despite the SRO (111) film with t = 20 nm being coherently strained in-plane, its TC remains essentially unchanged." (Sec. III.B, p. 7)

**Internal evidence.** Magnetisation gives TC = 160 K (20 nm); the dρxx/dT peak in Fig. 6(d) gives about 154.5 K for the same thickness (151.5 K at 10 nm, 155.5 K at 60 nm, ±1 K).

**Literature.** The 152 K of [7] is a resistivity-kink value for a 60 nm (001) film [C-011]. [46]-[48] were not opened.

**Alternatives.** The method of finding TC accounts for most of the 8 K contrast: like for like it is about 2.5 K (20 nm vs 60 nm).

**Standard practice.** Compare TC from the same method and thickness (P-8).

**Strongest reading.** The 20 nm (111) film has TC near the bulk value and a few kelvin above the (001) value of [7] by the same method.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(d); C-011
- **Would settle it:** TC of (001) and (111) films of equal thickness by the same method.
- **Summary:** The 152 K value is from resistivity kinks; the paper's own resistivity TC is about 154.5 K, not 160 K.

### B-07: Curie temperatures

**Check.** Fig. 4(a) shows onsets near 160 K. The criterion used to extract TC is not stated. [45] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** M(T) vanishes near 160 K for both films.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
