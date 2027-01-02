# Review of "Josephson diode and spin-valve effects on the surface of altermagnet CrSb"

| | |
|---|---|
| Paper | arXiv:2602.08766v3 |
| Notices on the paper | none found on the arXiv page or the Crossref record of the published version (doi:10.1134/S0021364026600667) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports dV/dI measurements on indium contacts to exfoliated CrSb flakes and reads them as a Josephson spin valve, a Josephson diode effect and FFLO-like gap oscillations, attributed to CrSb's topological surface states and altermagnetic band splitting. The raw phenomena are largely there: a supercurrent between the contacts, a supercurrent window that moves with the field-sweep direction, and a dV/dI feature that oscillates with field. The interpretations are not established. No control device or field-history test separates the sweep-direction hysteresis from flux trapped in the indium leads or simple remanence; nothing measured singles out surface states or altermagnetism; and the applied field is far too small to produce Zeeman-driven FFLO physics. Two smaller statements conflict with the evidence: the lead critical current is half the quoted value on the paper's own numbers, and the cited study states a hysteresis range more than ten times wider than the transport hysteresis it is said to match.

**In plain language.** The device carries current without resistance, and when that happens depends on which way the magnetic field was swept. That can come from several ordinary causes, and the paper does not rule them out. So the experiment shows interesting behaviour, but not yet what causes it.

## 2. What the paper establishes

- A single-phase CrSb crystal (A-01) and contacts that show Andreev features (E-01).
- A zero-resistance state between two In contacts at 30 mK that is gone at 1.2 K (B-01, B-03).
- A sweep-direction reversal of the supercurrent window, approximately mirror-symmetric about zero field (C-03). Cited work agrees that magnetization can offset a critical-current pattern (C-07).
- A non-monotonic, oscillating dV/dI feature in one single junction, seen in both field orientations and still at 1.2 K, with earlier suppression in normal field (E-04, E-05; E-03 in part).
- A field-dependent difference between the two critical currents at the 0.1–0.2 mA level is indicated (D-01, D-02, in part). Finite-momentum pairing could in principle give one (F-06).

Measuring both current polarities, two field orientations and two temperatures, and overlaying inverted critical-current curves, are useful practice.

## 3. Main problems

### 3.1 Critical

#### I-1: The spin-valve reading is not separated from trapped flux or remanence (C-04, C-05, C-06, C-08, A-05)

The evidence for a spin valve is that dV/dI(B) depends on sweep direction. Any history-dependent local field does that. The sweeps start at ±100 mT normal to a 100 nm In film, and superconductivity at the contacts is strongly affected already near 20–30 mT (Figs. 3a, 6a). The statement that the solenoid has no frozen flux does not address flux held in the leads. The argument that flux "could only shift" the pattern does not work: a shift whose sign follows the sweep direction is a mirrored pair. The in-plane data show a shift of only about ±0.8 mT, which is such a shift. Indium being s-wave does not exclude geometric or flux effects. Conventional junctions can be nonreciprocal from self-field, and a trapped vortex moves the effect to zero field [C-009]. Spin-valve reports elsewhere add tests such as a barrier-thickness series [C-003].

One point favours the authors: outside about ±15 mT the two Fig. 3a traces nearly coincide, so a uniform rigid offset of the whole curve does not describe the data. Inhomogeneous trapped flux, which matters most for a supercurrent, is not excluded by this. The spin valve may exist; it has not been shown.

Resolution: the same sweeps on an In junction with a non-magnetic normal metal, and minor loops with several turning fields.

#### I-2: Nothing measured attributes the effects to surface states and altermagnetism (F-01, F-03, F-04)

No measurement separates surface from bulk current, the flake orientation is not given, and no control lacks either ingredient. Topological surface states of CrSb are reported on specific faces, notably (100) [C-012, C-011]. The one quantitative support, that the dV/dI(B) hysteresis is about as wide as the M(H) hysteresis of the authors' magnetization study, is not borne out by that study. It states a low-field hysteresis range of ±3 kOe (±300 mT; ±2 kOe for one sample) [C-001], against about ±15 mT here. Compared instead by the separation of the two branches, as estimated by this review from its curves, the mismatch is smaller, roughly 1.5 to 6 times. The paper does not say which width it means. The 2 µm junction length is the lithographic spacing; how far pressed indium spread is not shown.

