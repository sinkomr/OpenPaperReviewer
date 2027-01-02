# Review of "Magnetic properties and Fermi-surface topology of kagome magnet HoV6Sn6"

| | |
|---|---|
| Paper | arXiv:2609.36258v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, high-field tunnel-diode-oscillator (TDO) measurements and DFT+U calculations on HoV6Sn6. The transition near 2.4 K, the c-axis magnetic anisotropy, the presence of quantum oscillations up to about 9 kT and the kagome character of the calculated bands hold. The main problem is that the calculations cannot support what the abstract says they support: one ferromagnetic-versus-nonmagnetic energy difference, with no spin-orbit coupling reported, cannot select ferromagnetism or a moment direction (C-02). The low-frequency part of the quantum-oscillation analysis is not shown to be robust, only one effective mass is reported, and the agreement with calculation is clear only for one high-frequency branch.

**In plain language.** The magnetic measurements agree with earlier work: the holmium spins prefer to point along one crystal axis. The high-field experiment clearly shows fast wiggles that reveal the size of some electron orbits. The computer calculation does not independently show why the spins point that way, and it matches only part of the measured orbits.

## 2. What the paper establishes

- Curie-Weiss behaviour at high temperature and a transition near 2.4 K, consistent with independent neutron and heat-capacity work (A-01).
- A strong c-axis preference: 9.4 muB/Ho at 7 T along c against 7.2 muB/Ho in plane, still rising (A-06, A-08, A-09, A-10).
- Quantum oscillations visible in the raw TDO signal, with a component near 9 kT reproducible from -8 to 42 degrees and an oscillation near 50-60 T (B-01). The 17.6 kT peak is reasonably read as a harmonic (B-07).
- Calculated flat band, van Hove-like points, Dirac-like crossing and V-d dominated states at the Fermi level, as expected for this family (C-03, C-04).
- The upper high-frequency branch (about 8.9 kT) matches a calculated Band 94 orbit within about 10 % (part of D-02).
- No earlier quantum-oscillation study of this compound was found in a brief search (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The calculations do not support a ferromagnetic c-axis ground state (C-02)

The only comparison is ferromagnetic against nonmagnetic (p. 9), which for a Ho 4f shell favours any spin-polarised state. No antiferromagnetic arrangement and no second moment direction is computed. The bands are without spin-orbit coupling (Fig. 6 caption) and the methods mention none; without it the energy does not depend on moment direction (C-017). The c-axis state is an input taken from neutron work. The narrower wording of Sec. IV (the ferromagnetic c-axis cell lies below the nonmagnetic one) does not bear on ferromagnetic against antiferromagnetic order or on direction. The physical state itself is supported by that work (C-001) and by Fig. 2; what does not stand is the statement that the calculations support it. Fix: spin-orbit total energies for c and in-plane moments and for an antiferromagnetic stacking, or delete the statement.

### 3.2 Major

#### I-2: The in-plane 7 muB is not a saturation moment (A-07)

The abstract gives saturation moments of 9.5 and 7 muB. The body, caption and conclusions say the in-plane magnetization does not saturate by 7 T. The narrower statement (moments of 9.4 and 7.2 muB at 7 T and 2 K) holds.

#### I-3: Low-frequency Fourier features are only partly shown to be robust (B-02, B-05)

Fig. 3(e) points are 272 T apart, so 775 T and 1.62 kT lie 3 and 6 points from zero after polynomial subtraction, next to a 50 T oscillation with under one period in that window. The angle-independent branch plotted between 530 and 760 T sits on the second and third points of the same grid. The paper does show a second window (Fig. 3(d), 15-41.5 T), with small bumps near 0.9 and 1.6 kT on the tail of the 48 T peak; this supports the features at 0 degrees only partly. At 32 degrees the wide-window spectrum of Fig. 5(b) shows no distinct peak near 680 T. A background or leakage origin (hypothesis) is not excluded. It would be falsified by peaks that stay put when the window width and polynomial order are changed. The same spacing, and the extent of the trace in Fig. 3(c), also contradict the stated 30-41.5 T window (B-03, Minor).

#### I-4: One mass and no derived geometry (B-12)

The abstract says angle and temperature data determine the Fermi-surface geometry and cyclotron masses. One mass is reported (0.64 me, 59 T orbit); its uncertainty omits visible systematics (B-10, B-11, Minor). Beyond the qualitative statement that the low- and high-frequency orbits differ in geometry (p. 7), geometry is only compared with calculation.

#### I-5: Agreement with DFT is partial (D-01, D-02, D-03)

At 0 degrees: 8.95 kT against 8.7 calculated; 6.65 kT against 5.1; 775 T has no calculated counterpart; 1.62 kT is missing from Fig. 8 without comment. Below 15 degrees the lower high-frequency branch is flat near 6.7 kT where the calculation rises from 5.1 kT, although at 17-27 degrees the two agree to about 10 %. Up to about 38 degrees Fig. 8(a) shows no calculated value near the 54 T branch (nearest about 25 and 100 T), and proximity alone does not identify the 160 T branch. The paper does state that the ~600 T branch is not reproduced. The narrower result is one well-matched high-frequency branch and tentative assignments elsewhere.

## 4. Minor and cosmetic points

- **A-02** (Minor, Contradicted): The opened copy of [40] gives 2.5 K for HoV6Sn6, not 3.71 K.
- **A-03** (Minor, Partially Supported): Values are consistent with the plot, but the fit range is unstated and the quoted errors cannot include the choice of range or a constant term.
- **A-04** (Minor, Partially Supported): Effective moments agree to within about 8 %, but Weiss temperatures differ: 4.5 K in [17] and −0.66 K (low-T fit) in [40].
- **A-11** (Minor, Partially Supported): [40] reports 8.81 muB along c and 9.71 muB in plane at 7 T, unlike this paper.
- **A-12** (Minor, Partially Supported): The 5 mT curve is 26 % below the 0.1 T curve at every temperature, which linear response does not allow.
- **B-03** (Minor, Contradicted): Fig. 3(c) plots only about 36-41.5 T, not 30-41.5 T, and the 272 T point spacing of Fig. 3(e) (a 30 T start allows at most 108 T) matches that.
- **B-04** (Cosmetic, Partially Supported): [56] and [58] report signals near 9 kT; [59] reports a highest frequency near 2.8 kT.
- **B-06** (Minor, Contradicted): The arrowed peak is about 9.0 kT up to 12 degrees, drops to 7.85 kT at 22 degrees and returns to 9.3 kT at 42.
- **B-08** (Minor, Contradicted): Figs. 4(b) and 8 show about 9 kT and about 680 T at 32 degrees.
- **B-09** (Minor, Contradicted): The peak is at 175 T, three times 59 T, not twice (it is about twice the 85 T maximum of the 5 and 7 K spectra).
- **B-10** (Minor, Partially Supported): The trend follows LK, but points depart by up to 0.18 of the zero-temperature amplitude and the spectra use different field ranges.
- **B-11** (Minor, Partially Supported): A light mass of order 0.6-0.7 me follows; the 10 % error omits systematic effects of at least that size.
- **B-13** (Minor, Unsupported): All listed values (0.10 to 0.36 me) lie below 0.64 me. The list is not claimed to be complete, and [56] reports 0.79 and 1.21 me, but for orbits of 1470 and 850 T.
- **B-14** (Minor, Contradicted): The accepted manuscript of [58] gives 0.29 me for the 12 T orbit.
- **C-05** (Minor, Cannot Evaluate): The spin channel and band indexing are not given, so Fig. 7 cannot be matched to the many crossings in Fig. 6(a).
- **C-06** (Cosmetic, Partially Supported): Fig. 6(c) has no Ho-p curve (it shows Ho-d); the Sn-p statement holds.
- **D-04** (Minor, Unsupported): A factor-of-two ratio does not bear on how much a small orbit moves with the Fermi level, and the measured branch itself is uncertain.
- **E-02** (Minor, Partially Supported): The paper itself cites several quantum-oscillation studies of 166 compounds; the gap is specific to HoV6Sn6.
- **E-03** (Cosmetic, Partially Supported): [24] and [25] cover Gd and Ho; the YV6Sn6 statement needs another source such as [15].
- Fig. 1(b) inset: the Tc line is drawn at 2.3 K and labelled 2.4 K. Page 6 defines theta as the angle between the sample surface and the c axis, while the inset shows it between c and H. Fig. 6(c) axis reads 'DOE'. Ref. [1] gives volume 612.

## 6. References

[51] supports the neutron statements. [56] and [65] support their quoted masses. [58] gives 0.29 me, not 0.19 me, for the 12 T orbit (accepted manuscript). [40], read as a preprint, gives 2.5 K, not 3.71 K, and a different high-field anisotropy. [17] agrees on the easy axis but gives theta_c = 4.5 K against 6.63 K here. [59] supports its mass but not a 9 kT signal. [39] could not be opened, so the values attributed to it are unverified. Most background references were not checked.

## 7. Methods

Sound: high-field TDO reaching fast oscillations in raw data, angle coverage, a standard LK form whose refit reproduces 0.63 me, and an established DFT toolchain for band features. Gaps: no structural characterization or crystal list; unstated CW fit range; 5 mT susceptibility inconsistent with 0.1 T; FFT windows and background robustness not shown and differing between temperatures; no SOC or antiferromagnetic alternatives; no data availability statement.

## 8. What would settle the open questions

1. Spin-orbit total energies for c and in-plane moments and an antiferromagnetic cell (resolves I-1; this alone is the smallest set for the Critical finding).
2. FFT spectra against field window and background order, with window, taper and padding stated (I-3).
3. LK fits with a common window for all temperatures, including the high-frequency branches (I-4).
4. A branch-by-branch table of measured and calculated frequencies, including 1.62 kT, with a Fermi-level-shift study (I-5).
5. Remeasure the 5 mT susceptibility; list crystals and characterization.
6. Rewrite the abstract's in-plane value as a 7 T moment (I-2).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Curie-Weiss behaviour and transition | established |
| A-07: Saturation moments in abstract | established in part |
| A-08: c-axis preference | established |
| B-01: Oscillations up to 9 kT | established |
| B-12: Geometry and masses determined | established in part |
| C-02: Calculations support FM along c | not established |
| C-03: Kagome band features | established |
| C-04: V-d dominance | established |
| D-01: Overall agreement with DFT | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Curie-Weiss behaviour and transition | 1 | Supported | none | High |
| A-02 | Literature transition temperatures | 1 | Contradicted | Minor | Medium |
| A-03 | Curie-Weiss parameters | 1 | Partially Supported | Minor | Medium |
| A-04 | Agreement of CW parameters | 1 | Partially Supported | Minor | Medium |
| A-05 | Effective moment near free ion | 1 | Supported | none | Medium |
| A-06 | M(H) anisotropy | 1 | Supported | none | High |
| A-07 | Saturation moments in abstract | 1 | Partially Supported | Major | High |
| A-08 | c-axis preference | 1 | Supported | none | High |
| A-09 | Agreement with neutron work | 1 | Supported | none | High |
| A-10 | No hysteresis | 1 | Supported | none | Medium |
| A-11 | Comparable literature M(H) | 1 | Partially Supported | Minor | Medium |
| A-12 | Susceptibility at 5 mT and 0.1 T | 1 | Partially Supported | Minor | Medium |
| B-01 | Oscillations up to 9 kT | 2 | Supported | none | High |
| B-02 | Six frequencies | 2 | Partially Supported | Major | Medium |
| B-03 | FFT field window | 1 | Contradicted | Minor | High |
| B-04 | High frequencies in related kagome metals | 1 | Partially Supported | Cosmetic | Medium |
| B-05 | Low-frequency branch angle independence | 2 | Partially Supported | Major | Medium |
| B-06 | Angular shift of 8.95 kT | 2 | Contradicted | Minor | High |
| B-07 | 17.61 kT as harmonic | 1 | Supported | none | Medium |
| B-08 | Only one frequency at 32 degrees | 1 | Contradicted | Minor | Medium |
| B-09 | 175 T as second harmonic | 1 | Contradicted | Minor | High |
| B-10 | LK description of amplitude | 1 | Partially Supported | Minor | High |
| B-11 | Effective mass value | 2 | Partially Supported | Minor | Medium |
| B-12 | Geometry and masses determined | 2 | Partially Supported | Major | High |
| B-13 | Mass within literature range | 1 | Unsupported | Minor | Medium |
| B-14 | LuV6Sn6 mass | 1 | Contradicted | Minor | Medium |
| C-01 | FM below nonmagnetic | 1 | Supported | none | Medium |
| C-02 | Calculations support FM along c | 2 | Unsupported | Critical | High |
| C-03 | Kagome band features | 1 | Supported | none | Medium |
| C-04 | V-d dominance | 1 | Supported | none | High |
| C-05 | Two Fermi-surface bands | 1 | Cannot Evaluate | Minor | Low |
| C-06 | Ho-p weight | 1 | Partially Supported | Cosmetic | High |
| D-01 | Overall agreement with DFT | 2 | Partially Supported | Major | High |
| D-02 | High-frequency branches | 2 | Partially Supported | Major | High |
| D-03 | Low-frequency branches | 2 | Unsupported | Major | Medium |
| D-04 | Rigid shift unlikely | 1 | Unsupported | Minor | Medium |
| E-01 | First quantum-oscillation study | 2 | Supported | none | Medium |
| E-02 | Fermiology unexplored | 1 | Partially Supported | Minor | Medium |
| E-03 | Topological features cited | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhou et al., PRResearch 6, 043291 | full_text | confirmed |
| C-002 | Lee and Mun, PRMaterials 6, 083401 | full_text | confirmed |
| C-003 | Zhang et al., PRMaterials 6, 105001 | full_text | confirmed |
| C-004 | Zeng et al., PRB 109, 104412 | metadata | unverified |
| C-005 | Devi et al., arXiv:2601.09046 | full_text | confirmed |
| C-006 | Phillips et al., PRB 111, 155136 | full_text | confirmed |
| C-007 | Shrestha et al., PRB 108, 245119 | full_text | confirmed |
| C-008 | Ma et al., PRL 126, 246602 | full_text | confirmed |
| C-009 | Peng et al., PRL 127, 266401 | full_text | confirmed |
| C-010 | Dhital et al., PRB 109, 235145 | full_text | confirmed |
| C-011 | Hu et al., Sci. Adv. 8, eadd2024 | full_text | confirmed |
| C-012 | Pokharel et al., PRB 104, 235139 | full_text | confirmed |
| C-016 | Wilson and Ortiz, Nat. Rev. Mater. (2024) | metadata | unverified |
| C-017 | Miura and Okabayashi, arXiv:2209.04070 | full_text | confirmed |
| C-013 | Beekmann et al., arXiv:2607.15248 (background) | abstract | confirmed |
| C-014 | Ortiz et al., J. Am. Chem. Soc. 147, 5279 (record only) | metadata | unverified |

## Appendix C: Limits of this review

- Preprints or accepted manuscripts were read, not published versions: C-001 to C-003 and C-006 to C-012, C-017.
- [39] was not obtained; [37], [54], [57], [60], [61], [66], [67] and other background references were not opened. DOIs of references were assigned by the reviewer, since the paper prints none.
- No raw data: the FFT and background findings rest on the figures and on values read from them.
- The checklist benchmarks P-14 and P-15 are unverified judgement.
- No human has checked this review.
