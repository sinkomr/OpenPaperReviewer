# Review of "Strain-enabled dynamical magnetoelectric coupling in BaFe12O19"

| | |
|---|---|
| Paper | arXiv:2611.31413v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-30 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper pumps a strained, 25 nm BaFe12O19 film near a 17 THz phonon and reports a rise in second-harmonic intensity and a fall in Kerr rotation, neither seen in an unstrained film, and reads this as a light-induced multiferroic state with a dynamical magnetoelectric coupling. The pump-induced changes in the strained film are visible in the data. The coupling and the long-range order are not established. The coupling term as written needs an in-plane magnetization that is neither measured nor shown to follow the oscillating phonon, and no long-range order is measured. In addition, the magnetization values used to test the coupling model are about half of the Kerr changes they are said to come from. No supplementary material was available.

**In plain language.** A thin magnetic film, squeezed slightly by the crystal it was grown on, responds to an infrared laser pulse in a way an unsqueezed one does not. That response is shown. The explanation, that light makes electric and magnetic order control each other, is not yet shown.

## 2. What the paper establishes

- After 17.4 THz pumping the strained film shows a prompt and a persistent rise of P-polarized SHG (B-02, B-12) and a hysteretic, field-odd reduction of Kerr rotation reaching about 36% at the highest fluence (C-01, C-03).
- The film is ferrimagnetic (A-08) with off-centred Fe sites and no long-range polar order (A-05), on a substrate giving 1.1% compression (A-04).
- The background citations on softening and the strain threshold hold (A-01, A-02), and the quadrilinear invariant is symmetry-allowed (D-01).
- Sound methods shown: electro-optic calibration of the pump, ±B antisymmetrized MOKE, and control traces on an unstrained film.

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed coupling is not shown to act (D-03)

The bilinear coefficient is η(M⊥·Q). M⊥ is zero to leading order in an easy-axis film and is not measured. Q oscillates at 17.4 THz, so the term averages to zero unless M⊥ oscillates with it. The paper says the canting arises from coupling to Q (p. 9), but does not show that spins can follow at that frequency. Q is also gone long before the delays at which the strongest coupling is claimed. These are derivations from the printed equation; the supplement, which was not available, might add rectified terms. Ordinary routes (heating of M, separate changes of χ(2), biquadratic terms) would also give anticorrelated signals.

#### I-2: Long-range ferroelectric order is inferred from one fit parameter (D-07)

No correlation length, domain or switching measurement is reported. The 9.3 meV barrier is below kT = 25.9 meV at 300 K, and a barrier much above the ~1 meV inter-site energy does not produce alignment. The late SHG change used corresponds to a polarization change of at most 2%.

### 3.2 Major

#### I-3: The magnetization data used to test the coupling do not match the measured Kerr changes (D-04, D-05)

Fig. 5a gives Kerr changes of about -33% (11 ps) and -23% (2 ps) at 35 mJ/cm2, so Mz/M0 ≈ 0.67 and 0.77 if Kerr angle is proportional to M, as the Methods and Fig. 3a state. Fig. 5b plots 0.82 and 0.88, which equal the square roots. The corrected late points fall below the range of the ā = -3.61 curve. The fitted ā, the barrier heights and the model agreement depend on this. An ellipticity-corrected magnetization in the unavailable supplement might explain the values, though p. 5 equates rotation with magnetization. The anticorrelated fluence trends survive; the model test must be redone.

![Fig. 5a and 5b of the paper](figures/fig5ab.png)

*Compare the lowest Δθ/θ0 points (-0.36, -0.22) in panel a with the lowest Mz/M0 points (0.82, 0.88) in panel b. From Fig. 5 of You et al., arXiv:2611.31413v1; cropped and resized.*

The linear relation claimed at both delays (D-05) is not testable at late delays, where Pz changes by at most 2%, and SHG and MOKE delays differ.

Resolution: state the conversion used; refit with Mz/M0 = 1 + δM.

#### I-4: The headline state is described more strongly than the signals allow (E-01, E-02, C-04)

