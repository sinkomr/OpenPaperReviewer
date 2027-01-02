# Review of "Competing magnetism and weakly anisotropic superconductivity in pressurized single-crystal La3Ni2O7"

| | |
|---|---|
| Paper | arXiv:2611.39741v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplemental Material the paper refers to was not supplied.

## 1. Summary

The paper reports polarized Raman spectra of La3Ni2O7 under pressure: a sharp new peak near 177 cm-1 at 9.8-14.3 GPa, and, at 19.5 GPa, pair-breaking features in B1g and B2g that fade on warming. Both observations are visible in the raw spectra and are the paper's firm results. The interpretations go further than the data. The field suppression of the new peak comes with an unexplained 2.5-fold loss of the whole spectrum. Nothing measured identifies a double-Q instability or a pairing role for fluctuations. The gap values, nodelessness and anisotropy come from a model fit, and the plotted d-wave comparison does not follow the low-frequency law of a clean d-wave gap.

**In plain language.** The authors squeezed a nickel oxide crystal and shone laser light on it. They saw a new signal at medium pressure and signs of superconductivity at higher pressure. What the new signal is, and what it has to do with superconductivity, is not yet shown. The description of the superconductor's energy gap is plausible but depends on the model used.

## 2. What the paper establishes

- A sharp excitation near 177 cm-1, predominantly A1g, present at 9.8, 11.5 and 14.3 GPa and absent at 8.5 and 16.8 GPa (B-01, B-05).
- It softens by about 10% and fades near 120-130 K at 11.5 GPa, in sensor temperature (B-02).
- It is gone at the first pressure where superconducting features appear (C-02).
- At 19.5 GPa, B1g and B2g show pair-breaking maxima near 200-210 cm-1 that close on warming (D-01, D-02).
- The SDW-related maximum near 800 cm-1 is still visible at 11.5 GPa (A-02).
- The limit on the γ pocket is stated correctly (D-11), and the structural-transition bracket agrees with its source (E-02).
- Helium medium, four polarization configurations, a temperature series and a two-channel simultaneous fit are methods strengths.

## 3. Main problems

### 3.1 Critical

#### I-1: The double-Q instability is not identified (C-03)

The case is A1g symmetry, the pressure window, field sensitivity and a Hartree-Fock phase diagram in the unsupplied supplement. Raman is a zero-momentum probe, and the main text gives no calculated Raman response for the proposed mode. The phase is found in a tetragonal I4/mmm calculation, while the cited structural study gives orthorhombic Fmmm only above about 14.5 GPa [C-007]. The paper notes that Fmmm has approximate C4 symmetry, but the peak is seen below that pressure, in Amam, where it says the phase is only subleading. Any A1g order or activated phonon would fit as well. A finite-momentum probe, or a calculated spectrum that discriminates, would resolve it.

#### I-2: No evidence bears on pairing by competing magnetic fluctuations (E-04)

The link offered is that the peak is last seen at 14.3 GPa and superconductivity first at 16.8 GPa. No fluctuation spectrum, coupling signature or correlation with Tc is measured, and the peak's magnetic character is itself open (I-1, I-3).

### 3.2 Major

#### I-3: The field series changes the whole spectrum (B-06, B-07)

In Fig. 2f the level at 300-400 cm-1, far from the peak, falls from 0.041 (0 T) to 0.016 (6 T) in steps that follow the peak's decline (read from the figure, ±0.002). The contrast of the peak over that level does fall, from 1.9 to 1.0, so a selective effect may exist. But drift of focus or alignment in the magneto-cryostat is not excluded: no return to 0 T, reference phonon or control pressure is shown. A 6 T Zeeman energy (0.69 meV at g = 2) is small against kB×130 K = 11 meV, so the claim needs strong evidence.

![Fig. 2f field series](figures/fig2f_field.png)

*The high-energy end drops with field together with the peak. From Fig. 2f of H. Zhang et al., arXiv:2611.39741v1, CC0; cropped.*

#### I-4: The character of the new peak is open (B-04, C-04)

The peak is distinct from the SDW and pair-breaking features, but a collective mode is not separated from a second density-wave gap excitation or an activated phonon. The argument that it is not an amplitude mode leans on its A1g symmetry; an amplitude mode is expected precisely in the totally symmetric channel. Its weak softening does not set it apart either: the ambient-pressure SDW gaps also depart strongly from mean-field temperature dependence [C-006].

#### I-5: The d-wave comparison is only partly a test (D-09, D-10)

For a clean d(x2-y2) gap the B1g vertex vanishes with the gap, so the B1g response rises as Ω³ [C-001] [C-002]. The pink B1g curve has about 60% of its peak excess already at 50 cm-1; a model calculation gives 0.4-18% for Lorentzian half-widths from 0 to 40 cm-1. Disorder can make B1g linear [C-001], but Eq. (1) and the text state none. The pink B2g excess peaks near 35 cm-1, while the clean calculation peaks near 120-160 cm-1. The raw data still argue against a clean d-wave gap, mainly because B2g shows no linear rise, a slope that disorder is not expected to remove [C-001]. The conclusion survives in weaker form.

