# Review of "Charge-transfer excitation drives cooperative phonon-assisted exciton self-trapping in NiPS3"

| | |
|---|---|
| Paper | arXiv:2611.23131v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-27) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper pumps NiPS3 at 1.91 eV and probes it with broadband terahertz pulses in reflection. It concludes that carriers become excitons that self-trap through cooperation of a newly activated 2.7 THz mode and the 8.0 THz phonon over a 45 ± 2 meV barrier. The measurements show a short positive response that turns negative within about a picosecond, a different behaviour at 800 nm, and pump-induced structure near 2.7, 4.5, 5.7 and 8.0 THz. The mechanism is not established. The main reasons are that the barrier comes from a three-parameter law fitted to three temperatures, and that the extracted dielectric function implies strong terahertz gain at 2.7 THz, which the paper neither argues nor excludes.

**In plain language.** A laser pulse hits a layered magnetic crystal and very short terahertz pulses record how it responds. The response clearly changes over a picosecond or so. The paper explains this as electrons binding and getting trapped by two particular atomic vibrations. The data shown do not yet demonstrate the trapping, the second vibration, or the energy barrier.

## 2. What the paper establishes

- The pump photon energy lies above the reported charge-transfer onset of NiPS3 (A-03, resting on published optics).
- Two infrared phonons at 5.7 and 8.0 THz are measured in transmission and reproduced by a forward model (A-06), with a plausible calculated assignment (A-07).
- Broadband, time-resolved reflection data were obtained (C-01). The positive response decays on a ~0.1 ps scale (B-02) and the signal recovers over tens of picoseconds (B-05), with a TAS tail of order 1 ns (B-09).
- The initial and later extrema are linear in fluence from 0.3 to 1.4 mJ/cm2 (B-10).
- The negative response is weaker at 188 and 75 K than at 300 K (B-12).
- At equal incident fluence, 800 nm pumping does not give the negative response seen at 650 nm (B-17).
- The induced signal at the 8.0 and 5.7 THz phonons evolves differently (C-04).
- The calculated band structure has a Ni-dominated conduction edge (A-11).

## 3. Main problems

### 3.1 Critical

#### I-1: The 2.7 and 8.0 THz indicators are not established, and the extracted dielectric function implies unexplained gain (E-01; C-02, Major)

At 2.7 THz Fig. S7 gives n ≈ 3.3 and κ ≈ 0.1, so the unpumped ε is about 11 + 0.7i. Fig. 3C gives Δε_im = -42 and Figs 3A and S8C give Δε_re ≈ +38. The pumped ε would be about 49 - 41i: a large negative absorption that lasts more than 7 ps. The paper argues against population inversion and does not claim gain. Gain is not impossible: ref. 15 reports negative photoconductivity in NiPS3 under resonant pumping at 7 K. Note 8 also says a "divergent low-frequency tail" was subtracted, without saying what function or how large. A sign, phase, subtraction or prefactor problem would explain this; real gain cannot be excluded from the figures, but would need to be stated and tested. Until this is settled the quantitative 2.7 THz values are not a usable indicator, although the raw field maps (Fig. S8A, B) do change there. Self-trapping is also not identified independently, neither mode is followed in temperature, and the 8.0 THz change is over by about 0.3 ps. Resolution: raw waveforms, extraction without the subtraction, and total ε plotted against frequency.

#### I-2: The 45 meV barrier is not constrained by the data (B-14, B-13, B-15, B-16)

The upper panel of Fig. S6B has three rates, 0.990, 1.006 and 1.036 ps^-1, without error bars. The fitted law k0 + ν exp(-Eb/kBT) has three parameters. Solving it exactly gives Eb = 45.4 meV, k0 = 0.990 ps^-1 and ν = 0.27 ps^-1, so nothing is left over from which ± 2 meV could come. A 0.3 % change in any one rate moves Eb across about 38-55 meV. The second energy, 41-43 meV from the amplitude, has the same structure. The "shallow self-trapping" classification and the energy match to two phonons rest on these numbers. Resolution: many temperatures with repeated measurements and fit uncertainties.

![Fitted rates and time constants against temperature](figures/figS6B.png)

*Upper panel: three points spanning under 5 % and a three-parameter curve through them. From Fig. S6B of Cheng et al., arXiv:2611.23131v1; CC BY 4.0; cropped.*

#### I-3: The cooperative two-phonon mechanism is not shown (E-02)

The energy argument compares 2.7 + 8.0 THz = 44.3 meV with a barrier that is not determined (I-2), and no law says a classical barrier equals a sum of two quanta. Parity does not single out the pair: the paper itself notes that the 2×5.7 THz overtone passes, and Q² of either odd mode alone is totally symmetric, so "neither alone" holds only for linear coupling (D-05, Minor). Ag phonons are set aside qualitatively (Note 9), not calculated. The overtone channel is discounted using the steady amplitude and a small early bounce of the 5.7 THz response (C-12, Minor), neither of which measures coupling. No coupling is calculated and nothing tests cooperation. Resolution: selective terahertz or mid-infrared driving of the modes, or calculated quadratic couplings.

