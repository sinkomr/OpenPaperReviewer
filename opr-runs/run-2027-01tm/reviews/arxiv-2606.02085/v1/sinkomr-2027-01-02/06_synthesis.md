# Review of "Charge dynamics in the Weyl semimetals NbIrTe4 and TaIrTe4 under pressure: Signatures of an electronic phase transition"

| | |
|---|---|
| Paper | arXiv:2606.02085, v1 |
| Notices on the paper | none found on the arXiv listing, 2027-01-02 |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the infrared response of NbIrTe4 and TaIrTe4 to 13-13.5 GPa and argues for a mostly electronic phase transition at 7-8 GPa in both. The measurements show clear and similar pressure changes in both compounds: above about 8 GPa the far-infrared conductivity falls, spectral weight moves to higher frequencies, the fitted Drude plasma frequency drops, and a weak mode appears near 220 cm-1. What is not established is that these mark a phase transition at 7-8 GPa rather than a crossover, that it is electronic rather than structural (the Raman data are in a supplement that is not available), or that carriers are lost or the materials become poorer conductors. The single most important reason for caution is that the electronic origin rests on an unshown Raman null. A second is that the Drude scattering rates are not reported and, read from the figures, point to a higher dc conductivity at high pressure.

**In plain language.** Squeezing these two crystals clearly changes how they reflect infrared light. The authors read this as a change in the electrons at a particular pressure. The data shown do not rule out a gradual change or a change in the crystal structure, and some statements in the text do not match the figures or the cited papers.

## 2. What the paper establishes

- Both compounds reflect like metals at 1.5 GPa, with no visible phonon (A-02, A-03), and the processing of the diamond band is stated (A-01).
- The two compounds respond in a similar way: reflectivity at several low and mid-infrared frequencies passes through a broad maximum between about 6 and 8 GPa (A-04 and A-06 in narrower form), and a peak near 400 cm-1 grows and is then suppressed in TaIrTe4 (A-10).
- Above Pc spectral weight is redistributed from below 800 cm-1 to higher frequencies (B-09).
- The fitted Drude plasma frequency falls above about 8 GPa (B-04), with a single Drude term describing the data (B-01).
- A weak feature near 220 cm-1 appears at 9-10.4 GPa (A-07).
- The optical response changes strongly and systematically with pressure (E-07); the ambient comparison with published TaIrTe4 optics is reasonable (A-08, B-03).
- The calculated density of states at the Fermi level stays nearly constant while conduction-band states move down (C-01, C-02).
- Two statements taken from theory papers hold: Weyl points persist under compression (F-05) and nodal loops grow (F-06).

Measuring both compounds in one setup and pressure medium is a sound design for comparing them.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every narrower form.

### 3.2 Major

#### I-1: A transition at 7-8 GPa is not distinguished from a smooth evolution (E-01, B-08, E-03)

The changes are real: σ1 integrated over 175-550 cm-1 (this review, from Fig. 2(b,d)) peaks at 9 GPa in NbIrTe4 and 7.9 GPa in TaIrTe4 and then falls by about 19% and 36%. But the turnovers and onsets do not share one pressure: reflectivity maxima lie at 6-8 GPa, the plasma frequency falls from about 8 GPa, L1 rises above 9 GPa, and the 220 cm-1 mode appears at 9 or 10.4 GPa. Interband weight grows from the lowest pressure: σ1 of NbIrTe4 at 800 cm-1 has made about half of its total rise by 6.1 GPa (Fig. 2(b)). No pressure uncertainty, second loading, release data or break-point analysis is given, and no calculated change is unique to 7-8 GPa. A "Lifshitz-type transition" is a hypothesis consistent with calculated topology changes, which are spread between 0 and 10 GPa (new pockets near Y between the 6 and 10 GPa panels do bracket Pc). What would falsify the transition reading: denser pressure points on a second loading showing that the fitted quantities follow one smooth curve.