SHG intensity and Kerr rotation are read directly as polarization and magnetization. No ellipticity is shown, although the Methods require it unless rotation and ellipticity changes are equal, and the cited analysis [C-006] asks for it on sub-picosecond timescales. Bulk-crystal pump data are absent. The unpumped film is already described as a room-temperature relaxor multiferroic in Ref. 37 [C-001].

#### I-5: Strain does not create the off-centring, and necessity is loosely controlled (A-06, E-03)

Ref. 37, the source of Fig. 2a, detects polar nanoregions in the unstrained crystal too, with off-centring of 0.42 Å against 0.51 Å in the film [C-001]. The unstrained film control differs in substrate as well as strain; the off-resonance control is SHG only, at an unstated fluence.

#### I-6: The printed SHG fit formula is wrong (B-08)

From the stated field and 6mm tensor, the horizontal channel is ∝ [(d31+d33±2d15) sin²φ/2 + d31 cos²φ]², not [½(d15+d31+d33) sin²φ + d33 cos²φ]². The d31, d33 and A2u statements need refitting or confirmation.

#### I-7: Heating, lifetime, soft-mode assignment and fluence argument are open (C-05, C-06, B-06, B-09, D-06)

Thermal exclusion and the >1 ns lifetime are only in the supplement. An estimate gives ΔT ≈ 4100 K times the absorbed fraction at 38 mJ/cm2 (assumed heat capacity 3.7 J cm-3 K-1, no heat loss), so a few percent absorption matters. Quadratic fluence terms do not single out a P-M coupling. The A2u assignment rests on unreported ratios. The early barrier of 0.72 meV uses the doubtful data and is about ten times below the single-site well implied by Ref. 37's Hamiltonian [C-001].

#### I-8: The first-principles support is not available (E-04)

The abstract's theory statement rests on material that was not supplied.

## 4. Minor and cosmetic points

- A-03: cited doping and ceramic studies do not show that 5% strain is inaccessible by pressure or epitaxy.
- A-07: interface SHG and the unstrained film are not excluded or shown.
- B-01: OPA wavelengths give 15.2 THz; 11 MV/cm does not match the plotted fluences.
- B-03, B-05: unstrained normalization undefined; Sout reduction at noise level.
- B-07: tensor ratios not reported.
- B-10, B-11: 21 THz fluence unstated; 15.4 THz point departs from ε2.
- B-13, B-14, B-15: fast, slow and 1.5 THz assignments are plausible, not isolated.
- B-16: electrostriction about a static P0 is not excluded by the unstrained null.
- B-04: bulk data absent.
- C-02: MOKE fit starts before the pump.
- D-02: biquadratic terms remain allowed in bulk.
- D-08, D-09: extended model unavailable; canting unmeasured.
- D-10 (cosmetic): Fig. 5 caption swaps early and late colours.
- D-11: the paraelectric group is P63/mmc, not P63mc.
- Also: caption of Fig. 4 describes a panel c that is absent; the supplement link is a placeholder.

## 6. References

Ref. 29, 11 and 21 support their use. Ref. 37 supports enhanced off-centring but shows nanoregions without strain. Refs. 45 and 49 support in part (49 asks for ellipticity). Ref. 31 does not show the limit it is cited for; Ref. 32 was read as an abstract [C-015]; Refs. 30 and 33 were not opened [C-014, C-016], so A-03 partly rests on their titles. The ~1 meV value of Ref. 26 could not be checked from its abstract. Ref. 44 concerns LaAlO3.

## 7. Methods

Sound: MBE growth with strain characterization in Ref. 37, pump field sampling, field-antisymmetrized MOKE, presence of controls. Gaps: pump conditions per figure; SHG tensor analysis; missing ellipticity; undocumented conversion to order parameters; heating; no repeat numbers, code or deposited data.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 2 and 3) and the model test (item 1):

