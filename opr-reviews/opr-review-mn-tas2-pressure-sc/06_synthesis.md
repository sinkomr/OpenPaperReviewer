# Review of "Pressure-induced superconductivity in 2H-TaS2 with dilute magnetic Mn intercalation"

| | |
|---|---|
| Paper | arXiv:2612.11181, version v1 (related DOI 10.1103/k29y-h6km, Physical Review B) |
| Notices on the paper | none found (arXiv v1 page and Crossref record checked; APS page not reachable) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that 2H-TaS2 with about 9 % intercalated Mn is a spin-glass metal at ambient pressure, shows no superconductivity above about 1.8 K from 5 to 92 GPa, and becomes superconducting above about 100 GPa, reaching zero resistance and Tc = 3.25 K at 147.2 GPa, with no structural transition resolved by lab X-ray diffraction to 132.7 GPa. The central observations hold: the transport data show the missing low-pressure superconductivity and the megabar superconductivity clearly (B-02 to B-09), and the contrast with pristine 2H-TaS2 is large and supported by the literature (E-09). What is not established is why: the paper ranks magnetic pair breaking as the main cause without a measurement that separates it from nonmagnetic effects of intercalation (E-02). The abstract's statement that the structure "differs" from pristine rests on a less sensitive measurement than the one it is compared with (D-08), and the "promising route" conclusion generalizes from one composition (F-02).

**In plain language.** The authors squeezed a layered metal containing a small amount of manganese to over a million atmospheres. Unlike the manganese-free material, which superconducts at a few kelvin over a wide pressure range, this one did not superconduct (above 1.8 K) until about a million atmospheres, and then only weakly. The measurements of this behaviour are convincing. The explanation that manganese's magnetism is mainly responsible is plausible but not tested.

## 2. What the paper establishes