#### I-2: The Drude fit does not show a loss of carriers or of metallic character (B-05, B-10, C-05)

The fit gives ωp², proportional to n/m*. A fall in n is not separated from a rise in m*, and the paper's own Discussion favours a lower Fermi velocity. The explanation offered, "a reduction in the Fermi velocity or scattering phase space", is not calculated, and scattering phase space changes the Drude width, not ωp.

The scattering rates are not reported. Recovered from the plotted Drude curves (calculation by this review, σdc = ωp²/(60γ) with frequencies in cm-1 and σ in Ω-1cm-1):

| | ωp (cm-1) | γ (cm-1) | σdc of the Drude term (Ω-1cm-1) |
|---|---|---|---|
| NbIrTe4, 1.5 GPa | 5090 | 140 | 3100 |
| NbIrTe4, 13.5 GPa | about 3800 | about 36 | about 7000 (6000-8000) |
| TaIrTe4, 1.5 GPa | 4270 | 109 | 2800 |
| TaIrTe4, 13.0 GPa | about 3900 | about 36 | about 7000 (6000-8000) |

The high-pressure widths are far below the 170 cm-1 cutoff, so they are weakly constrained and these dc values are extrapolations, not claimed here as the true conductivity. They show that the decomposition does not by itself make the materials poorer conductors; published resistance data cited by the paper fall with pressure in TaIrTe4 [C-004]. The paper uses "metallic character" for ωp (Sec. IV); in that sense the statement holds. The measured loss of σ1 below about 550 cm-1 above Pc also stands. Resolution: tabulate all fit parameters against pressure, test alternative decompositions (the broad L1 term overlaps the Drude term), and compare with dc resistivity.

#### I-3: The electronic origin rests on data that cannot be seen (D-02, E-02, C-07)

The structural null comes from Raman spectra in "Supplemental Material at xxx" with figures "Fig. S??"; none is supplied. The text itself reports mode splittings and shifts at Pc. The calculations use relaxed structures and compare no competing phase, so they cannot exclude a structural change. The literature conflicts: one X-ray study reports a Td to 1T' transition in NbIrTe4 near 2 GPa [C-003], another sees the ambient structure up to about 25 GPa [C-005], and TaIrTe4 keeps its space group to about 23 GPa [C-004]. Resolution: supply the supplement; ideally diffraction on the same crystals at 5-10 GPa.

#### I-4: Cited external support is weaker than stated (D-03, E-04)

Reference [21], cited for the absence of a structural anomaly in high-pressure X-ray data, reports no high-pressure X-ray diffraction [C-002]. Other studies report no anomaly near 7-8 GPa, but reference [22], cited elsewhere in the paper, reports a structural transition near 2 GPa by that method [C-003], which the paper does not mention. The transport studies called strong support show changes at about 2-4 GPa [C-003] or 12 GPa [C-002], electron dominance to about 40 GPa [C-005], or smooth behaviour in TaIrTe4 [C-004]; none shows an anomaly at 7-8 GPa. Resolution: correct the citation and present the conflicting results.

#### I-5: "Reversible" has no data behind it (E-06)

No spectrum taken on pressure release is shown or described. Resolution: show release data or remove the word.

#### I-6: The interlayer mechanism has no test (E-09)

The link to interlayer interaction rests on a c/a ratio from another study of TaIrTe4 [C-004], whose plotted values change by about 2% in total with a step of about 1% between 6 and 9 GPa. It is best presented as a hypothesis. It would be falsified if interlayer distances evolve smoothly through 5-10 GPa.

#### I-7: The nodal-line reading is not supported (F-03)

The high-pressure plateau is attributed to nodal lines without a calculation of their contribution, and the paper's DFT conductivity has a peak near 0.25 eV instead. A plateau in one spectrum is not specific to nodal lines. Estimate by this review: for an untilted nodal line 67 meV from the Fermi level [C-006], interband absorption starts near 134 meV (1080 cm-1), above where the plateau begins; tilt, dispersion along the line and pressure shifts could change this. Resolution: nodal-line-resolved σ1 with spin-orbit coupling.