Resolution: oriented flakes, a length series, a non-altermagnetic control, and a corrected comparison.

#### I-3: The FFLO resemblance has no energy scale behind it (F-05)

Calculation: at 13 mT, gµB B = 2 × 57.9 µeV/T × 0.013 T = 1.5 µeV, about 0.3 % of an indium gap of 0.52 meV. Zeeman-driven FFLO is a phase near the Pauli limit [C-006], here of order 6 T (Δ/(√2 µB)). The cited theory concerns intrinsic pairing in d-wave altermagnets; for s-wave pairing it finds essentially no field-induced re-entrant superconductivity [C-007]. A periodic exchange-field mechanism is not proposed. A periodicity from flux through a small area (13 mT is one flux quantum through about 0.16 µm²) is an untested alternative.

Resolution: a model that predicts the period for this geometry, and tests of how the period scales.

### 3.2 Major

#### I-4: The diode effect is shown without uncertainty or reproducibility (D-01, D-02)

The inset of Fig. 4b is the only evidence. Read from the vector data, the two curves that should coincide differ by about 0.05 mA rms (up to 0.14 mA); the same-field difference between the two current directions is about 0.10 mA rms (up to 0.28 mA). There are no error bars, the colours are not identified, ΔIc(B) is not plotted, and self-field or trapped-vortex origins [C-009] are not tested. A nonreciprocity is indicated; its field dependence and origin are open.

#### I-5: The oscillating feature is not shown to be the gap (E-03)

The outermost dV/dI feature oscillates while the inner features and zero-bias dip do not, and the background steps abruptly at some fields (Fig. 6a,b). One junction is shown. The period read from Fig. 5b (assuming equal field steps) is about 15 mT and from Fig. 6a about 12 mT, against the quoted 13 mT.

## 4. Minor and cosmetic points

- A-02: "about 1 Ohm", but the single junction shown is about 4.6 Ω; stability over cooldowns is not shown.
- A-03: probe-position independence is stated, not shown.
- A-04: 5 µm × 100 nm × 3×10^6 A/cm² is 15 mA, not 30 mA.
- B-02: the gap estimate ignores that two interfaces are in series.
- C-01: the windows are centred at about −8.5 and +6.9 mT and end at 11 mT, not ∓10–13 mT.
- C-02: Fig. 3b shows a window displaced from zero but does not confirm the positions in Fig. 3a, which reads about 1.17 Ω at 13 mT. Fig. 3b was taken after a separate magnetization whose history should be stated.
- D-03: the cited works do not show that diode effects typically accompany spin valves.
- E-02: no measurement links the slightly small gap edge to spin polarization.
- E-06: Ref. 81 predicts subgap states for unconventional superconductors, not s-wave indium [C-008].
- F-02: anisotropy alone does not tie the transport to the magnetization study.
- F-07: the 13 mT period and "13 mT shift" are not both 13 mT.
- Reference list: ref. 23 repeats its journal citation in the title; refs. 40 and 84 are the same paper.

![Fig. 3 of the paper with 13 mT marked on panel (a)](figures/fig3_13mT.png)

*At the dashed line both traces of (a) are resistive, while (b), measured after a separate magnetization, shows zero resistance at 13 mT. From Fig. 3 of Esin et al., arXiv:2602.08766v3; arXiv non-exclusive distribution licence; cropped, panels placed side by side, dashed line and label added.*

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs. 63, 72, 73 and 82 support the use made of them. Refs. 29, 30, 50, 81, 83 and 25 support a narrower statement or a different system. Ref. 74 contradicts the width comparison. Ref. 84 supports the compatibility statement. Refs. 79 and 80 were read only as abstracts, which give neither the current density nor the 110 mT value. Refs. 22–24, 26, 31 and 87–88 were not opened or not relied on.

## 7. Methods

