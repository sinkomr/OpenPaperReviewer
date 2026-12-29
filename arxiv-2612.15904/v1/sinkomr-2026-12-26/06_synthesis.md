# Review of "High-temperature oxidation behavior of neutron-irradiated tungsten in an 80% Ar-20% O2 gas mixture"

| | |
|---|---|
| Paper | arXiv:2612.15904, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper oxidizes three neutron-irradiated W discs, unirradiated W and W–10%Re in 20% O2/Ar at 873–1173 K. The main observations stand: irradiated and unirradiated W gain mass at comparable rates (ratios 0.65–1.8, one specimen each), and after oxidation the irradiated specimens and the alloy are dark while unirradiated W is yellow. The proposal that transmutation Re blackens irradiated W is not established: no irradiated specimen was analysed for composition or phase, the alloy holds at least 16 times more Re than the paper's own estimate for the irradiated discs, and it oxidizes much more slowly while they do not. The mass gains are only partly linear, which weakens the inference of interfacial reaction control.

**In plain language.** Tungsten that had been in a nuclear reactor burned in oxygen about as fast as fresh tungsten, within roughly a factor of two, but ended up a different colour. The paper suggests that a little rhenium made in the reactor causes the colour. It has not shown this.

## 2. What the paper establishes

- Irradiated and unirradiated W have comparable weight-gain rates under these conditions (B-02).
- Irradiated W_1 ends dark after oxidation to 1173 K, with W_2 and W_3 reported the same (C-01); unirradiated W is yellow from 973 K (C-02); W–10%Re stays dark (C-03).
- The alloy gains mass more slowly than W at every temperature (B-06) and swells less (C-04), with a different crack and grain morphology (C-05, C-06).
- The loss of near-surface Re signal is consistent with Re oxide volatilization (D-02), and the alloy's colour and XRD are compatible with a suboxide, without identifying one (E-02).
- Unirradiated W forms a cracked scale, consistent with the large volume expansion (B-11); WO2.72 is present at 873 K (D-03).
- The capsule's thermal-neutron shield (A-01) and an oxygen supply far above uptake (B-08) are sound. Irradiated bulk W data at three irradiation temperatures are a useful measurement.

## 3. Main problems

### 3.1 Critical

#### I-1: Transmutation Re as the cause of the dark scale (E-04)

The support is a colour analogy with W–10%Re, about 9.9 at% Re, against an estimated ≤0.6 at% in the irradiated discs (A-02, itself resting on an unopened source). No irradiated specimen has composition, phase or surface data. The analogy also splits on kinetics: at 973–1173 K the alloy's rate is 0.16–0.43 of unirradiated W, while the irradiated discs are at 0.84–1.78. Irradiation defects, deposits on uncleaned surfaces, Os and capsule thermal history are not tested. To resolve: oxidize unirradiated W with about 0.5 at% Re and a re-polished irradiated disc at 1173 K, and analyse both.

### 3.2 Major

#### I-2: Linearity and the rate-controlling step (B-01, B-09, B-10)

Fig. 1 slopes drift by 30–40% in several traces and double for W_1 at 1073 K between the 3–8 and 18–23 min windows. A linear gain would rule out control by diffusion through the whole thickening scale, but not through a dense inner layer of constant thickness. Li et al. report such a WO2.72 layer for W in air, although they themselves read the later linear stage as surface-limited; at 850 °C they reach it only after about 200 min, against about 25 min here (C-001). The data show continuing, largely non-protective oxidation; a pO2 series and time-resolved cross-sections would identify the step.

#### I-3: Re and oxygen-deficient oxides (E-03)

The alloy scale is dark and its near-surface Re signal fades, but no oxygen stoichiometry is measured, and the XRD at 1173 K is the same as for the yellow scale on W. "May favor" is therefore a hypothesis without a measurement linking Re loss to oxygen deficiency. A phase and stoichiometry analysis of the alloy scale with a Re depth profile would test it.

#### I-4: Attributing the colour change to irradiation (E-05)

The colour difference is real, but the irradiated discs were not cleaned and have a capsule history the control lacks. All three shared one capsule, so their agreement does not exclude a deposit. A re-polished irradiated disc would separate surface deposits from bulk irradiation effects.

## 4. Minor and cosmetic points

- A-02: the Re estimate assumes proportionality to dpa (Cannot Evaluate).
- B-02 (supported) would be stronger with a rate table, per-area values and replicates; all three irradiated discs are faster than unirradiated W at 1173 K (1.2–1.8 times).
- B-03: ordering with irradiation temperature at three of four temperatures, unreplicated.
- B-04: Arrhenius behaviour is rough (residual factors 0.68–1.5).
- B-05: "approximately 120 kJ/mol" does not match the plotted line (about 142); a fit to the four points gives 133 ± 16.
- D-02 (supported): spectra follow 3 keV Ar+ sputtering, which can reduce WO3 to metal (C-004, abstract), and metallic W is seen even after 1173 K, so the sputtered surface may not represent the scale.
- D-04, D-05: the WO2.9 reference plotted in Fig. 8 is an ordered structure that does differ from WO3, and its main lines are largely missing from the measured patterns; peaks near 44–46° are unassigned. Measured WO2.9 powder has the same peak positions as WO3 (C-001), so the conclusion that XRD cannot separate them holds, but the paper should say so with a matching reference.