## 4. Minor and cosmetic points

- A-04: Rs-d below 800 cm-1 is not at a level of 0.8: it is about 0.75 at 310 cm-1 and 0.57-0.63 at 580 cm-1.
- A-05: 1800 cm-1 lies in the interpolated band.
- A-06: the turnovers are rounded and spread over about 6-8 GPa.
- A-09: above Pc σ1 falls only below about 550 cm-1, not 800 cm-1; from there to 800 cm-1 it rises. The integrated weight below 800 cm-1 does fall (8% in NbIrTe4, 19% in TaIrTe4; calculation by this review).
- A-11: the rise to 600 cm-1 at 13 GPa is S-shaped, not linear.
- A-12: the inset shows a shoulder near 1000-1300 cm-1, not a peak at 800 cm-1.
- B-02: TaIrTe4 ωp at 1.5 GPa is about 4260 cm-1 in Fig. 4, not 4500.
- B-06: TaIrTe4 L3 shows no resolvable break at 7-8 GPa.
- B-07: screening is one possible reason for the unseen phonon; the abstract states it as fact.
- C-03: by the band plots of Fig. 5(a,b) the red and green contours are hole pockets and the blue and pink ones electron pockets, the reverse of the caption and text. The total area of the green contours does not decrease.
- C-04, C-06: theory-experiment agreement is qualitative; no joint DOS is computed.
- D-01, D-04: Raman and phonon-calculation statements cannot be checked.
- E-05, F-01: the Hall comparison omits that [22] ties its results to a structural transition and that [24] finds electron dominance.
- E-08: "drastically" overstates a change of about 2% in c/a.
- E-10: magnetoresistance is context from [23, 24], not a result.
- F-02: the linear rise at 1.5 GPa is in the Drude-subtracted σ1,inter only; measured σ1 is nearly flat from 200 to 600 cm-1.
- F-04: a rising plateau does not measure nodal-line length.

![Fig. 2(b) and (d) with 550 and 800 cm-1 marked](figures/sigma1_crossover.png)

*What to look at (A-09, B-09): the top-pressure spectrum (red) drops below the 7.8/7.9 GPa spectrum (light green) only left of about 550 cm-1 (blue dashed line); between it and 800 cm-1 (grey dashed line) red is higher. From Figs. 2(b) and 2(d) of Lamp et al., arXiv:2606.02085v1; cropped, two vertical lines added in each panel.*

## 6. References

Eight sources were read in full (preprint or repository copies for five of them; Appendix B). [43], [8], [24], [44] and [53] support what they are cited for. [21] does not contain high-pressure X-ray data. [22] supports the Hall sign change, but its structural transition is not mentioned; the compressibility statement cited to it could not be checked against its figures. [23] supports the resistance statement and, loosely, the c/a trend. Other references were not checked.

## 7. Methods

Sound: processing steps are stated and the diamond band is marked; both compounds were measured alike; fits follow the end-pressure spectra closely; the diamond-air reference value agrees with the Fresnel estimate. Gaps: no fit-parameter table or scattering rates; no pressure uncertainties, sample count or release data; no integrated spectral weight; a gasket reference without a stated correction; spin-orbit treatment and intraband plasma frequency absent from the DFT account; no supplement and no data statement.

## 8. What would settle the open questions

1. Supply the Supplemental Material with Raman spectra and DFT phonons. (smallest set, with 2 and 3)
2. Tabulate ωp, γ and all oscillator parameters against pressure, with uncertainties and dc resistivity for comparison.
3. Plot partial spectral weight against pressure and test for a break against a smooth model.
4. A second loading per compound with release.
5. High-pressure X-ray diffraction on the same crystals, and DFT enthalpies of competing structures.
6. DFT intraband plasma frequency and carrier densities against pressure.

