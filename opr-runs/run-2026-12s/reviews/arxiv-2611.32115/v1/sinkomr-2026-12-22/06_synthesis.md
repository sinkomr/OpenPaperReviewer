# Review of "Towards determination of intrinsic spin properties in MAPbI3 crystals using spin noise spectroscopy"

| | |
|---|---|
| Paper | arXiv:2611.32115v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures spin noise of one MAPbI3 crystal in forward and back scattering. The separate electron and hole resonances, their dependence on field, temperature, power and probe energy, and the difference between the two geometries are real observations, and hyperfine dominance of hole relaxation at low temperature and power is reasonably supported. Three statements go further than the evidence: that localization lengths agree with "both" dephasing rates and frequency shifts (these are one measurement), that the carriers are "intrinsic", and that their depth ordering has been found.

**In plain language.** The authors listened to the tiny magnetic fluctuations of charges in a perovskite crystal and saw several distinct groups. Holes appear to lose their spin mainly through the atomic nuclei around them. Whether the charges are there without the laser, and where in the crystal they sit, is less certain than the summary suggests. One or two control measurements would settle much of it.

## 2. What the paper establishes

- Separate electron and hole precession resonances with g factors in the literature range, and more than one hole linewidth (B-01, A-02, A-03).
- A zero-field frequency shift, clearest for the broad hole component (B-05), consistent with a quasi-static nuclear field and with no Dyakonov-Perel relaxation of holes at low temperature (D-08).
- At low probe power the nuclear width implied by that shift exceeds the other hole broadening (D-01). This rests on Eq. (2), not on a fitted line shape, and is weaker for the narrow component.
- Electron noise grows faster than hole noise with probe energy (C-01).
- The electron relaxation time lengthens with probe power over 7–210 W/cm², so a static nuclear field alone does not set it (C-05, D-06).
- Hole linewidths rise with temperature in a way an activated process describes (D-02).
- One spectrometer used in both geometries, compared through a ratio of ratios that cancels collection efficiency, is a useful design.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Both the dephasing rates and the shifts" is one test (D-03)

σ0 is defined as f0/√2 (Eq. 2) and held fixed in the fits, and Sec. VI compares the length-derived σ only with it. For h1 the comparison is 15 ± 4.5 against 8.5 ± 3.5 MHz; for h2 it is 26 ± 3 against 25 ± 7 MHz. The treatment of the activation prefactor is not stated (260 MHz for h1, 5000 MHz for e and h2). A refit of the digitised Fig. 7b with a free prefactor gives h1 values near the paper's (σ ≈ 18 MHz), but larger Ea than Table I for e and h2; forcing 5000 MHz on h1 would give σ = 31 MHz, although the points do not favour that. Resolution: free-σ fits at low power and a stated treatment of γa.

#### I-2: "Intrinsic" carriers are not shown (C-06)

Noise area linear in probe power excludes simple quadratic photocreation, not long-lived photocarriers that saturate. The electron slope is 0.68 ± 0.15 (digitised), and the paper itself invokes photocarriers for the electron behaviour. Sec. VIII says the intrinsic electron time cannot be extracted, but Sec. IX still reports "intrinsic electrons and holes". Resolution: dark-cooled measurements with switched weak above-gap light.

#### I-3: The depth ordering rests on an untested model (E-01)

The back/forward ratios differ between components, which I could roughly reproduce from Fig. 8. The ordering assumes uniform absorption and no rear-face reflection, ties all widths, and at 1.624 eV needs an h1 amplitude barely distinguishable from zero under a large background. Sec. VII calls it a hypothesis; the abstract states it as a result. Resolution: flip the crystal, measure α, fit back-spectrum widths freely.

## 4. Minor and cosmetic points

- The widths do not match the Hanle measurements of Ref. [4] (arXiv version): its half-widths convert to about 280, 360 and 3.8 MHz for strongly localized holes, electrons and weakly localized holes, against f0 = 35, 25 and 12 MHz here [C-001]. That both see the same families is a suggestion, and Sec. VIII itself says the comparison is not straightforward (F-02).
- The electron activation energy is reproduced only with γa = 5000 MHz; a free fit gives about 4.8 meV, which leaves the electron mismatch of Sec. VI in place (D-04).
- Fig. 8 is captioned B = 10 mT but its peaks correspond to about 13 mT (E-02).
- Ref. [40] is a room-temperature film spectrum and does not support a factor of 100 in α over the probe range (E-03).
- Ref. [19] is about CsPbI3 nanocrystals, not MAPbI3 crystals (F-01).
- The source of the 72 µeV coupling constant could not be judged: it is not in the preprints of [3] or [4] ([3] quotes about 100 µeV), and [6] and the published versions were not read (D-05).
- "Shorter relaxation times than ... Hanle widths" is the reverse of what two of the three widths in [4] give (F-03).
- One-component fit, field independence of zero-frequency terms and of FWHM, free-parameter fits and free-width diffusion fits are asserted but not shown (B-02, B-03, B-06, C-04, E-04).
- e and h1 values of f0 rest essentially on the 2.5 mT point (B-04); h2 does not decrease with probe energy (C-03); h2 is not constant at low power (C-07).
- The trion ordering does not follow from the area growth alone (C-02); the valence band is not singled out (D-09); the σ mismatch for electrons is about 1.6 combined σ (D-07); [33] could not be checked for the fading comparison (D-10).
- sqrt(D T2*) is about 2–3 localization lengths, not 1–2.