![Fig. 3b,c fits](figures/fig3bc_fits.png)

*Compare the pink B1g curve's steep onset with a cubic one. From Fig. 3b,c of H. Zhang et al., arXiv:2611.39741v1, CC0; cropped.*

#### I-6: Gap structure, nodelessness and anisotropy are model results (D-05, D-07, D-08)

The fit needs a broadening that Eq. (1) does not contain: the fitted components start near 100 and 150 cm-1, below their clean thresholds of 131 and 178 cm-1. The fitted backgrounds stay at about 0.008 (B1g) and 0.018 (B2g) at zero frequency, where a Raman susceptibility must vanish. r = 0.05 has no uncertainty. The spectra are compatible with nodeless, weakly anisotropic gaps on α and β; they do not by themselves determine that. A refit with broadening, background and gap form varied, with uncertainties, would resolve it.

## 4. Minor and cosmetic points

- A-01: the leakage test is only in the supplement; the x'y' copy of the peak makes it relevant.
- A-03: at 11.5 GPa the SDW feature appears in B1g, not in B2g (Fig. 1d).
- B-03: the ratio 1.9-2.0 does not classify the excitation.
- C-01: "progressively suppressed at higher pressures" is not shown: Fig. 2i rises to 14.3 GPa and the peak is absent at 16.8 GPa.
- C-05, E-03: Hartree-Fock phases and the two new TSDW points have no data in the supplied paper.
- D-03: near Tc the gaps lie 30-40% above BCS, more than "slight".
- D-04: field dependence of the pair-breaking peaks is stated without data.
- D-06: gap values carry no model uncertainty.
- D-12: the text says 16.5-21 GPa; Fig. 3h shows 16.8-22 GPa.
- D-13: "broadly converge" omits that ref. [20], plotted in Fig. 3h, reports a d-wave-like nodal gap [C-003].
- E-01: ref. [2] gives Tc of about 62 K (onset below 66 K), but resistance reaches zero near 40 K at 20.5 GPa [C-004].
- E-05: the "new platform" sentence is too vague to test.
- Wording: "Energy Lose" (Fig. 3a), "Gpa" (Fig. 3h), "nicklates", "mutiple".

## 6. References

[2] supports the Tc comparison only in part. [20] contradicts the use made of it in the literature summary, though the introduction reports it correctly. [32], [44], [33], [46] and [18] support their uses ([33] at ambient pressure). [52] supports its use in part and also states the clean-limit power law that the plotted d-wave curve does not follow. [48] supports its use in part: its T3 is a resistivity minimum, described for La3Ni2O7 at 10 GPa. References were read as arXiv versions.

## 7. Methods

Channel assignment is sound in design but awaits the leakage test. The temperature series is stable in its high-energy level; the field series is not. The gap fit is simultaneous over two channels but lacks stated broadening and uncertainties. Number of crystals and pressure loadings, laser heating and pressure uncertainty are not given. Data are on request.

## 8. What would settle the open questions

The first three form the smallest set bearing on the Critical findings and the headline results they depend on.