Sound: lock-in dV/dI with a stated modulation and frequency check, both current polarities, two orientations, two temperatures, repeated current sweeps for Ic. Gaps: no control device, no test of field history, device count and flake orientation not given, no uncertainties, no data statement, colour-map processing not described.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1, 2 and 3.

1. The Fig. 3a protocol on an In junction with a non-magnetic normal metal, and minor loops with turning fields from tens of mT to ±100 mT on CrSb (I-1).
2. Flakes of known orientation with several contact separations, imaged after measurement (I-2).
3. A quantitative model for the oscillation period, or temperature and geometry dependence that discriminates FFLO from flux periodicity (I-3, I-5).
4. The field history of Fig. 3b and a dV/dI(I, B) map of the double junction (C-02).
5. ΔIc(B) with standard errors over repeated cycles (I-4).
6. Device count and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: supercurrent between the In leads | established |
| C-03: mirrored dV/dI(B) on reversing the sweep | established |
| C-04: Josephson spin valve | not established |
| D-02: Josephson diode effect | established in part |
| E-03: superconducting gap oscillates | established in part |
| F-01: surface states plus altermagnetic splitting | not established |
| F-05: FFLO resemblance | not established |
| F-06: finite momentum compatible with a diode effect | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-phase CrSb | 1 | Supported | none | Medium |
| A-02 | About 1 Ω, stable junctions | 1 | Partially Supported | Minor | High |
| A-03 | Independent of probe positions | 1 | Unsupported | Minor | Medium |
| A-04 | Lead Ic about 30 mA | 1 | Contradicted | Minor | High |
| A-05 | Below In critical field, no frozen flux | 2 | Unsupported | Major | Medium |
| B-01 | Supercurrent between leads | 2 | Supported | none | Medium |
| B-02 | Gap about 0.5 meV | 1 | Partially Supported | Minor | Medium |
| B-03 | Switching/return hysteresis | 1 | Supported | none | High |
| C-01 | Windows at ∓10–13 mT | 2 | Contradicted | Minor | High |
| C-02 | Zero resistance at 13 mT confirms | 2 | Partially Supported | Minor | Medium |
| C-03 | Mirrored dV/dI(B) | 2 | Supported | none | High |
| C-04 | Josephson spin valve | 3 | Unsupported | Critical | Medium |
| C-05 | In-plane confirmation | 3 | Unsupported | Major | High |
| C-06 | Flux cannot explain reversal | 2 | Unsupported | Major | Medium |
| C-07 | Remagnetization only shifts | 1 | Supported | none | Medium |
| C-08 | Effects due to CrSb | 3 | Unsupported | Major | Medium |
| D-01 | Ic curves asymmetric, coincide inverted | 2 | Partially Supported | Major | High |
| D-02 | Josephson diode effect | 3 | Partially Supported | Major | Medium |
| D-03 | Diode accompanies spin valve | 1 | Partially Supported | Minor | Medium |
| E-01 | Reduced dV/dI within ±0.44 mV | 1 | Supported | none | High |
| E-02 | Partial gap from spin polarization | 2 | Unsupported | Minor | Medium |
| E-03 | Gap oscillates in field | 2 | Partially Supported | Major | Medium |
| E-04 | Survives 1.2 K | 2 | Supported | none | Medium |
| E-05 | Earlier suppression in normal field | 1 | Supported | none | High |
| E-06 | Stable subgap features as predicted | 2 | Partially Supported | Minor | Medium |
| F-01 | Surface states plus altermagnetism | 3 | Unsupported | Critical | Medium |
| F-02 | Anisotropy resembles M(H) | 2 | Unsupported | Minor | Medium |
| F-03 | Hysteresis width matches M(H) | 2 | Contradicted | Major | Medium |
| F-04 | Surface states carry long junction | 3 | Unsupported | Major | Medium |
| F-05 | Resembles FFLO | 3 | Unsupported | Critical | Medium |
| F-06 | Finite momentum compatible with diode | 1 | Supported | none | High |
| F-07 | Matching 13 mT scales | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. N. Orlova, A. A. Avakyants, V. D. Esin, A. V. Timonina, N. N. Kolesnikov, E. V. Deviatov, Altermagnetic bulk and topological surface magnetizations for CrSb single crystals, arXiv (2025) | full_text | corrected |
| C-002 | O. O. Shvetsov et al., Josephson Spin-Valve Realization in the Magnetic Nodal-Line Topological Semimetal Fe3GeTe2, JETP Letters 115, 267 (2022) | full_text | confirmed |
| C-003 | Kun-Rok Jeon et al., Chiral antiferromagnetic Josephson junctions as spin-triplet supercurrent spin valves and d.c. SQUIDs, Nature Nanotechnology 18, 747 (2023) | full_text | confirmed |
| C-004 | N. Banerjee, J. W. A. Robinson, M. G. Blamire, Reversible control of spin-polarized supercurrents in ferromagnetic Josephson junctions, Nature Communications 5, 4771 (2014) | full_text | confirmed |
| C-005 | R. S. Keizer et al., A spin triplet supercurrent through the half-metallic ferromagnet CrO2, Nature 439, 825 (2006) | full_text | confirmed |
| C-006 | Noah F. Q. Yuan, Liang Fu, Supercurrent diode effect and finite-momentum superconductors, PNAS 119, e2119548119 (2022) | full_text | confirmed |
| C-007 | D. Chakraborty, A. M. Black-Schaffer, Zero-field finite-momentum and field-induced superconductivity in altermagnets, Physical Review B 110, L060508 (2024) | full_text | corrected |
| C-008 | Bo Lu et al., Engineering subgap states in superconductors by the symmetry of altermagnetism, arXiv (2025) | full_text | confirmed |
| C-009 | T. Golod, V. M. Krasnov, Demonstration of a superconducting diode-with-memory, operational at zero magnetic field with switchable nonreciprocity, Nature Communications 13, 3658 (2022) | full_text | corrected |
| C-010 | B. Pal et al., Josephson diode effect from Cooper pair momentum in a topological semimetal, Nature Physics 18, 1228 (2022) | full_text | confirmed |
| C-011 | Cong Li et al., Topological Weyl altermagnetism in CrSb, Communications Physics 8, 311 (2025) | full_text | confirmed |
| C-012 | Wenlong Lu et al., Signature of Topological Surface Bands in Altermagnetic Weyl Semimetal CrSb, Nano Letters 25, 7343 (2025) | full_text | confirmed |
| C-013 | A. M. Toxen, Size Effects in Thin Superconducting Indium Films, Physical Review 123, 442 (1961) | abstract | confirmed |
| C-014 | O. O. Shvetsov et al., Lateral Josephson effect on the surface of the magnetic Weyl semimetal Co3Sn2S2, Physical Review B 101, 035304 (2020) | full_text | confirmed |
| C-015 | P. Scharnhorst, Critical Currents in Superconducting Tin and Indium, Phys. Rev. B 1, 4295 (1970) | abstract | confirmed |
| C-016 | Esin, Shvetsov, Timonina, Kolesnikov, Deviatov, Interface superconductivity in a type-II Dirac semimetal NiTe2, Nanomaterials 12, 4114 (2022) | metadata | unverified |

## Appendix C: Limits of this review

- The published JETP Letters version could not be opened, so its text was not compared with v3.
- No supplementary material or data exist; values for Figs. 3, 4 and 5b were read from vector graphics, Fig. 6 from the image. Fig. 5b periods assume equal field steps.
- Several sources were read only as arXiv preprints, including Ref. 74, on which the contradiction in I-2 rests.
- Branch separations in Ref. 74 are rough estimates from its vector figures.
- Refs. 87 and 88, which the paper cites for non-monotonic behaviour in the FFLO state, were not opened.
- Toxen (Ref. 80) and Scharnhorst (Ref. 79) were read as abstracts only; the 110 mT value, its field orientation and the current density 3×10^6 A/cm² are unverified.
- Indium gap and Pauli-limit numbers are textbook estimates made for this review.
- Number of devices and cooldowns is unknown, so nothing here says the effects are or are not reproducible.
