# Review of "Pressure Evolution of the Superconducting Order Parameter of Kagome Superconductor CsV3Sb5"

| | |
|---|---|
| Paper | arXiv:2610.16253v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports directional soft point-contact spectra of CsV3Sb5 under hydrostatic pressure up to 2.1 GPa. It reads two s-wave gaps from c-axis spectra, an anisotropic gap from ab-plane spectra, a rise of the averaged coupling ratio between P1 and P2, a suppression of ab-plane anisotropy, and a peak-dip-hump feature. The spectra themselves, their broadening under pressure and a small-gap ratio below 3.52 stand. The quantitative pressure dependence does not follow from the paper's own numbers: the ratios in Fig. 4 imply transition temperatures that differ from the Andreev temperatures in Fig. 2 by up to 1.5 K. The anisotropy suppression and the peak-dip-hump feature are not established. One ab-plane panel (Fig. 5o, at the 0.65 GPa position) repeats the 0.98 GPa panel (Fig. 5q).

**In plain language.** The researchers squeezed a superconducting crystal and measured how electrons cross a metal contact on it, to learn about the energy gap that protects superconductivity. The measurements show that the signal changes with pressure. Several of the specific conclusions drawn from it do not yet follow from what is plotted. Some numbers disagree between figures and need to be corrected or explained.

## 2. What the paper establishes

- Andreev-like conductance enhancement is observed for both current directions at 0.30 K under pressure, with temperature series at six pressures each (Figs. 3, 5). The dual directional geometry, the low base temperature and measuring the gap-opening temperature on the junction itself are sound practice; the pressure gauge is standard.
- The double dome at P1 ≈ 0.7 and P2 ≈ 2 GPa is as the cited work reports it (B-01).
- The gap-opening temperature TcA shows no dip through the window as deep as the resistive one (B-02); this holds near the resistive onset (B-03).
- TcA lies within the resistive transition at 0.18 and 1.58 GPa (part of A-04).
- In the two-gap fit the small-gap ratio stays below 3.52 at every pressure, whichever Tc is used (D-02).
- At low pressure the ab-plane zero-bias peak agrees with the prior ambient-pressure report (E-01), and it broadens with pressure.
- At 0.98–1.78 GPa a two-gap fit follows the c-axis spectra much more closely than the one-gap curve shown (C-01, part of C-02).

## 3. Main problems

### 3.1 Critical

#### I-1: Suppression of ab-plane anisotropy is not established (E-05)

The fitted r falls from 0.80 to 0.30, but the model changes from one gap to two between 0.18 and 0.55 GPa, with two gaps, a weight, r and unreported Z and Γ free. No uncertainty or uniqueness test is given. The fits miss the flanks at 0.98–1.19 GPa. r already falls below P1, although the text says "above P1". The broadening of the peak (about 0.9 to 1.8 mV) is real; its assignment to anisotropy is not shown. Resolution: fits with all parameters reported and r shown to be constrained, on two junctions.

#### I-2: Peak-dip-hump and bosonic coupling are not established (E-07, E-08)

The arrows near 3 mV in Fig. 5c–f mark undulations of about 0.01 or less in G/GN. Spectra without arrows at 0.18 and 0.55 GPa have structure of 0.01–0.02 between 1 and 2.5 mV. No mode energy, temperature dependence or derivative spectrum is given. The STM work cited for a bosonic mode sees features near 1.2–1.4 meV [C-010] and was not a pressure study. Resolution: raw spectra and second derivatives showing a symmetric feature that appears above a stated pressure.

### 3.2 Major

#### I-3: The coupling ratios do not follow from the plotted gaps and TcA (D-03, D-08, D-07, D-01)

Fig. 4b's ratios and Δavg imply Tc = 3.6, 4.8, 5.0 and 5.6 K at 0.42, 0.62, 1.19 and 1.39 GPa, against TcA = 5.15, 5.75, 5.9 and 6.1 K in Fig. 2d. Fig. 3 uses a third set (for example 6.4 K at 1.19 GPa). Using Fig. 4b's Δavg with Fig. 2d's TcA:

| P (GPa) | 0.18 | 0.42 | 0.55 | 0.62 | 0.78 | 0.98 | 1.19 | 1.39 | 1.57 | 1.78 | 2.06 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Plotted 2Δavg/kBTc | 2.48 | 2.46 | 2.32 | 2.42 | 2.24 | 2.68 | 3.36 | 3.22 | 3.12 | 2.69 | 2.72 |
| Recomputed | 2.53 | 1.74 | 1.95 | 2.03 | 2.19 | 2.50 | 2.85 | 2.96 | 3.15 | 2.70 | 2.74 |

The maximum moves from 1.19 to 1.57 GPa, so the stated coincidence with the largest δTc fails (D-08). Fig. 4a and 4b agree with each other, so both rest on the lower Tc values. A rise between about 0.4 and 1.6 GPa survives (D-07), but the 0.18 GPa point rivals the window. Separately, the large-gap ratio is below 3.52 at 1.78 and 2.06 GPa in the paper's own Fig. 4a, which the abstract does not say (D-01). Resolution: a table of Δ, ω and Tc per pressure with uncertainties, and a recomputed Fig. 4.

#### I-4: The BTK fits miss dips and flanks, and the contact regime is not shown (C-06, A-01)

At 0.65–1.39 GPa the c-axis data dip below 1 at 1.5–2.5 mV while the fits stay above. BTK theory does not produce such dips, which are associated with non-ideal contacts [C-007][C-008]. Z, Γ, normalisation and residuals are not reported, and a resistance range alone does not show ballistic transport. Fits are shown for six of eleven pressures. Resolution: dip-free contacts or a model including them, with all parameters.

#### I-5: No replication is documented (A-02)

No number of crystals or junctions is given and no repeat appears, so a change of one contact cannot be told apart from a pressure effect.

#### I-6: Two-gap structure is resolved only from 0.98 GPa, and prior results differ (C-02)

At 0.18–0.65 GPa the large gap carries 8–14% of the fit and one- and two-gap curves nearly coincide. Under pressure, prior point-contact work reports one gap with much larger ratios [C-002], or three gaps with the one above 3.52 only between P1 and P2 [C-003] (abstract only). The paper does not compare its gap results with either. Its ambient-pressure preprint has a large-gap weight near 0.40 [C-005], against 8% at 0.18 GPa.

#### I-7: The large-gap weight disagrees between figures (C-05)

Fig. 3d prints ω = 34% at 1.19 GPa; Fig. 4a plots about 44%, and Fig. 4b's Δavg uses 44%. With 34% the recomputed ratio at 1.19 GPa is 2.64.

#### I-8: The temperature series does not validate the fits (C-07)

The extracted gaps lie far below the BCS curves drawn with them (about 0.30 against 0.9 meV at 1.19 GPa and 4 K). The departure is not discussed.

#### I-9: The ab-plane anisotropy rests on prior ambient work more than on these fits (E-03, E-04)

The single anisotropic-gap fit at 0.18 GPa lies above the data on both flanks, and no isotropic fit is shown. Anisotropy at ambient pressure is supported by the group's preprint [C-005], which also reports that an isotropic two-gap model fails there, and by penetration-depth work [C-009]. "Strongly anisotropic" therefore holds at most at low pressure.

## 4. Minor and cosmetic points

- One Δ(T) panel repeats another: Fig. 5o and 5q show the same points, error bars and curves (E-06). The values are those of 0.98 GPa; the 0.65 GPa fit in Fig. 5c gives 0.88 and 0.41 meV, and its spectra have nearly vanished at 5.0 K, not 6.0 K. The r(P) trend rests on Fig. 5a–f, so replacing the panel changes no conclusion.

![Fig. 5o beside Fig. 5q, showing identical data](figures/fig5_o_q.png)

*What to look at: every point, error bar and curve coincides. From Fig. 5 of Zuo et al., arXiv:2610.16253v1; panels (o) and (q) cropped, enlarged and placed side by side.*

