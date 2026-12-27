# Phase 3: Group A: Premises taken from the literature

### A-01: CDW transition range and disorder sensitivity

**Claim (verbatim).** "Ta2NiSe7 remains metallic and exhibits a CDW phase transition in the temperature range of 52.9-62 K, with the transition being highly sensitive to crystal disorder." (Introduction, p. 2)

**Internal evidence.** Stated as background; nothing in the paper measures it.

**Literature.** Fleming et al. report anomalies near 52.5 K and attribute behaviour above it to impurities or defects [C-004, abstract]. He et al. find 62.5 K, note that earlier work gave 52.5 K, and attribute the difference to impurities [C-006]. Liu et al. give 60 K [C-008].

**Alternatives.** None relevant.

**Standard practice.** Quoting a literature range needs the end values to match the sources (P-16).

**Strongest reading.** The transition lies between about 52.5 and 62.5 K and depends on sample quality.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-004; C-006
- **Would settle it:** Correct the lower bound to the value in the cited work.
- **Summary:** The disorder sensitivity and upper end are supported; the lowest cited value is 52.5 K, not 52.9 K.

### A-02: STM gap and modulation period

**Check.** The cited abstract reports a gap of 41.0 ± 3.0 meV and a modulation of about 2b₀, at 77 and 4.2 K, on material with a CDW onset of 52.5 K [C-003]. The abstract does not say whether 41 meV is Δ or 2Δ; this matters for A-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** The abstract of the cited work reports a 41.0 ± 3.0 meV gap and a modulation of about 2b.

### A-03: Two distortions, at q and 2q

**Claim (verbatim).** "The synchrotron X-ray diffraction claimed two distinct CDWs, one at qCDW and another at 2qCDW, which corresponds to the transverse displacement of Ni and Se and longitudinal modulation of Ta atoms, respectively.[24]" (Introduction, p. 2)

**Internal evidence.** Background statement.

**Literature.** He et al. attribute the Ni and Se displacement to Spijkerman et al. and the longitudinal Ta modulation to Lüdecke, Schneider and van Smaalen (2000) [C-006]. Watson et al. also cite that 2000 study for the 2q modulation [C-001]. The abstract of Spijkerman et al. does not mention 2q [C-005]; its full text was not reached. The 2000 study was not opened [C-022].

**Alternatives.** Spijkerman et al. may report second harmonics in the full text, which was not available.

**Standard practice.** Cite the work that established each part.

**Strongest reading.** The structure has distortions at q and 2q with the stated character.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-006; C-001
- **Would settle it:** Cite Lüdecke et al. (2000) for the 2q Ta modulation.
- **Summary:** The two-distortion picture is established, but the 2q Ta part is attributed by other sources to a later study that is not cited.

### A-04: ARPES: no nesting at q, possible nesting at 2q

**Check.** Watson et al. report a total absence of plausible nesting at q and a possible nesting at 2q [C-001]. They also speculate that the 2q order may matter more for the energetics, which the paper does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited ARPES study says exactly this.

### A-05: Gate-effect observations

**Check.** Yao et al. report a nearly negligible field dependence of the onset temperature and opposite gating responses of resistivity above and below it [C-002, abstract]. Their conclusion, a dominant role for nesting, points against the one drawn next (A-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The abstract of the cited study reports both observations.

### A-06: Nesting is insufficient, cited to reference 27

**Claim (verbatim).** "Taken together, these assessments and available experimental evidence indicate that FSN is insufficient to solely drive CDW in this system.[27]" (Introduction, p. 2)

**Internal evidence.** No data of the paper bear on nesting; no susceptibility is calculated.

**Literature.** The abstract of ref. 27 ends by saying its results indicate 'the dominant role of FSN in the CDW mechanism under current debate in this system' [C-002]. That does not say nesting is insufficient, and points the other way, though a dominant role need not be the sole one. Watson et al. find no nesting at q but a possible nesting at 2q that might be energetically important [C-001]. So the literature is divided.

**Alternatives.** Nesting at 2q with q as a secondary distortion (raised in ref. 20); nesting at q in the calculation of ref. 27.

**Standard practice.** A premise attributed to a source must be what that source says. The sentence also rests on 'these assessments' (ARPES, p. 2), which support the narrower statement.

**Strongest reading.** ARPES has found no nesting at q; whether nesting (at q or 2q) drives the transition is disputed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-001
- **Would settle it:** Discuss Yao et al.'s nesting result and cite a source that supports the statement, or present the question as open.
- **Summary:** ARPES finds no nesting at q, but whether nesting is insufficient is disputed: the cited reference 27 argues for a dominant role of nesting.

### A-07: Strong-coupling ratios

**Claim (verbatim).** "For the case of Ta2NiSe7 the 2ΔCDW(0)/KBTCDW ratio ~16 > 3.52 ( ΔCDW ~ 41meV[23] and TCDW ~ 61 K) exceeding the BCS limit for weak coupling, and the ΔCDW/ħθD ratio ~ 2.2 (θD ~ 210K [13] ) also surpassses the weak coupling limit" (Introduction, p. 2)

**Internal evidence.** Recomputed: 2×41 meV / (0.08617 meV/K × 61 K) = 15.6; 41 meV / (0.08617 × 210 meV) = 2.27. The second ratio is written with ħθ_D; the dimensionally correct denominator is k_Bθ_D.

**Literature.** The 41 ± 3 meV value was measured on material with a 52.5 K onset, and its abstract does not say whether it is Δ or 2Δ [C-003]. If it is 2Δ the ratios become about 7.8 and 1.1, still above the weak-coupling values, so this ambiguity alone does not overturn the reading. Watson et al. could not resolve any CDW gap at E_F [C-001]. In one dimension, fluctuations suppress the ordering temperature to about a quarter of the mean-field value [C-017], which raises 2Δ/k_BT_CDW even for weak coupling.

**Alternatives.** Fluctuation or disorder suppression of T_CDW; a gap scale that is not the mean-field CDW gap.

**Standard practice.** A regime assignment needs a gap and a transition temperature from comparable samples and a criterion valid for the dimensionality (P-12).

**Strongest reading.** The STM gap scale is large compared with k_BT_CDW, which is suggestive of, but does not establish, strong coupling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-003; C-017; C-001
- **Would settle it:** A gap measured by a second method on crystals with the same transition temperature, with Δ or 2Δ stated.
- **Summary:** The arithmetic is right if 41 meV is Δ, but the coupling regime does not follow securely from one borrowed gap value in a quasi-1D system.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