1. State the conversion behind Fig. 5b and refit with Mz/M0 = 1 + δM, SHG and MOKE at the same delays and fluences.
2. Derive a coupling with a non-zero cycle average and measure in-plane magnetization or cross-control.
3. Measure polar correlation length in the pumped state (time-resolved diffraction or SHG imaging).
4. Kerr ellipticity; absorbed fraction and temperature rise; long-delay scan.
5. Corrected SHG expressions with tensor values; unstrained and relaxed-film controls; MOKE at 21 THz.
6. Supply the supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: Light-induced room-temperature multiferroic state realized | established in part |
| E-02: SHG/MOKE show enhanced polarization and weaker moment, strained only | established in part |
| C-01: Kerr rotation falls by up to 40%, strained film only | established |
| C-04: Kerr change equals magnetization change | established in part |
| A-06: Strain generates the local symmetry breaking | established in part |
| D-03: Strain-enabled bilinear dynamical magnetoelectric coupling | not established |
| E-04: First-principles theory shows the effect is strain-enabled | not established |
| E-03: Strong excitation and strain are both essential | established in part |
| D-07: Long times: long-range ordered ferroelectric state | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | BaM is near a ferroelectric transition | 1 | Supported | none | Medium |
| A-02 | Strain above 5% predicted to give ferroelectricity | 1 | Supported | none | High |
| A-03 | That strain is inaccessible conventionally | 1 | Partially Supported | Minor | Medium |
| A-04 | Films carry 1.1% compressive strain | 1 | Supported | none | Medium |
| A-05 | Ptychography shows off-centred Fe, no long-range order | 2 | Supported | none | Medium |
| A-06 | Strain generates the local symmetry breaking | 2 | Partially Supported | Major | High |
| A-07 | Static SHG shows C6v polar film, absent in crystal | 2 | Partially Supported | Minor | Medium |
| A-08 | Film remains ferrimagnetic, Kerr angle matches reports | 1 | Supported | none | Medium |
| B-01 | Resonant pump: 17.4 THz from DFG of two OPA signals | 1 | Partially Supported | Minor | High |
| B-02 | Strained film SHG jumps then keeps a slow component | 2 | Supported | none | High |
| B-03 | Unstrained film shows no SHG change | 2 | Partially Supported | Minor | Medium |
| B-04 | Bulk crystals also show no change | 2 | Cannot Evaluate | Minor | High |
| B-05 | Long-lived SHG keeps C6v; Pout up, Sout down | 2 | Partially Supported | Minor | Medium |
| B-06 | Pump-induced signal lasts more than 1 ns | 3 | Cannot Evaluate | Major | High |
| B-07 | d33/d31 ratios indicate A2u soft-mode distortion | 2 | Cannot Evaluate | Minor | High |
| B-08 | Printed RA-SHG fit expressions | 1 | Contradicted | Major | High |
| B-09 | Pump couples to the soft mode, toward long-lived multiferroic | 3 | Unsupported | Major | Medium |
| B-10 | Off-resonant 21 THz pumping gives no response | 2 | Partially Supported | Minor | Medium |
| B-11 | Pump-frequency dependence follows phonon absorption | 2 | Partially Supported | Minor | Medium |
| B-12 | SHG has a fast and a slow component | 1 | Supported | none | High |
| B-13 | Fast component is a Q²P coupling following IR lifetime | 2 | Partially Supported | Minor | Medium |
| B-14 | Slow component is acoustic strain generation | 2 | Partially Supported | Minor | Medium |
| B-15 | 1.5 THz oscillations are the polar soft mode | 2 | Partially Supported | Minor | Medium |
| B-16 | Unstrained null rules out electrostriction | 2 | Unsupported | Minor | High |
| C-01 | Kerr rotation falls by up to 40%, strained film only | 2 | Supported | none | Medium |
| C-02 | Kerr change saturates within ~5 ps | 1 | Partially Supported | Minor | Medium |
| C-03 | Long-lived MOKE change is hysteretic like equilibrium | 1 | Supported | none | Medium |
| C-04 | Kerr change equals magnetization change | 3 | Partially Supported | Major | Medium |
| C-05 | Thermal and electronic causes are excluded | 3 | Cannot Evaluate | Major | High |
| C-06 | Linear-quadratic fluence dependence implies coupling | 2 | Unsupported | Major | Medium |
| D-01 | Lowest-order allowed coupling of Mz, Pz, M-perp and Q | 2 | Supported | none | Medium |
| D-02 | In bulk no phonon-driven effect should occur | 2 | Partially Supported | Minor | Medium |
| D-03 | Strain-enabled bilinear dynamical magnetoelectric coupling | 3 | Unsupported | Critical | Medium |
| D-04 | Measured Mz/M0 and Pz/P0 values in Fig. 5b | 2 | Contradicted | Major | Medium |
| D-05 | Mz falls linearly with Pz at both delays | 2 | Partially Supported | Major | High |
| D-06 | Early-delay barrier 0.72 meV: weak ferroelectric regime | 2 | Unsupported | Major | Medium |
| D-07 | Long times: long-range ordered ferroelectric state | 3 | Unsupported | Critical | High |
| D-08 | Extended model fits all data quantitatively | 2 | Cannot Evaluate | Minor | High |
| D-09 | Coupling acts like DMI: tunable canting | 3 | Unsupported | Minor | Medium |
| D-10 | Fig. 5 caption: early is dark, late is light | 1 | Contradicted | Cosmetic | High |
| D-11 | Paraelectric parent phase is P63mc | 1 | Contradicted | Minor | High |
| E-01 | Light-induced room-temperature multiferroic state realized | 3 | Partially Supported | Major | Medium |
| E-02 | SHG/MOKE show enhanced polarization and weaker moment, strained only | 3 | Partially Supported | Major | Medium |
| E-03 | Strong excitation and strain are both essential | 3 | Partially Supported | Major | Medium |
| E-04 | First-principles theory shows the effect is strain-enabled | 2 | Cannot Evaluate | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., arXiv:2609.21352 (Ref. 37) | full_text | confirmed |
| C-002 | Wang and Xiang, PRX 4, 011035 | full_text | confirmed |
| C-003 | Rowley et al., Sci. Rep. 6, 25724 | full_text | confirmed |
| C-004 | Nova et al., Science 364, 1075 | full_text | confirmed |
| C-005 | Nova et al., Nat. Phys. 13, 132 | full_text | confirmed |
| C-006 | Razdolski et al., JPCM 29, 174002 | abstract | confirmed |
| C-007 | Koopmans et al., PRL 85, 844 | abstract | confirmed |
| C-008 | Denev et al., J. Am. Ceram. Soc. 94, 2699 | abstract | confirmed |
| C-009 | Zhang et al., PRB 101, 104102 | abstract | confirmed |
| C-010 | Li et al., npj Quantum Mater. (Ref. 44) | abstract | confirmed |
| C-011 | Shao et al., APL 114, 242902 | abstract | confirmed |
| C-012 | Shirk and Buessem, J. Appl. Phys. 40, 1294 | abstract | confirmed |
| C-013 | Fechner et al., PRMaterials 2, 064401 | abstract | confirmed |
| C-014 | Waqar et al., Appl. Phys. A 124, 286 (Ref. 30) | metadata | unverified |
| C-015 | Apostolova et al., Phys. Status Solidi B 258, 2100069 (Ref. 32) | abstract | confirmed |
| C-016 | Rafiq et al., J. Electron. Mater. 46, 241 (Ref. 33) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material or ancillary files; claims resting on it are Cannot Evaluate. D-03 and D-04 could be affected by what it contains.
- Values read from figures have the uncertainties stated in the extraction.
- Refs. 26, 31, 44, 49 and several benchmarks were read as abstracts only; Ref. 26's full text could not be reached (session network policy refused the authors' host). Ref. 22 was not read. Refs. 38-40, 46, 48 were not read.
- Refs. 29, 11, 45, 21 were read as arXiv versions.
- Paper data are not public.