- TcA and TcR coincide by different criteria (A-04): near the resistive onset at 1.58 GPa, near zero resistance at 0.18 GPa, where Fig. 2d also plots 3.35 K against about 3.9 K in Fig. 2a.
- The paper quotes a 0.1 meV gap minimum from ref. 36; its preprint [C-005] gives about 0.15 meV.
- Text gaps at 0.18 GPa (0.78, 0.43 meV) disagree with Fig. 3a (0.74, 0.33) (C-03).
- Δavg is not monotonic (D-05); the "mild downward trend" holds only below 0.8 GPa (D-06).
- HHW at 0.98 GPa reads about 1.7 mV, not 2.0 (E-02).
- The 0.42 GPa spectrum is not shown (C-04).
- Excess conductance is "greatly", not "fully", suppressed in the cited abstract (A-03).
- MgB2 resemblance is qualitative (D-04). The electronic-structure, CDW and Ti-doping statements are untested (D-09, F-01, E-09). TcR criteria are undefined (B-03).
- Panel references are wrong: Fig. 1(a) for the TcR–TcA coincidence, Fig. 1(c),(d) for the spectra, Fig. 3(b) for 0.42 GPa, Fig. 3(c) for 0.65 GPa. Fig. 4a and 4b points sit at different horizontal positions under one pressure axis. "shew" and "ACKNOMLEDMENTS" are misspelled.
- Reference list: the printed titles of refs. 16, 17, 18, 19, 22, 26 and 27 differ from the registry titles at the same journal, volume and page; ref. 27's record is a PbTaSe2 study; ref. 21's printed title (on KV3Sb5) differs from the record's title (on CsV3Sb5); ref. 13 prints a different article number.

## 6. References

Refs. 20 and 29 (read as preprints) support their use. Ref. 36 (preprint) supports in part: it gives a 0.15 meV gap minimum, not 0.1 meV. Ref. 28 (abstract) supports the TcA statement but reports a different gap picture. Ref. 32 (abstract) supports in part. Ref. 31 could not be judged from its abstract.

## 7. Methods

Sound: directional junctions, 0.30 K base temperature, temperature series, junction-based TcA, Pb pressure gauge. Gaps: contact regime and dips; unreported Z, Γ and normalisation; three inconsistent Tc sets; figure and text mismatches; no junction count, uncertainties on fitted values, data or code statement.

## 8. What would settle the open questions

The first three would resolve the Critical findings and the largest Major one.