### 3.2 Major

#### I-4: Excitons and self-trapping are not identified (B-01, B-03, E-04, A-09)

No intra-excitonic resonance, Drude fit, or localized-state emission with a rise time is shown; the step from "not conductive" to "localized exciton" rests on a sign change (B-01, B-03, E-04). The 300 K emission near 1.36-1.41 eV is linked to exciton-phonon work (ref. 12) that reports the NiPS3 exciton emission nearly vanishing above the Néel temperature (A-09). Resolution: time-resolved PL or THz spectroscopy that shows the exciton, and PL against temperature.

#### I-5: The pump-energy comparison is not matched (B-18, E-05)

Both traces use 1.3 mJ/cm2 incident, but Belvin et al. give a 4.28 µm penetration depth at 1.55 eV (at 20 K) against the 122 nm used here at 1.91 eV, so the excited volume density may differ by a factor of order 30. The redshift of the onset at 300 K would reduce that factor. The linear fluence dependence at 650 nm (Fig. 2C, D) speaks against a density effect, but covers only a factor of about five. The broad "unified framework" also rests on this one comparison. Resolution: matched absorbed density over several fluences.

#### I-6: Phonon changes are stated more strongly than the data (C-05, C-06, C-08, C-09)

A band near 2.7 THz does grow in the reflected-field change (Fig. S8A), but no resonance with frequency and width is fitted, so a new vibrational mode is not shown (C-09). No phonon frequencies or widths are extracted (C-05). The 8.0 THz Δε_im stays positive, so it is a decaying extra absorption and not a bleach relative to equilibrium (C-06). A small unquantified blueshift does not measure excitonic contraction or stress (C-08). Resolution: oscillator fits at each delay.

#### I-7: The folded-mode assignment and its tie to self-trapping are not fully shown (D-01, D-04)

The paper calculates a zone-boundary branch near 2.7 THz and an unfolded excited-state dispersion (Note 4, Fig. S4). In Fig. 3D, however, the highlighted branch is at 2.6 THz at Γ but 3.5 THz at Y, no excited-state infrared intensity is given, and the cell and constraint are not described. The 2.7 THz response is already -25 of -42 by 0.3 ps, before the localization the paper places at later times, and other symmetry breaking could activate such a mode. Resolution: excited-state intensities matched to the Y-point weights, and a control without trapping.

![Calculated dispersion with highlighted emergent branches](figures/fig3D.png)

*Compare the lower highlighted branch at Γ and at Y. From Fig. 3D of Cheng et al., arXiv:2611.23131v1; CC BY 4.0; cropped and resized.*

## 4. Minor and cosmetic points

- A-01: (00l) reflections of an oriented platelet show c-axis order, not bulk phase purity.
- A-02: No susceptibility curve is given; 155 K agrees with the literature value.
- A-04: The absorption spectrum in Fig. 1B peaks at 1.45 eV and falls to near zero at 2.1 eV; published ellipsometry, including at 300 K (Kim et al.), puts the strong interband peak near 2.2 eV. The 1.6 eV LMCT assignment does not stand, though the pump is above the reported onset (A-03).
- A-05: Literature supports mostly charge-transfer absorption at 1.91 eV, but the paper's own fit gives it to the bands labelled d-d.
- A-08: A Gaussian decomposition of broad overlapping humps cannot carry ±0.5 meV without the fit model and its systematics.
- A-10: The drawn fit line has a log-log slope near 0.70, and the two lowest points lie far below it.
- B-04: The sign of ΔR at one delay-line position depends on the spectral shape of Δε and does not by itself identify localization.
- B-06: The TAS decay is shown; the match is loose and the pumps differ (2.09 and 1.91 eV).
- B-07: A bleach rise slower than the THz rise does not identify a state, and the TAS pump also excites d-d bands directly.
- B-08: The 60 % figure matches the decayed part of the bleach, but its transfer to a localized state is not shown, and A2/A1 is 0.90-1.07, not about 0.6.
- B-11: Extrema linear over a factor of about five argue against a threshold in that range, not against annihilation in the kinetics.
- C-03: The 2.7 THz data are deepest at 1.6-3 ps, the fit near 1.2 ps, and 60 % of the change is in by 0.3 ps.
- C-07: A small step is visible in the map but is not quantified.
- C-10: The plotted values give about three, but they are induced values at two frequencies, not established mode strengths.
- C-11: A k=0 infrared response does not scale with the phonon density of states, so the comparison does not discriminate.
- C-12: The 5.7 THz rise between 0.1 and 0.3 ps exceeds the error bars; the initial drop does not.
- C-13: The maps share features but differ in the 5.7 THz region and the 75 K negative signal is much weaker.
- D-02: The ranking and its values are not given.
- D-03: A local distortion does break the translation, but it breaks all translations, so it does not select the Y point alone.
- D-05: "Neither alone" is true of linear coupling only, as the paper's own overtone discussion shows.
- E-08: Waveforms, the subtracted tail, fit parameters and calculation inputs are not given.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Read in full (preprint versions): Belvin et al. (ref. 14; supports in part), Kim et al. (ref. 21; supports in part), Hwangbo et al. (ref. 12; does not support the room-temperature use), Warshauer et al. (ref. 15; supports), Lane and Zhu (ref. 16; supports), Ergeçen et al. (ref. 13; supports in part), Pistawala et al. (ref. 25; supports in part). Li et al. (ref. 17) was read as abstract only and supports the sentence citing it. Fang et al. (ref. 23) and Nguyen et al. (ref. 26) could not be opened. Refs 31 and 38 (books) were not checked.