## 6. References

[7], [28] and [29] support their use. [4], [3] and [5] support it in part. [19] and [40] do not. [33] could not be judged. [6] was read only as an abstract and remains unverified. Preprint versions were read for [3], [4], [7], [9], [19], [28] and [29].

## 7. Methods

Sound: the choice of homodyne detection at fixed field, broad power, energy and temperature series, correct use of Eqs. (2)–(4), (6)–(8), and the double-ratio comparison. Gaps: Gaussian width fixed rather than fitted, unexplained prefactor, few uncertainties, one crystal, no calibration or data statement.

## 8. What would settle the open questions

1. Low-power spectra with σ free, compared with f0/√2.
2. Eq. (5) with γa free and common, data with error bars.
3. Back/forward comparison with the crystal flipped and α measured.
4. Dark against weakly illuminated noise area and width.
5. The correct field for Fig. 8.

No Critical finding was made; items 1–4 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Separate electron and hole precession peaks and two hole widths are visible; the split into two hole species is stated to be effective. | established |
| C-05: Electron T2* rises monotonically from 7 to 210 W/cm²; the drop at 350 W/cm² is within the one error bar shown. | established |
| C-06: Linear area excludes simple quadratic photocreation, not saturated long-lived photocarriers; electron scaling is weak. | established in part |
| D-01: The zero-field shift implies a nuclear width exceeding the other broadening at low power; no free-width fit tests this, and h1 is weaker than h2. | established |
| D-02: An activated term describes the hole widths; the wording is a possibility claim. | established |
| D-03: The two quantities are one measurement (σ0 = f0/√2), and the agreement depends on unstated prefactor choices and the coupling constant. | established in part |
| D-06: The power dependence of electron T2* cannot come from a static nuclear width alone. | established |
| E-01: Back/forward area ratios differ between species; the depth ordering depends on an untested model and a fit with a large background. | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Routine sample description; one crystal carries every result. | 1 | Supported | none | Medium |
| A-02 | g factors from the field slopes match the MAPbI3 literature ranges. | 1 | Supported | none | High |
| A-03 | The cited preprint states exactly these MAPbI3 ranges. | 1 | Supported | none | High |
| A-04 | Highest power here is about 1.2 mW against 8 mW in the preprint of Ref. [7]. | 1 | Supported | none | Medium |
| B-01 | Separate electron and hole precession peaks and two hole widths are visible; the split into two hole species is stated to be effective. | 2 | Supported | none | Medium |
| B-02 | The two-component fit is shown, the failing one-component fit is not. | 1 | Partially Supported | Minor | Medium |
| B-03 | No figure shows the zero-frequency components against field. | 1 | Unsupported | Minor | Medium |
| B-04 | Electron and h1 values rest essentially on the single 2.5 mT point. | 2 | Partially Supported | Minor | Medium |
| B-05 | A zero-field offset is the expected signature of a quasi-static random nuclear field. | 2 | Supported | none | Medium |
| B-06 | The field dependence of the widths is not shown. | 1 | Unsupported | Minor | Medium |
| C-01 | Read from Fig. 4b, electron area rises about 270-fold against 60- and 20-fold for holes. | 1 | Supported | none | High |
| C-02 | Faster electron growth does not by itself fix the order of the two resonances. | 2 | Unsupported | Minor | Medium |
| C-03 | True for electrons and h1; h2 is flat at about 3 to 4 ns. | 1 | Partially Supported | Minor | High |
| C-04 | The free-parameter fits are not shown. | 1 | Cannot Evaluate | Minor | Medium |
| C-05 | Electron T2* rises monotonically from 7 to 210 W/cm²; the drop at 350 W/cm² is within the one error bar shown. | 2 | Supported | none | Medium |
| C-06 | Linear area excludes simple quadratic photocreation, not saturated long-lived photocarriers; electron scaling is weak. | 2 | Partially Supported | Major | Medium |
| C-07 | Holds roughly for h1 at low power; h2 changes 20% and both depend on probe energy. | 2 | Partially Supported | Minor | Medium |
| D-01 | The zero-field shift implies a nuclear width exceeding the other broadening at low power; no free-width fit tests this, and h1 is weaker than h2. | 2 | Supported | none | Medium |
| D-02 | An activated term describes the hole widths; the wording is a possibility claim. | 2 | Supported | none | Medium |
| D-03 | The two quantities are one measurement (σ0 = f0/√2), and the agreement depends on unstated prefactor choices and the coupling constant. | 2 | Partially Supported | Major | Medium |
| D-04 | The value is reproduced only with γa = 5000 MHz; a free fit of the plotted points gives about 4.8 meV. | 2 | Partially Supported | Minor | Medium |
| D-05 | The preprints of [3] and [4] do not give 72 µeV; [3] quotes about 100 µeV. Ref. [6] was not read. | 1 | Cannot Evaluate | Minor | Low |
| D-06 | The power dependence of electron T2* cannot come from a static nuclear width alone. | 2 | Supported | none | Medium |
| D-07 | The electron constant used is not given, and the two values differ by only about 1.6 combined σ. | 2 | Partially Supported | Minor | Medium |
| D-08 | A zero-field frequency shift and earlier work on MAPbI3 crystals support it at low temperature. | 2 | Supported | none | Medium |
| D-09 | Compatible with activation, but the data do not single out the valence band. | 2 | Partially Supported | Minor | Medium |
| D-10 | The observation is visible; [33] concerns FAPbBr3 and its abstract does not address the comparison. | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | Back/forward area ratios differ between species; the depth ordering depends on an untested model and a fit with a large background. | 3 | Partially Supported | Major | Medium |
| E-02 | Fig. 8 peak positions correspond to about 13 mT, not 10 mT. | 1 | Contradicted | Minor | High |
| E-03 | Ref. [40] is a room-temperature thin-film spectrum whose Urbach slope implies only a factor of about 2.4 over 13 meV. | 1 | Unsupported | Minor | Medium |
| E-04 | The free-width fits behind the bound are not shown. | 2 | Cannot Evaluate | Minor | Medium |
| F-01 | Ref. [7] matches; Ref. [19] concerns CsPbI3 nanocrystals in glass. | 1 | Partially Supported | Minor | High |
| F-02 | The qualitative three-family picture matches; the characteristic widths differ from Ref. [4] by large factors that are not reconciled. | 2 | Partially Supported | Minor | Medium |
| F-03 | Widths in [4] imply about 0.5 ns for strongly localized holes and electrons, shorter than the 3.5 and 7 ns measured here. | 1 | Contradicted | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kotur et al., Hyperfine interaction of electrons and holes with nuclei probed by optical orientation in methylammonium lead iodide perovskite crystals, Phys. Rev. B 113, 245203 (2026) | full_text | corrected |
| C-002 | Kirstein et al., Spin dynamics of electrons and holes interacting with nuclei in MAPbI3 perovskite single crystals, ACS Photonics 9, 1375 (2022) | full_text | confirmed |
| C-003 | Kopteva et al., Optical orientation of excitons and charge carriers in MAPbI3 perovskite single crystals in the orthorhombic phase, Phys. Rev. B 111, 195201 (2025) | full_text | confirmed |
| C-004 | Garcia-Arellano et al., Energy tuning of electronic spin coherent evolution in methylammonium lead iodide perovskites, J. Phys. Chem. Lett. 12, 8272 (2021) | abstract | confirmed |
| C-005 | Kozlov et al., Spin noise of a halide perovskite, Phys. Rev. Lett. 134, 256901 (2025) | full_text | confirmed |
| C-006 | Kozlov et al., Spin noise reveals spin dynamics and recharging of lead halide perovskite nanocrystals, Appl. Mater. Today 45, 102820 (2025) | full_text | confirmed |
| C-007 | Kirstein et al., The Landé factors of electrons and holes in lead halide perovskites, Nat. Commun. 13, 3062 (2022) | full_text | confirmed |
| C-008 | Zibinskiy et al., Spin noise of localized electrons in a CdTe/CdMgTe quantum well, Phys. Rev. B 113, 205418 (2026) | full_text | confirmed |
| C-009 | Kirstein et al., Coherent carrier spin dynamics in FAPbBr3 perovskite crystals, J. Phys. Chem. Lett. 15, 2893 (2024) | abstract | confirmed |
| C-010 | De Wolf et al., Organometallic halide perovskites: sharp optical absorption edge and its relation to photovoltaic performance, J. Phys. Chem. Lett. 5, 1035 (2014) | abstract | confirmed |
| C-011 | Lagüe et al., Hyperfine-induced asymmetric Overhauser field in MAPbI3 thin films, Nano Lett. 26, 4126 (2026) | abstract | unverified |

## Appendix C: Limits of this review

No raw spectra, fit code or supplement exist, so refits use points digitised from figures, unweighted. Several sources were read as preprints or abstracts only. Ref. [6] was not read in full; other references were not checked for content. The Hanle-to-time conversion is an order-of-magnitude estimate. No person has checked this review.
