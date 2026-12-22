# Review of "Magnetization processes and spin dynamics across field-induced phase transitions in the quasi-two-dimensional quantum magnet Cu2(OH)3Br"

| | |
|---|---|
| Paper | arXiv:2609.06246v1 |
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

The paper reports magnetization, THz and Raman measurements on Cu2(OH)3Br in magnetic fields. The central experimental picture holds: the THz spectrum depends strongly on field direction, changes abruptly near the spin-flop fields for B ∥ a and c*, evolves smoothly for B ∥ b, and shows fewer modes at high field. The interpretation built on it is weaker. The Raman temperature map (Fig. 10) shows every sharp line twice, about 1 meV apart, so the temperature evolution is shown only qualitatively. The stated enhancement of the spinon continuum above the spin flop does not match Fig. 11(c), where it is mostly weaker. The separation of branches into ferromagnetic-chain and antiferromagnetic-chain modes is established only tentatively for a few of them.

**In plain language.** The researchers shone far-infrared and laser light on a magnetic crystal while applying strong magnets. The measurements clearly show that its magnetic vibrations respond differently depending on which way the field points. One of the graphs appears to combine two data sets that are not lined up in energy, and one statement about the field dependence does not match its own graph. Which atoms are responsible for which vibration is still largely an educated guess.

## 2. What the paper establishes

- Magnetization anomalies along the three axes and their temperature trends (A-01, A-02, A-04, A-05).
- A strong field-direction dependence of the THz spectrum (B-01), with abrupt changes near the spin flop for a and c* (B-04), split β branches (B-06) and a high-energy δ branch (B-08).
- Smooth, polarization-dependent evolution for B ∥ b (C-01) and a reduced set of modes at high field (C-09).
- Zero-field THz modes that vanish above TN (B-02).
- Raman quasi-elastic scattering and polarization symmetries (D-02, D-03), an abrupt change at the spin flop (D-07), and data that allow hybridization or confinement as a possibility (D-06).
- Field and energy ranges beyond the earlier ESR study checked (E-02).

Done well: polarization-resolved THz spectra on three field axes, magnetization on the same compound to 45 T, and Raman data across the spin flop.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Every sharp line in the Raman temperature map is doubled (D-01)

In Fig. 10 each sharp line appears twice: 8.4/9.4, 10.6/11.6, 14.0/15.1, 22.0/23.1, 31.4/32.4, 49.1/50.0 meV and others, measured from the embedded image. Figs. 9 and 11 show single lines at the lower of these energies. The magnon arrow in Fig. 10 sits at 5.0 meV while the text and Fig. 11 give about 4 meV. A shift of one polarization channel before summing would produce this; that reading is an inference from the image. Disappearance of the sharp feature near TN (D-04, rated Minor) and persistence of broad weight above it remain visible, but energies and line shapes cannot be taken from this map, the paper's only temperature series. Replotting with calibrated channels would resolve it.

#### I-2: Sublattice assignment of the branches is tentative (E-01)

Only a few branches are labelled, from their closeness to zero-field neutron energies. The reason given for ε (C-03) does not hold, since the paper's own Cu2 branch falls to 1.4 meV. Earlier ESR work reads excitations extrapolating to 4–5 meV at zero field as spinon-magnon bound states [C-002], which the paper does not discuss. A field-dependent calculation would be needed.

## 4. Minor and cosmetic points

- D-09: the p. 10 "enhanced spinon continuum" above BSF is not what Fig. 11(c) shows: the 7 T spectrum is below the 0 T one by about a factor of 2 near 5, 11 and 17 meV, more than the phonons fall (about 0.6–0.7), except near 7.3 meV. No conclusion depends on the word "enhanced".
- D-04: the sharp mode's disappearance near TN is seen, but not how abrupt it is.
- A-03: the B ∥ a high-field slope in Fig. 2(a) is about 2.4 × 10⁻³ μB/T/Cu, not the 3.3 × 10⁻³ stated.
- C-04: the triangle branch at 10.8 T is at 2.4 meV, not 2.6 meV.
- C-07: softening of the triangle, cross and circle branches for B ∥ b is much stronger than for a and c*, not comparable.
- C-06: the change for B ∥ b occurs near 13 T, not at the 14.5 T line in Fig. 7(a); the authors' earlier preprint gives 13 T at 3 K [C-003].
- C-08: hω ∥ b modes are gone by 11 T, below the field for which the explanation is given.
- B-03: the 3.9/4.2 meV assignment is one of several readings.
- B-05: the longitudinal-geometry argument predicts signals in hω ∥ a that are not seen.
- B-07: a merger of β and γ at 17 T is not shown.
- B-09: the g-factor fit has an unreported offset of about 0.1 meV.
- C-02: no bound is given on a possible gap at the 9 T crossing.
- C-03: the energy argument for ε does not work (see I-2).
- C-05: the E8 suggestion rests on a preprint; no evidence is shown here.
- D-05: persistence above TN fits spinons but does not single them out.
- D-08: only the 6–8 meV features merge into a broad peak.
- Spin-flop fields from spectroscopy are up to about 0.7 T below the paper's magnetization values, without comment (B-04).
- References 10/32, 24/30 and 25/31 are duplicates. A sentence on p. 9 ("Its four-fold periodicity is also consistent with the fact that…") is garbled. The Fig. 2(a) arrow sits near 4.5 T.