1. A finite-momentum probe under pressure, or a calculated A1g response of the proposed mode including field dependence.
2. A field series returned to 0 T and normalised to a phonon, with the same sweep outside 9-14 GPa.
3. Spin-fluctuation or electron-mode coupling measurements tracked against Tc.
4. A refit of the gap spectra with broadening, background and nodal forms varied, and the d-wave code.
5. A second pressure loading, with spectra between 14.3 and 16.8 GPa.
6. The Supplemental Material.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: A new excitation near 177 cm-1 between 9 and 14 GPa | established |
| B-02: Temperature dependence of the mode | established |
| B-04: The excitation as a distinct collective mode | established in part |
| B-06: Suppression of the mode by magnetic field | established in part |
| C-02: Mode gone where superconductivity appears | established |
| C-03: Competing double-Q magnetic/charge instability | not established |
| D-05: Direct determination of the gap structure | established in part |
| D-07: Nodeless gaps | established in part |
| D-08: Weak anisotropy r = 0.05 | established in part |
| D-09: The d-wave state is disfavored | established in part |
| E-04: Fluctuations among competing magnetic states and pairing | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Leakage test for the B1g and B2g signals | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | SDW feature near 800 cm-1 | 1 | Supported | none | High |
| A-03 | Symmetry contrast between SDW and HO | 2 | Partially Supported | Minor | High |
| B-01 | A new excitation near 177 cm-1 between 9 and 14 GPa | 2 | Supported | none | Medium |
| B-02 | Temperature dependence of the mode | 2 | Supported | none | Medium |
| B-03 | Non-mean-field character from ΩHO/kBTHO | 2 | Partially Supported | Minor | Medium |
| B-04 | The excitation as a distinct collective mode | 3 | Partially Supported | Major | Medium |
| B-05 | Pressure dependence of energy and weight | 2 | Supported | none | High |
| B-06 | Suppression of the mode by magnetic field | 3 | Partially Supported | Major | High |
| B-07 | Magnetic origin from field sensitivity | 3 | Unsupported | Major | Medium |
| C-01 | Progressive suppression at higher pressure | 1 | Partially Supported | Minor | High |
| C-02 | Mode gone where superconductivity appears | 2 | Supported | none | Medium |
| C-03 | Competing double-Q magnetic/charge instability | 3 | Unsupported | Critical | Medium |
| C-04 | Not an amplitude mode of the stripe SDW | 3 | Unsupported | Major | Medium |
| C-05 | Hartree-Fock phases in the tetragonal structure | 2 | Cannot Evaluate | Minor | Medium |
| D-01 | Pair-breaking features in B1g and B2g at 19.5 GPa | 2 | Supported | none | High |
| D-02 | Temperature dependence of the pair-breaking peaks | 2 | Supported | none | High |
| D-03 | Slight deviation from BCS | 1 | Partially Supported | Minor | Medium |
| D-04 | Field suppression of pair-breaking peaks | 2 | Cannot Evaluate | Minor | Medium |
| D-05 | Direct determination of the gap structure | 3 | Partially Supported | Major | High |
| D-06 | Gap values and ratios | 2 | Partially Supported | Minor | Medium |
| D-07 | Nodeless gaps | 3 | Partially Supported | Major | Medium |
| D-08 | Weak anisotropy r = 0.05 | 2 | Partially Supported | Major | Medium |
| D-09 | The d-wave state is disfavored | 3 | Partially Supported | Major | Medium |
| D-10 | The plotted d-wave curve and its incompatibility | 2 | Partially Supported | Major | Medium |
| D-11 | γ pocket undetermined | 1 | Supported | none | High |
| D-12 | Weak pressure dependence | 2 | Partially Supported | Cosmetic | High |
| D-13 | Literature converges on no symmetry-enforced nodes | 2 | Partially Supported | Minor | High |
| E-01 | Raman Tc comparable to zero-resistance Tc | 2 | Partially Supported | Minor | High |
| E-02 | Structural transition bracket | 1 | Supported | none | High |
| E-03 | Two TSDW points from this work | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | Fluctuations among competing magnetic states and pairing | 3 | Unsupported | Critical | Medium |
| E-05 | New platform for universal links | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. P. Devereaux and R. Hackl, Inelastic light scattering from correlated electrons, Rev. Mod. Phys. 79, 175 (2007) | full_text | confirmed |
| C-002 | J. Zhan et al., Detecting Pairing Symmetry of Bilayer Nickelates Using Electronic Raman Scattering, Chin. Phys. Lett. 43, 020706 (2026) | full_text | confirmed |
| C-003 | Z.-Y. Cao et al., Direct Observation of d-Wave Superconducting Gap Symmetry in Pressurized La3Ni2O7-δ Single Crystals, arXiv:2509.12606 (2025) | full_text | confirmed |
| C-004 | Y. Zhang et al., High-temperature superconductivity with zero resistance and strange-metal behaviour in La3Ni2O7-δ, Nat. Phys. 20, 1269 (2024) | full_text | confirmed |
| C-005 | X. Zhou et al., Unconventional Pressure Evolution of Spin-Density-Wave State in La3Ni2O7, arXiv:2608.17505 (2026) | full_text | confirmed |
| C-006 | G. He et al., Anisotropic Electronic Correlations in the Spin Density Wave State of La3Ni2O7, Nat. Commun. 17, 6272 (2026) | full_text | confirmed |
| C-007 | H. Zhang et al., Identifying the structure of La3Ni2O7 in the pressurized superconducting state, Sci. China Phys. Mech. Astron. (2026) | full_text | confirmed |
| C-008 | J. Guo et al., Revealing superconducting gap in La3Ni2O7-δ by Andreev reflection spectroscopy under high pressure, Nat. Commun. 16, 10838 (2025) | full_text | confirmed |
| C-009 | M. Kriener et al., Controlling the Band Filling and the Band Width in Nickelate Superconductors, arXiv:2604.13875 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplemental Material Secs. A-G and Figs. S1, S8 not available; no ancillary files or published version.
- Values from figures were read or measured from 400 dpi renders of the arXiv PDF; Figs. 2f and 3b,c were rechecked at 600 dpi.
- Sources were read as arXiv versions; published versions were not opened.
- The power-law calculation uses a circular pocket; it tests the symmetry behaviour, not the paper's band structure.
- References other than those deep-dived were checked only as records. The rest of the gap comparison in Fig. 3h ([12], [14], [15], [17], [19]) was not read for its values.
- A web search for other high-pressure Raman studies of the new peak or the gap found none; that is not proof that none exists.