There are no Critical findings; items 1-3 address the most consequential Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: transition at 7-8 GPa in both compounds | established in part |
| E-02: the transition is electronic | not established |
| D-02: Raman shows no significant structural transition | not established |
| B-09: redistribution of spectral weight above Pc | established |
| B-05: sharp fall in free-carrier concentration | established in part |
| A-07: a low-energy mode appears | established |
| C-07: DFT supports an electronic origin | established in part |
| B-10: reduced metallic character | established in part |
| E-03: Lifshitz-type transition | established in part |
| E-07: pressure tunes the electronic structure | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Interpolation of the diamond band | 1 | Supported | none | High |
| A-02 | Metallic reflectivity at 1.5 GPa | 1 | Supported | none | High |
| A-03 | No phonon at 1.5 GPa | 1 | Supported | none | Medium |
| A-04 | Low-frequency reflectivity versus pressure | 1 | Partially Supported | Minor | High |
| A-05 | Monotonic rise at 1800 and 7000 cm-1 | 1 | Partially Supported | Minor | High |
| A-06 | Reflectivity trends invert near Pc | 2 | Partially Supported | Minor | Medium |
| A-07 | A mode near 220 cm-1 appears | 1 | Supported | none | Medium |
| A-08 | Agreement with ambient TaIrTe4 | 1 | Supported | none | Medium |
| A-09 | Conductivity below 800 cm-1 | 1 | Partially Supported | Minor | High |
| A-10 | Peak near 380 cm-1 in TaIrTe4 | 1 | Supported | none | High |
| A-11 | Linear rise then plateau at 13 GPa | 1 | Partially Supported | Minor | High |
| A-12 | Two plasmon peaks in NbIrTe4 | 1 | Partially Supported | Minor | Medium |
| B-01 | One Drude term | 1 | Supported | none | Medium |
| B-02 | TaIrTe4 plasma frequency at 1.5 GPa | 1 | Contradicted | Minor | High |
| B-03 | Drude weight 30 times the ambient low-temperature value | 1 | Supported | none | High |
| B-04 | Plasma frequency falls above Pc | 2 | Supported | none | Medium |
| B-05 | Free-carrier concentration drops | 2 | Partially Supported | Major | High |
| B-06 | Slope change of L1 and L3 | 2 | Partially Supported | Minor | Medium |
| B-07 | Screening hides the phonon at low pressure | 2 | Unsupported | Minor | Medium |
| B-08 | Interband conductivity changes signal a transition | 2 | Partially Supported | Major | Medium |
| B-09 | Redistribution of spectral weight above Pc | 2 | Supported | none | High |
| B-10 | Reduced metallic character | 2 | Partially Supported | Major | Medium |
| C-01 | DOS at EF stays constant | 1 | Supported | none | High |
| C-02 | Conduction-band states accumulate, mostly Nb 4d and Ir 5d | 1 | Supported | none | Medium |
| C-03 | Electron pockets shrink | 2 | Contradicted | Minor | High |
| C-04 | DFT interband conductivity matches experiment | 2 | Partially Supported | Minor | High |
| C-05 | Drude loss from Fermi-surface topology | 2 | Unsupported | Major | High |
| C-06 | Enhanced interband conductivity from conduction-band states | 2 | Partially Supported | Minor | Medium |
| C-07 | DFT supports an electronic origin | 2 | Partially Supported | Major | Medium |
| D-01 | Raman changes in the Pc region | 2 | Cannot Evaluate | Minor | High |
| D-02 | No significant structural transition from Raman | 2 | Cannot Evaluate | Major | High |
| D-03 | X-ray data show no structural anomaly | 2 | Partially Supported | Major | Medium |
| D-04 | Calculated phonons merge near Pc | 2 | Cannot Evaluate | Minor | High |
| E-01 | Phase transition at 7-8 GPa | 2 | Partially Supported | Major | Medium |
| E-02 | The transition is electronic | 2 | Cannot Evaluate | Major | Medium |
| E-03 | Lifshitz-type transition | 2 | Partially Supported | Major | Medium |
| E-04 | Transport strongly supports the interpretation | 2 | Unsupported | Major | High |
| E-05 | Plasma frequency matches Hall carrier trend | 2 | Partially Supported | Minor | High |
| E-06 | The transition is reversible | 2 | Unsupported | Major | High |
| E-07 | Pressure tunes the electronic structure | 1 | Supported | none | High |
| E-08 | c/a ratio of TaIrTe4 | 2 | Partially Supported | Minor | Medium |
| E-09 | Interlayer interaction drives the transition | 2 | Unsupported | Major | Medium |
| E-10 | Suppression of magnetoresistance | 2 | Partially Supported | Minor | High |
| F-01 | Earlier NbIrTe4 transition between 4 and 12 GPa | 1 | Partially Supported | Minor | High |
| F-02 | Linear conductivity at 1.5 GPa | 2 | Partially Supported | Minor | Medium |
| F-03 | Plateau supports nodal lines | 2 | Unsupported | Major | Medium |
| F-04 | Plateau level indicates longer nodal lines | 2 | Unsupported | Minor | Medium |
| F-05 | Weyl points survive compression | 1 | Supported | none | High |
| F-06 | Nodal loops expand under compression | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Le Mardelé et al., Optical conductivity of the type-II Weyl semimetal TaIrTe4, Phys. Rev. B 102, 045201 (2020) | full_text | confirmed |
| C-002 | Q.-G. Mu et al., Pressure-induced superconductivity and modification of Fermi surface in type-II Weyl semimetal NbIrTe4, npj Quantum Materials 6, 55 (2021) | full_text | confirmed |
| C-003 | M. Jin et al., Discovery of Dome-Shaped Superconducting Phase and Anisotropic Transport in a van der Waals Layered Candidate NbIrTe4 under Pressure, Adv. Sci. 8, 2103250 (2021) | full_text | confirmed |
| C-004 | S. Cai et al., Observation of superconductivity in the pressurized Weyl-semimetal candidate TaIrTe4, Phys. Rev. B 99, 020503 (2019) | full_text | confirmed |
| C-005 | S. Long et al., Observation of nearly identical superconducting transition temperatures in the pressurized Weyl semimetals MIrTe4 (M = Nb and Ta), Phys. Rev. B 104, 144503 (2021) | full_text | confirmed |
| C-006 | X. Zhou et al., Coexistence of tunable Weyl points and topological nodal lines in ternary transition-metal telluride TaIrTe4, Phys. Rev. B 97, 241102 (2018) | full_text | confirmed |
| C-007 | Y. Shao et al., Optical signatures of Dirac nodal lines in NbAs2, PNAS 116, 1168 (2019) | full_text | confirmed |
| C-008 | Y. Zhou et al., Pressure-induced Td to 1T′ structural phase transition in WTe2, AIP Advances 6, 075008 (2016) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material was not available (no ancillary files on arXiv; the paper gives "xxx" as its location). D-01, D-02, D-04 and E-02 cannot be evaluated.
- [C-001], [C-004], [C-005], [C-006], [C-007] were read as arXiv preprints and [C-008] as a repository copy. [C-003] was read as PMC main text; its figures and supplement could not be fetched (host not allowed by the session's network settings). E-08 rests on values read from a preprint figure.
- Background references were not checked.
- Fig. 5(c) pocket areas were measured by this review on a rendered image of one cross-section.
- Values read from Figs. 2-4 come from the figures' vector paths, not from the authors' data; Figs. 5-7 were read by eye from rendered images.
- Drude parameters are fits by this review to plotted curves.
- No data or code were available.