1. A table per pressure and junction of Δ, ω, r, Z, Γ and Tc with uncertainties, and Fig. 4 recomputed from it.
2. Uniqueness tests for r, and isotropic against anisotropic fits, on a second junction.
3. Raw spectra and second derivatives for the claimed peak-dip-hump, with a control pressure.
4. The correct 0.65 GPa panel of Fig. 5.
5. Contacts without dips, or dip-inclusive modelling.
6. A comparison with the gap results of refs. 28 and 29.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: two s-wave gaps along c | established in part |
| D-01: large-gap ratio above 3.52 | established in part |
| D-02: small-gap ratio below 3.52 | established |
| D-07: average ratio enhanced between P1 and P2 | established in part |
| E-04: strongly anisotropic ab-plane gap | established in part |
| E-05: anisotropy suppressed by pressure | not established |
| E-07: peak-dip-hump emerges | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ballistic contacts | 2 | Unsupported | Major | Medium |
| A-02 | Reliability and reproducibility | 2 | Unsupported | Major | High |
| A-03 | Excess conductance suppressed | 1 | Partially Supported | Minor | Medium |
| A-04 | TcA equals TcR | 2 | Partially Supported | Minor | Medium |
| B-01 | Double dome in the literature | 1 | Supported | — | High |
| B-02 | TcA has no dome | 2 | Supported | — | Medium |
| B-03 | Dome not tied to gap opening | 2 | Partially Supported | Minor | Medium |
| C-01 | Two gaps fit better than one | 2 | Partially Supported | Minor | Medium |
| C-02 | Two distinct s-wave gaps | 2 | Partially Supported | Major | Medium |
| C-03 | Gap values at 0.18 GPa | 1 | Contradicted | Minor | High |
| C-04 | Unchanged at 0.42 GPa | 1 | Cannot Evaluate | Minor | High |
| C-05 | Large-gap weight grows | 2 | Partially Supported | Major | Medium |
| C-06 | All spectra well fitted | 2 | Contradicted | Major | High |
| C-07 | Temperature dependence verifies fits | 2 | Unsupported | Major | High |
| D-01 | Large gap above BCS value | 2 | Partially Supported | Major | High |
| D-02 | Small gap below BCS value | 2 | Supported | — | Medium |
| D-03 | Ratios from TcA | 2 | Contradicted | Major | High |
| D-04 | Resemblance to MgB2 | 1 | Partially Supported | Minor | Medium |
| D-05 | Average gap monotonic | 1 | Contradicted | Minor | High |
| D-06 | Downward trend of average ratio | 1 | Partially Supported | Minor | High |
| D-07 | Average coupling enhanced in window | 2 | Partially Supported | Major | Medium |
| D-08 | Maximum at 1.19 GPa | 2 | Contradicted | Major | High |
| D-09 | Electronic structure contributes | 2 | Unsupported | Minor | High |
| E-01 | Low-pressure zero-bias peak | 1 | Supported | — | High |
| E-02 | Peak widths under pressure | 1 | Contradicted | Minor | Medium |
| E-03 | Model reproduces low-T data | 2 | Partially Supported | Major | High |
| E-04 | Anisotropic gap in the ab plane | 2 | Partially Supported | Major | Medium |
| E-05 | Anisotropy suppressed by pressure | 2 | Unsupported | Critical | Medium |
| E-06 | Temperature dependence of ab gaps | 2 | Contradicted | Minor | High |
| E-07 | Peak-dip-hump emerges | 2 | Unsupported | Critical | High |
| E-08 | Bosonic coupling enhanced near P1 | 3 | Unsupported | Major | High |
| E-09 | Analogy with Ti doping | 2 | Unsupported | Minor | Medium |
| F-01 | New light on CDW and SC | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yu et al., Nat. Commun. 12, 3645 (2021), doi:10.1038/s41467-021-23928-w, https://arxiv.org/pdf/2106.07896 | full_text | confirmed |
| C-002 | Wen et al., Sci. Bull. 68, 259 (2023), doi:10.1016/j.scib.2023.01.020, https://arxiv.org/pdf/2211.15102 | full_text | confirmed |
| C-003 | Zhang et al., Sci. China Phys. Mech. Astron. 66, 227411 (2023), doi:10.1007/s11433-022-1979-y (abstract via OpenAlex) | abstract | confirmed |
| C-004 | He et al., Phys. Rev. B 106, 104510 (2022), doi:10.1103/PhysRevB.106.104510 (abstract via OpenAlex) | abstract | confirmed |
| C-005 | Zhao et al., preprint of ref. 36 (Chin. Phys. B 35, 057405), arXiv:2509.06066 | full_text | confirmed |
| C-006 | Blonder and Tinkham, Phys. Rev. B 27, 112 (1983), doi:10.1103/PhysRevB.27.112 (abstract via OpenAlex) | abstract | confirmed |
| C-007 | Sheet, Mukhopadhyay and Raychaudhuri, Phys. Rev. B 69, 134507 (2004), doi:10.1103/PhysRevB.69.134507, https://arxiv.org/pdf/cond-mat/0311648 | full_text | confirmed |
| C-008 | Daghero and Gonnelli, Supercond. Sci. Technol. 23, 043001 (2010), doi:10.1088/0953-2048/23/4/043001, https://arxiv.org/pdf/0912.4858 | full_text | confirmed |
| C-009 | Roppongi et al., Nat. Commun. 14, 667 (2023), doi:10.1038/s41467-023-36273-x, https://arxiv.org/pdf/2206.02580 | full_text | confirmed |
| C-010 | Hu et al., Nat. Commun. 15, 6109 (2024), doi:10.1038/s41467-024-50330-z, https://arxiv.org/pdf/2403.09395 | full_text | confirmed |
| C-011 | Yang et al., Sci. Bull. 67, 2176 (2022), doi:10.1016/j.scib.2022.10.015, https://arxiv.org/pdf/2110.11228 | full_text | confirmed |
| C-012 | Munafò et al., Nat. Hum. Behav. 1, 0021 (2017), doi:10.1038/s41562-016-0021 (abstract via OpenAlex) | abstract | corrected |

## Appendix C: Limits of this review

- Refs. 28, 31 and 32 were read as abstracts only; publisher pages refused or failed, and no preprint was found for them.
- Refs. 20, 29, 36 and the other preprints were read as arXiv versions; published versions were not opened.
- Refs. 30, 34, 35 were not opened beyond their records.
- The reference-list title mismatches in Section 4 were checked against registry records only; those works are not relied on as evidence.
- Values read from plots carry about ±0.1 K, ±0.01 in ratio and ±0.1 mV uncertainty.
- No raw data or fit code is available, so no fit was repeated.