- **No superconductivity above about 1.8 K from 5.3 to 91.6 GPa (B-02)**, where pristine 2H-TaS2 has Tc of roughly 4-9 K [C-003, C-007, C-001]. The 1.8 K floor is inferred from the methods and is not stated in the claim.
- **Superconductivity above about 100 GPa (B-03, B-04, B-05)**: a resistive drop from 106.4 GPa that strengthens with pressure, and at 147.2 GPa zero resistance with systematic suppression by field to 4 T (B-07). Tc = 3.25 K by the 90 % criterion (B-06), rising monotonically with pressure (B-09); µ0Hc2(0) ≈ 2.7 T and ξ ≈ 11 nm recompute correctly (B-08).
- **A substantial change from pristine 2H-TaS2 (E-09, E-05)**: the superconducting phase diagram is reshaped, with megabar Tc three to five times below pristine SC-II.
- **Ambient characterization**: c-axis expansion of about 2.2 % (A-01; the paper's "approximately 2.1 %" rounds 2.16 %), a predominantly 2H structure (A-03, from the 1.6 GPa powder refinement in Fig. 3(c)), loss of the CDW resistive anomaly (A-05), and glassy spin freezing near 14 K (A-07, A-10) with τ0 and zν′ in the cited cluster-glass ranges (A-08, A-09).
- **Normal state under pressure**: metallic throughout (C-01); a Hall-slope sign change between 9.9 and 14.2 GPa (C-02) coinciding with a minimum in R10K (C-04).
- **Structure**: no new diffraction peaks resolved to 132.7 GPa and a smooth equation of state (D-01, D-02, D-03, D-06).
- **Methods done well**: an established megabar transport configuration with a calibrated diamond Raman gauge (B-01, C-006); Hall data antisymmetrized against contact misalignment; a 3He measurement to reach zero resistance; Rietveld fits shown with difference curves; and an explicit limitations paragraph (p. 12) that states the absence of magnetic data under pressure, the unknown volume fraction and possible inhomogeneity. The paper's own caveats on XRD sensitivity (p. 9) are accurate.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Mechanism of the suppressed superconductivity (E-02).** The discussion states that "magnetic pair breaking is expected to play an important role in suppressing the native SC-I state", immediately after conceding that magnetic and nonmagnetic contributions "cannot be quantitatively separated from the present transport data" (p. 11). Only one composition was measured, there are no magnetic data under pressure, and there is no nonmagnetic-intercalant control. Nonmagnetic Cu intercalation in 2H-TaS2 [C-005, not cited by the paper] lowers the ambient-pressure Tc below 2 K at 12 % Cu, so a comparable suppression can occur without local moments, through disorder, charge transfer or lattice expansion. The abstract's weaker wording, "consistent with pair breaking" (E-01), is supported. *Resolution:* high-pressure transport on a nonmagnetic analogue at similar x in the same setup.

**Structural difference from pristine 2H-TaS2 (D-08).** The abstract says the absence of a resolvable transition "differs from the structural modification reported" in pristine 2H-TaS2. The body concedes that the present lab-source XRD is "less sensitive to weak additional reflections than the synchrotron XRD measurements used to identify the high-pressure structural modification in pristine 2H-TaS2" (p. 9). The established statement is narrower: no modification was detected here with lab XRD up to 132.7 GPa. *Resolution:* synchrotron XRD on this material from 80 to 150 GPa.

**"Establishing … a promising route" (F-02).** One composition, whose superconductivity is weaker and appears at higher pressure than in the parent, shows that dilute magnetic intercalation changes the phase diagram. It does not establish a route to new superconductivity, nor generality. *Resolution:* at least one further composition showing a systematic dependence.

## 4. Minor and cosmetic points

- Hall carrier assignment (C-03): a single 10 K Hall slope, measured below the Mn freezing temperature, may include an anomalous Hall term and multiband compensation; "dominant electron-type carriers" is not shown.
- "Electronic reconstruction" (C-05, E-07) and the c/a link to superconductivity (C-07) are hypotheses resting on coincidences in pressure; no electronic-structure probe is offered.
- The c/a upturn above 75 GPa (D-04) is about 1 %, shown without uncertainties, in a solid c-BN medium where deviatoric stress can shift c/a; the electronic topological transition scenario (D-05) has no evidence offered.
- The absence of superconductivity is established only above about 1.8 K; the claim should state the temperature floor (B-02).
- No uncertainties on Tc, Hc2, τ0, zν′, TSG, lattice parameters or pressures; τ0 and zν′ quoted to four significant figures; fit sensitivity to TSG not explored (A-08).
- The Mydosh parameter, computable from the paper's own values, is about 0.011, nearer canonical than cluster spin-glass values in the cited range [C-004]; the cluster assignment rests on τ0 and on the cited series study (A-09, A-10).
- Zero resistance is shown at one pressure only; residual resistance and resolution not given; the transition at 147.2 GPa is about 1.7 K wide (B-05).
- Number of crystals and DAC loadings not stated; whether the 3He run used the same loading not stated.
- Three claims depend only on the missing Supplemental Material and could not be evaluated: absence of Mn superlattice (A-04), field-dependent resistivity (A-06), d002 comparison (D-07).
- Cosmetic: the c-axis expansion (12.32 − 12.06)/12.06 is 2.16 %, stated as "approximately 2.1 %"; reference [41] contains a placeholder URL.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [9] Dong et al. 2022 (C-001, abstract only): supports in part. Confirms SC-II near 86 GPa with Tc 9.6-16.4 K, a structural modification and increased hole density. SC-I Tc values, the Bragg-reflection details and pristine resistance behaviour could not be checked (full text 403).
- [37] Li et al. 2026 (C-002, abstract only): supports in part. Confirms the composition range and a cluster spin glass for x ≤ 0.206; TEM, lattice and Hall details not checked.
- [11] Freitas et al. 2016 (C-003, full text): supports. Pristine Tc rises to 8.5 K at 9.5 GPa.
- [44] Kumar et al. 2020 (C-004, full text): supports the τ0 and zν ranges as used.
- [8] Zhao et al. 2020 (C-007, abstract) and [40] Akahama & Kawamura 2006 (C-006, abstract) support their uses.
- Not cited by the paper but relevant: Wagner et al. 2008 on CuxTaS2 (C-005, full text).
- All 45 paper references with identifiers have matching bibliographic records; [21] carries two correction notices (background only).

## 7. Methods

- High-pressure transport (Topic 1): standard megabar setup and gauge; pressure uncertainties, gradients and low-temperature readings not reported.
- Superconductivity evidence (Topic 2): zero resistance plus field suppression, the usual megabar standard; volume fraction unknown, as acknowledged.
- High-pressure XRD (Topic 3): adequate for gross transitions; lab source, room temperature, solid medium, no lattice-parameter uncertainties.
- Hall (Topic 4): measurement sound; carrier-type interpretation not separated from anomalous Hall and multiband effects.
- Samples (Topic 5): composition and homogeneity deferred to [37]; not checkable here.
- Fits (Topic 6): methods appropriate; uncertainties and correlations not reported.
- Replication (Topic 7): number of loadings and crystals not stated.
- Availability (Topic 8): no data statement; Supplemental Material not available.

## 8. What would settle the open questions

1. High-pressure transport on a nonmagnetic intercalant analogue (for example CuxTaS2, x ≈ 0.09) over 5-100 GPa in the same setup (E-02). *Smallest set for the Major findings, with items 2 and 3.*
2. Synchrotron XRD on 2H-Mn0.089TaS2 from 80 to 150 GPa, ideally in a soft medium and with lattice-parameter uncertainties (D-08, D-04).
3. Measurements on at least one further Mn composition under pressure (F-02).
4. A second DAC loading reproducing both the absence of superconductivity at 5-90 GPa and the megabar transition, with pressure error bars (B-02, B-05).
5. Hall data above the freezing temperature at the same pressures (C-03, C-05).
6. Transport below 1.8 K at intermediate pressures to set the floor on the absence of superconductivity (B-02).
7. The Supplemental Material (A-04, A-06, D-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: predominantly retains 2H framework | established |
| A-04: no ordered Mn superlattice | not established (evidence in missing supplement) |
| A-10: ambient ground state is a cluster spin glass | established |
| B-02: no superconductivity at low/intermediate pressure, unlike pristine | established |
| B-04: superconducting signatures emerge near 100 GPa, enhanced with pressure | established |
| B-05: zero resistance confirms superconductivity | established |
| B-06: Tc reaches 3.25 K at 147.2 GPa | established |
| C-02: Hall sign reversal between 9.9 and 14.2 GPa | established |
| D-02: no resolvable structural transition to 132.7 GPa | established |
| D-08: differs from pristine structural modification | established in part |
| E-01: consistent with pair breaking by Mn moments | established |
| E-09: Mn intercalation substantially reshapes superconducting behaviour | established |
| F-02: establishes a promising route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | c-axis 12.06 to 12.32 Å, about 2.1 % | 1 | Supported | none | High |
| A-02 | expansion consistent with Mn in vdW gaps | 1 | Supported | none | Medium |
| A-03 | predominantly 2H framework | 1 | Supported | none | Medium |
| A-04 | no ordered Mn superlattice | 1 | Cannot Evaluate | Minor | Low |
| A-05 | CDW anomaly absent | 1 | Supported | none | High |
| A-06 | field reduces low-T resistivity | 1 | Cannot Evaluate | Minor | Low |
| A-07 | frequency-dependent χ′ peak | 1 | Supported | none | High |
| A-08 | TSG, τ0, zν′ values | 1 | Supported | none | Medium |
| A-09 | values typical of cluster glass | 2 | Supported | none | Medium |
| A-10 | ground state is cluster spin glass | 2 | Supported | none | Medium |
| B-01 | Raman-edge pressure calibration | 1 | Supported | none | Medium |
| B-02 | no SC at low/intermediate pressure, unlike pristine | 2 | Supported | none | Medium |
| B-03 | downturn from 106.4 GPa | 1 | Supported | none | High |
| B-04 | SC signatures near 100 GPa | 2 | Supported | none | High |
| B-05 | zero resistance confirms SC | 2 | Supported | none | Medium |
| B-06 | Tc 3.25 K at 147.2 GPa | 2 | Supported | none | High |
| B-07 | field suppression | 1 | Supported | none | High |
| B-08 | Hc2(0) ≈ 2.7 T, ξ ≈ 11 nm | 1 | Supported | none | High |
| B-09 | Tc increases monotonically | 1 | Supported | none | High |
| C-01 | metallic at all pressures | 1 | Supported | none | High |
| C-02 | Hall sign change 9.9-14.2 GPa | 1 | Supported | none | High |
| C-03 | dominant electron carriers | 1 | Partially Supported | Minor | Medium |
| C-04 | R10K minimum near sign change | 1 | Supported | none | High |
| C-05 | coincidence suggests electronic reconstruction | 2 | Partially Supported | Minor | Medium |
| C-06 | three regimes | 1 | Supported | none | High |
| C-07 | c/a link to transport and SC | 2 | Partially Supported | Minor | Medium |
| D-01 | no new peaks | 1 | Supported | none | High |
| D-02 | no resolvable transition to 132.7 GPa | 2 | Supported | none | Medium |
| D-03 | P63/mmc describes all patterns | 1 | Supported | none | Medium |
| D-04 | c/a upturn above 75 GPa | 2 | Partially Supported | Minor | Medium |
| D-05 | electronic topological transition scenario | 2 | Unsupported | Minor | High |
| D-06 | Birch-Murnaghan parameters | 1 | Supported | none | Medium |
| D-07 | d002 larger than pristine | 1 | Cannot Evaluate | Minor | Low |
| D-08 | differs from pristine modification | 2 | Partially Supported | Major | Medium |
| E-01 | consistent with pair breaking | 2 | Supported | none | Medium |
| E-02 | magnetic pair breaking plays important role | 2 | Unsupported | Major | Medium |
| E-03 | spin glass implies magnetic disorder | 1 | Supported | none | High |
| E-04 | pristine SC-II near 86 GPa [9] | 1 | Supported | none | Medium |
| E-05 | SC only at extreme compression, much lower Tc | 1 | Supported | none | Medium |
| E-06 | shared broad features with pristine | 1 | Supported | none | Low |
| E-07 | electronic reconstruction in both systems | 2 | Unsupported | Minor | Medium |
| E-08 | no direct evidence for unconventional pairing | 1 | Supported | none | High |
| E-09 | Mn intercalation reshapes SC behaviour | 2 | Supported | none | Medium |
| F-01 | impact largely unexplored | 1 | Supported | none | Low |
| F-02 | promising route | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dong et al., Adv. Mater. 34, 2103168 (2022) [paper ref. 9] | abstract | confirmed |
| C-002 | Li et al., J. Am. Chem. Soc. 148, 13644 (2026) [paper ref. 37] | abstract | confirmed |
| C-003 | Freitas et al., Phys. Rev. B 93, 184512 (2016) [paper ref. 11] | full_text | confirmed |
| C-004 | Kumar et al., Phys. Rev. B 102, 184414 (2020) [paper ref. 44] | full_text | confirmed |
| C-005 | Wagner et al., Phys. Rev. B 78, 104520 (2008) [not cited by the paper] | full_text | confirmed |
| C-006 | Akahama & Kawamura, J. Appl. Phys. 100, 043516 (2006) [paper ref. 40] | abstract | confirmed |
| C-007 | Zhao et al., Phys. Rev. B 101, 134506 (2020) [paper ref. 8] | abstract | confirmed |
| C-008 | Abrikosov & Gor'kov, Sov. Phys. JETP 12, 1243 (1961) [paper ref. 34] | none | unverified |

## Appendix C: Limits of this review

- The Supplemental Material (Figs. S1-S3) was not available: not on arXiv, and the APS page returned HTTP 403. A-04, A-06 and D-07 are Cannot Evaluate for this reason.
- [9] and [37], the two references the paper leans on most, were read only as abstracts (publisher pages returned 403; no preprints found). Statements about their detailed content (SC-I values in [9], TEM and Hall data in [37], pristine resistance behaviour) are unverified; E-06 carries Low confidence for this reason.
- [34] (Abrikosov-Gor'kov) was not opened; no verdict rests on it.
- No raw data were available; values were read from figures rendered at 100-250 dpi.
- The novelty check (F-01) was a limited arXiv title search, not a full literature search.
- This run had no sub-agent tool, so Phase 7 verification was done in the same context that wrote the review, not in a fresh one.