## 7. Methods

- OPTP acquisition: a wide, fast reflection measurement suited to the question; raw waveforms not shown.
- Δε extraction: good equilibrium fit and a depth-profile model; the subtraction is undescribed and the result implies gain that is not argued.
- Kinetics: no uncertainties; activation fits have no degrees of freedom.
- Excitation control: not matched in absorbed volume density.
- Static optics and PL: spectrum conflicts with published optics; no PL temperature series.
- Calculations: ground state adequately described; excited state only in outline.
- Replication and availability: repeats uncounted; no data or code deposit.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 to 3.

1. Raw reference and pumped waveforms, extraction code, and total ε(ω, t) without subtraction.
2. Rates and amplitudes at eight or more temperatures with uncertainties.
3. Oscillator fits of any 2.7 THz resonance, with selective mode driving or calculated quadratic couplings.
4. A direct exciton signature (intra-excitonic resonance or time-resolved localized emission).
5. 650 and 800 nm at matched absorbed density.
6. Optical constants and temperature-dependent PL on the same crystals.
7. Cell and constraint of the excited-state calculation, with infrared intensities.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: 1.91 eV is above the charge-transfer gap | established |
| B-01: unbound carriers first, then excitonic states | established in part |
| B-03: quench into a localized exciton state | established in part |
| B-18: excitation pathway is a key parameter | established in part |
| C-05: pronounced phonon renormalization | established in part |
| C-09: emergence of a 2.7 THz mode | established in part |
| B-14: barrier of 45 ± 2 meV | not established |
| E-01: 2.7 and 8.0 THz indicate self-trapping | not established |
| E-02: cooperative two-phonon mechanism | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal quality | 1 | Partially Supported | Minor | High |
| A-02 | Néel temperature | 1 | Cannot Evaluate | Minor | High |
| A-03 | 1.91 eV lies above the charge-transfer gap | 1 | Supported |  | High |
| A-04 | Assignment of the 1.6 eV band | 2 | Contradicted | Minor | High |
| A-05 | Crystal-field bands are not what 1.91 eV excites | 2 | Partially Supported | Minor | Medium |
| A-06 | Infrared phonons at 5.7 and 8.0 THz | 1 | Supported |  | High |
| A-07 | Mode assignment of the two phonons | 1 | Supported |  | Medium |
| A-08 | Two PL components 46 meV apart | 2 | Partially Supported | Minor | Medium |
| A-09 | PL features as excitonic emission with exciton-phonon coupling | 2 | Unsupported | Major | High |
| A-10 | Third PL band scales as the square root of power | 1 | Contradicted | Minor | High |
| A-11 | Calculated charge-transfer electronic structure | 1 | Supported |  | Medium |
| B-01 | Pump first creates unbound carriers | 2 | Partially Supported | Major | Medium |
| B-02 | Fast quench of the positive response | 2 | Supported |  | Medium |
| B-03 | Evolution into a localized exciton state | 2 | Partially Supported | Major | Medium |
| B-04 | Negative signal means a localized dielectric state | 2 | Unsupported | Minor | Medium |
| B-05 | Recovery time | 1 | Supported |  | Medium |
| B-06 | TAS fast decay | 2 | Partially Supported | Minor | Medium |
| B-07 | Intermediate d-d state | 2 | Unsupported | Minor | Medium |
| B-08 | Sixty per cent transferred to a long-lived localized state | 2 | Unsupported | Minor | Medium |
| B-09 | Nanosecond component | 1 | Supported |  | Medium |
| B-10 | Linear fluence dependence | 1 | Supported |  | High |
| B-11 | Linearity excludes annihilation and stimulated emission | 2 | Partially Supported | Minor | Medium |
| B-12 | Cooling suppresses the negative response | 2 | Supported |  | High |
| B-13 | Cooling slows the localization kinetics | 2 | Unsupported | Major | High |
| B-14 | Activation barrier of 45 meV | 3 | Unsupported | Critical | High |
| B-15 | Second activation energy matching the PL splitting | 3 | Unsupported | Major | High |
| B-16 | Shallow self-trapping with coexistence at room temperature | 3 | Unsupported | Major | High |
| B-17 | 800 nm pumping stays positive | 2 | Supported |  | Medium |
| B-18 | Excitation pathway controls localization | 2 | Partially Supported | Major | Medium |
| C-01 | Broadband time-resolved capability | 1 | Supported |  | Medium |
| C-02 | Extracted dielectric response is the intrinsic one | 3 | Unsupported | Major | Medium |
| C-03 | Timing of the dielectric changes | 2 | Partially Supported | Minor | Medium |
| C-04 | Different behaviour of the two phonons | 2 | Supported |  | Medium |
| C-05 | Renormalization of the Ni-S phonons | 2 | Partially Supported | Major | Medium |
| C-06 | Sustained bleaching at 8.0 THz | 2 | Unsupported | Major | High |
| C-07 | Blueshift of both phonons | 2 | Partially Supported | Minor | Medium |
| C-08 | Blueshift shows excitonic contraction and electrostriction | 3 | Unsupported | Major | High |
| C-09 | Emergence of a 2.7 THz vibrational mode | 3 | Partially Supported | Major | Medium |
| C-10 | 4.5 THz mode and the factor of three | 2 | Partially Supported | Minor | Medium |
| C-11 | Mode-specific dipole coupling | 2 | Unsupported | Minor | Medium |
| C-12 | Kinetic bounce of the 5.7 THz response | 2 | Partially Supported | Minor | Medium |
| C-13 | Same behaviour below and above the Néel temperature | 2 | Partially Supported | Minor | Medium |
| D-01 | Emergent modes are folded zone-boundary phonons | 3 | Partially Supported | Major | Medium |
| D-02 | 2.7 THz mode ranks first among Y-point modes | 2 | Cannot Evaluate | Minor | High |
| D-03 | Localization removes C-centering and brightens Y modes | 2 | Partially Supported | Minor | Medium |
| D-04 | The 2.7 THz response is intrinsically tied to self-trapping | 3 | Unsupported | Major | Medium |
| D-05 | A single odd phonon cannot build the trapping distortion | 2 | Partially Supported | Minor | High |
| E-01 | 2.7 and 8.0 THz responses indicate self-trapping | 3 | Unsupported | Critical | Medium |
| E-02 | Cooperative two-phonon mechanism | 3 | Unsupported | Critical | High |
| E-03 | Which two-phonon sums match the barrier | 1 | Supported |  | Medium |
| E-04 | Self-trapped configuration from the combined probes | 3 | Unsupported | Major | Medium |
| E-05 | Unified explanation of earlier reports | 3 | Unsupported | Major | Medium |
| E-06 | Charge-transfer excitations relax into localized excitons within 2 ps | 1 | Supported |  | Medium |
| E-07 | Earlier resonant studies | 1 | Supported |  | High |
| E-08 | Data availability | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Belvin et al. 2021 | full_text | confirmed |
| C-002 | Kim et al. 2018 | full_text | confirmed |
| C-003 | Hwangbo et al. 2021 | full_text | confirmed |
| C-004 | Warshauer et al. 2025 | full_text | confirmed |
| C-005 | Li et al. 2024 | abstract | confirmed |
| C-006 | Pistawala et al. 2024 | full_text | confirmed |
| C-007 | Lane and Zhu 2022 | full_text | confirmed |
| C-008 | Ergeçen et al. 2022 | full_text | confirmed |
| C-009 Refs 31 and 38 (books) were not checked. 2023 | metadata | unverified |
| C-010 | Nguyen et al. 2025 | metadata | unverified |
| C-011 | Nienhuys and Sundström 2005 | none | unverified |
| C-012 | JCGM 100:2008 | none | unverified |
| C-013 | Ueta et al. 1986 (book) | none | unverified |
| C-014 | Song and Williams 1996 (book) | none | unverified |

## Appendix C: Limits of this review

- Sources were read as arXiv preprints; published versions were not opened.
- Fang et al. and Nguyen et al. were not readable; refs 31 and 38 and the background references were not checked.
- The benchmark sources of the checklist cards and the Nienhuys and Sundström paper named for P-13 were not opened; no verdict rests on them.
- No raw data or code exist to re-run the extraction; values were read from figures.
- The penetration depth at 1.55 eV is a 20 K value.