## 6. References

[18], [23] and [34] support what they are cited for. [13] supports in part: the exchange values quoted are inputs to its simulations, and its spin-wave fit gives others. [21] was opened and agrees on the spin flop. [19] was checked only at its opening section. [22] and [35]–[38] were not opened.

## 7. Methods

Magnetization is adequate for locating transitions. THz processing uses a median or mean field reference whose recovery step is not clearly described. Fig. 10 has doubled lines, probably from channel alignment. Critical fields are compared across different temperatures without comment. Assignments are not tested by calculation. No uncertainties on mode energies, sample count or data statement are given.

## 8. What would settle the open questions

1. Fig. 10 with the two channels calibrated on phonons and shown separately.
2. Integrated continuum intensity at 0 and 7 T with a stated normalization.
3. A calculated q = 0 response against field and polarization for the coupled-chain model.
4. Critical fields used at each temperature, with alignment accuracy.
5. Extracted maxima, widths and fit functions, and the raw spectra.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: field-direction dependence | established |
| B-04: reconstructions at spin flops | established |
| C-01: no spin flop for B ∥ b | established |
| C-09: fewer, broad excitations at high field | established |
| D-01: Raman resolves and traces excitations | established in part |
| E-01: chain modes distinguished | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | spin flop, B ∥ a | 1 | Supported | none | High |
| A-02 | half-magnetization intercept | 1 | Supported | none | Medium |
| A-03 | slope 3.3e-3 | 1 | Contradicted | Minor | High |
| A-04 | spin flop, B ∥ c* | 1 | Supported | none | High |
| A-05 | Bcrit for B ∥ b | 1 | Supported | none | High |
| B-01 | direction dependence | 2 | Supported | none | High |
| B-02 | magnetic origin | 1 | Supported | none | High |
| B-03 | 3.9/4.2 meV assignment | 2 | Partially Supported | Minor | Medium |
| B-04 | reconstruction at spin flop | 2 | Supported | none | Medium |
| B-05 | selection-rule argument | 2 | Unsupported | Minor | Medium |
| B-06 | split β | 1 | Supported | none | Medium |
| B-07 | merger at 17 T | 1 | Unsupported | Minor | Medium |
| B-08 | δ branch | 1 | Supported | none | High |
| B-09 | g factor | 2 | Partially Supported | Minor | Medium |
| C-01 | no spin flop, B ∥ b | 2 | Supported | none | High |
| C-02 | crossing | 2 | Partially Supported | Minor | Medium |
| C-03 | ε assignment | 2 | Unsupported | Minor | High |
| C-04 | triangle endpoint | 1 | Contradicted | Minor | High |
| C-05 | E8 suggestion | 3 | Unsupported | Minor | Medium |
| C-06 | change at Bcrit | 2 | Partially Supported | Minor | High |
| C-07 | similar softening | 1 | Contradicted | Minor | High |
| C-08 | why modes vanish | 2 | Partially Supported | Minor | Medium |
| C-09 | fewer broad modes | 2 | Supported | none | Medium |
| D-01 | Raman traces excitations | 2 | Partially Supported | Major | Medium |
| D-02 | QES and chain axis | 1 | Supported | none | Medium |
| D-03 | periodicities | 1 | Supported | none | Medium |
| D-04 | magnon vanishes above TN | 1 | Partially Supported | Minor | Medium |
| D-05 | persistence above TN | 2 | Partially Supported | Minor | Medium |
| D-06 | hybridization possible | 2 | Supported | none | Medium |
| D-07 | jump at spin flop | 1 | Supported | none | High |
| D-08 | replaced by continuum | 2 | Partially Supported | Minor | Medium |
| D-09 | enhanced continuum | 2 | Contradicted | Minor | Medium |
| E-01 | chain modes distinguished | 2 | Partially Supported | Major | Medium |
| E-02 | beyond earlier ESR | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [13] Zhang et al. 2020 | full_text | confirmed |
| C-002 | [23] Povarov et al. 2024 | full_text | confirmed |
| C-003 | [34] Reinold et al. 2026 | full_text | confirmed |
| C-004 | [18] Reinold et al. 2025 | full_text | confirmed |
| C-005 | [21] Zhao et al. 2019 | full_text | confirmed |
| C-006 | [19] Khatua et al. 2026 | abstract | confirmed |
| C-007 | [35] Reiter 1976 | metadata | unverified |
| C-008 | [36] Lemmens et al. 2003 | metadata | unverified |
| C-009 | [37] Wulferding et al. 2020 | metadata | unverified |
| C-010 | [38] Wulferding et al. 2025 | metadata | unverified |
| C-011 | [22] Xiao et al. 2022 | metadata | unverified |

## Appendix C: Limits of this review

No raw data or supplement exists to check the figures against; values were read from figures and embedded images. Published journal versions were not opened; preprints were read. [22] and [35]–[38] were not read; statements resting on [35]–[38] are unverified. The THz selection-rule and Raman calibration checks are the reviewer's judgement without an opened benchmark.