![Reference patterns of WO3 and WO2.9 from the paper's Fig. 8](figures/fig8_references.png)

*Compare the strong lines of the plotted WO2.9 structure near 20.6°, 32.3° and 40.1°, absent from WO3. From Fig. 8 of Kobayashi et al., arXiv:2612.15904v1; cropped to the two upper reference panels (2θ axis 20–65°, not shown).*

- E-01: WO2 is reported as brown, not black.
- E-06: no composition mapping of the mounds.
- [30] is cited with [6] for the Pilling–Bedworth ratio and suboxide colours; [30] gives no such ratio and no violet WO2.72 (C-003). The ratio itself agrees with C-001.
- Rates are per specimen (mg/min), not per area; "Elapased" in Fig. 1a.

## 6. References

Li et al. [23] supports the activation-energy comparison and reports that XRD cannot separate WO2.9 from WO3 (read as its arXiv version). Garrison et al. [17] supports the capsule description. Zhou et al. [30] supports its use only in part: no Pilling–Bedworth ratio and no violet colour for WO2.72. Otsuka [14], Nobuta [21], Nagy [22], Weil and Schubert [31] and Abernethy [6] could not be opened. Records checked by DOI showed no mismatch or notice.

## 7. Methods

Sequential TGA on one specimen per condition without fit windows or uncertainties; unmeasured transmutation and uncleaned surfaces; sputtered XPS without controls; visual XRD matching; no data statement. Sound: identical disc geometry, Ar baseline stabilization, ample oxygen, a shielded capsule with three irradiation temperatures.

## 8. What would settle the open questions

1. (Smallest set for I-1) Oxidize W–0.5%Re and a re-polished irradiated disc at 1173 K beside pure W; measure Re/Os and phase of the irradiated scale.
2. Replicate isothermal runs on fresh discs with per-area rates and uncertainties.
3. Raman or unsputtered XPS of dark and yellow scales; cross-section Re profile.
4. Whole-pattern XRD fits.
5. Inner-layer thickness with time, and a pO2 series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: nearly linear weight gain | established in part |
| B-02: comparable rates | established |
| B-10: interfacial reaction control | established in part |
| B-11: cracks consistent with non-protective growth | established |
| C-01: irradiated scales black | established |
| C-02: unirradiated W yellow | established |
| C-03: alloy scale black | established |
| E-03: Re may favour oxygen-deficient oxides | established in part |
| E-04: transmutation Re blackens irradiated W | not established |
| E-05: irradiation changed scale appearance | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | thermal-shielded irradiation | 1 | Supported | none | High |
| A-02 | Re content estimate | 2 | Cannot Evaluate | Minor | Low |
| B-01 | linearity of the weight gain | 1 | Partially Supported | Major | High |
| B-02 | "comparable" rates | 2 | Supported | none | Medium |
| B-03 | no dependence on irradiation condition | 2 | Partially Supported | Minor | Medium |
| B-04 | Arrhenius-type increase | 1 | Partially Supported | Minor | High |
| B-05 | activation energy | 1 | Partially Supported | Minor | High |
| B-06 | alloy gains less | 1 | Supported | none | High |
| B-07 | volatilization offsets gain | 1 | Supported | none | Medium |
| B-08 | oxygen supply | 1 | Supported | none | High |
| B-09 | oxide diffusion not rate-limiting | 2 | Partially Supported | Major | Medium |
| B-10 | interfacial reaction control | 2 | Partially Supported | Major | Medium |
| B-11 | cracks and volume expansion | 1 | Supported | none | Medium |
| C-01 | black scale on irradiated specimens | 2 | Supported | none | Medium |
| C-02 | yellow unirradiated W | 1 | Supported | none | High |
| C-03 | black alloy scale | 1 | Supported | none | High |
| C-04 | smaller swelling of alloy | 1 | Supported | none | Medium |
| C-05 | crack morphology | 1 | Supported | none | High |
| C-06 | intergranular voids | 1 | Supported | none | High |
| D-01 | W 4f shift | 1 | Supported | none | High |
| D-02 | Re signal and volatilization | 2 | Supported | none | Medium |
| D-03 | WO2.72 at 873 K | 1 | Supported | none | Medium |
| D-04 | match to WO2.9 and WO3 | 2 | Partially Supported | Minor | Medium |
| D-05 | WO2.9 and WO3 patterns indistinguishable | 2 | Partially Supported | Minor | Medium |
| E-01 | oxide colours | 1 | Partially Supported | Cosmetic | Medium |
| E-02 | dark scale compatible with suboxides | 2 | Supported | none | Medium |
| E-03 | Re favours oxygen-deficient oxides | 2 | Partially Supported | Major | Medium |
| E-04 | transmutation Re blackens irradiated W | 3 | Unsupported | Critical | Medium |
| E-05 | irradiation changed the scale appearance | 2 | Partially Supported | Major | Medium |
| E-06 | mounds from local Re volatilization | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al. 2025 [23] | full_text | confirmed |
| C-002 | Garrison et al. 2019 [17] | full_text | confirmed |
| C-003 | Zhou et al. 2024 [30] | full_text | confirmed |
| C-004 | Xie et al. 2012 (XPS reduction of WO3) | abstract | confirmed |
| C-005 | Koyanagi et al. 2017 [7] | full_text | confirmed |
| C-006 | Nobuta et al. 2022 [21] | none | unverified |
| C-007 | Otsuka et al. 2020 [14] | none | unverified |
| C-008 | Weil and Schubert 2013 [31] | none | unverified |
| C-009 | Nagy and Humphry-Baker 2022 [22] | none | unverified |
| C-010 | Abernethy 2017 [6] | none | unverified |

## Appendix C: Limits of this review

- Five cited sources not opened (above); preprint or submitted versions read for [23] and [17].
- Raw data not available; values come from figure vector paths (about 1% on plotted values, plus marker-centre placement), with no information on experimental scatter.
- The oxide-thickness estimate used for D-02 (about 30 µm on the alloy at 1173 K) is order of magnitude only.
- No supplementary material exists to check.
