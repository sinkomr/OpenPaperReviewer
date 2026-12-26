# Review of "Solid-state nuclear magnetic resonance search for axion-like dark matter with broadband SQUID magnetometry"

| | |
|---|---|
| Paper | arXiv:2609.07908v1 |
| Notices on the paper | none found. A published version exists (Universe 12, 327, 2026); its abstract states different mass and frequency ranges [C-007] |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a 207Pb NMR search for axion-like dark matter near 20 neV with a broadband SQUID pickup, finds nothing, and quotes |g_d| < 4×10⁻⁴ GeV⁻² at 95 % confidence. Low-field 207Pb resonance is clearly detected and a voltage-per-radian scale is measured. The quoted limit is not established as written: the paper's own Fig. 7 lies above 4×10⁻⁴ over much of the covered range, the covered masses and bands differ from those in the abstract, and the absolute scale cannot be rebuilt from the paper. The most important single reason is that the spectral response used in the signal model is not shown to be the spins': Fig. 4 has the width of the 40 µs excitation pulse.

**In plain language.** The experiment looked for a faint radio-frequency signal that one kind of dark matter would produce in lead nuclei, and saw none. That null result is credible for a sufficiently strong signal. How strong a signal it really rules out is less certain than the paper states.

## 2. What the paper establishes

- 207Pb NMR in poled PMN-PT is detected at low field with an untuned SQUID circuit: spectra or responses are shown near 4.64 and 4.70 MHz, and fitted amplitudes for 12 field settings (A-02).
- Using saturation over a pulse train to get the tip angle gives a voltage-per-radian scale near 3.6 mV/rad (A-04, to about 10 % scatter). In that sense the small-tip-angle calibration is demonstrated (A-12); the spin lineshape is not (I-2).
- Values tied to other work match their sources: E* and its ≈50 % uncertainty (A-01, D-05), the 2000 ppm linewidth (A-08), and T1 with its field dependence, which agree with a companion report (A-09, A-10).
- The weak-drive, unsaturated regime applies (B-02), and the coherence time is far from both T2* and the block length (B-03).
- The 3.355σ threshold is the standard one for a 5σ target at 95 % (C-02); the filtered noise core is Gaussian (C-03).
- Filter attenuation was measured by injection and corrected.
- No candidate survived (D-04), the apparatus has some sensitivity at these neV masses (D-07), and there is clear room to improve (D-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The abstract's mass and frequency ranges do not match the data (D-01, D-02)

Established (arithmetic, E = hf): 4.6–5.0 MHz is 19.0–20.7 neV, not 19.5–20.5 neV. Fig. 7 covers 4.568–4.767, 4.788–4.970 and 5.232–5.292 MHz, that is 18.89–19.71, 19.80–20.55 and 21.64–21.89 neV. The published version's abstract states 18.9–20.6 and 21.6–21.9 neV [C-007]. Resolution: quote the covered intervals, with gaps.

#### I-2: The spin response function is the pulse's, and Eq. (1)'s prefactor is off (A-11, B-01)

A 40 µs rectangular pulse has a sinc response of FWHM 30 kHz. Fig. 4's points at ±10 kHz sit at 0.75–0.76 of the peak; sinc predicts 0.76, or 0.79 after convolution with a T2 = 35 µs line. The free-induction line in Fig. 3a is about 9–11 kHz wide. The dashed curve itself has a width of about 35 kHz. The earlier CASPEr-electric excitation spectrum used 1.6 ms pulses [C-001]. Fig. 4's peak of 18.4 gives unit area only if the axis is 1/MHz, not 1/kHz. Separately, a unit-area Lorentzian needs a factor π (angular frequency) or 1/2 (ordinary frequency) in Eq. (1) to reproduce the Bloch steady state Mz Ω T2. If the analysis used Fig. 4's λ directly in Eq. (1), the two effects partly cancel on resonance (net ×1.9, conservative) and, midway between field points, can go the other way by up to 2.3× (Methods, topic 2). The scallops of Fig. 7 fit a ≈35 kHz width, which indicates, but does not prove, that Fig. 4 was used. Resolution: measure the lineshape with long weak pulses or deconvolve, and state the coded formula.

#### I-3: The quoted bound of 4×10⁻⁴ GeV⁻² is not established (D-03)

- Fig. 7: minima 3.8–4.6×10⁻⁴ in the two lower bands and about 5×10⁻⁴ in the upper; cusps up to ≈7.4×10⁻⁴.
- Order-of-magnitude estimate (speculative in absolute terms): at 4757 kHz, g_d = 4×10⁻⁴ gives a signal of 0.12 µV amplitude, 0.0073 µV², against σ ≈ 0.023 µV² in Fig. 5. That is 0.3σ; 5σ would need g_d ≈ 1.6×10⁻³ (8×10⁻⁴ with λ = T2 = 35 µs). It assumes the filtered PSD reads signal mean-square voltage and that Fig. 5 is the combined data for that field. A different normalization of the filtered PSD, or limits computed from more data than Fig. 5 shows, could remove the discrepancy.
- The narrower statement that holds: no signal was found, and the plotted bound is frequency-dependent, 4–7×10⁻⁴, with an absolute scale not reproducible from the paper.

Resolution: give the PSD-to-g_d conversion with numbers for one field and an uncertainty budget.

#### I-4: The statement of how the limit was converted uses the threshold, not the target signal (C-06)

The paper says the "3.335σ value" is converted into coupling. The cited method and the earlier CASPEr-electric analysis exclude the 5σ signal [C-001, C-002]. If the text is accurate, the quoted bound on g_d is too strong by sqrt(5/3.355) = 1.22. It may be a wording error; the code would settle it.

#### I-5: Vetoes and recovery are not tested at the claimed sensitivity (C-04, C-05)

Injections with filtering start at 1.5×10⁻³, 3.8 times the limit (14 times in power), and although the paper says injections are meant to show that signals are not rejected, no injected signal is reported through the field-dependence or rescan vetoes that removed all 8484 candidates. The 95 % coverage is therefore untested. Resolution: inject at the 5σ coupling at many frequencies and quote the surviving fraction.

## 4. Minor and cosmetic points

- A-03: Fig. 3b is not proportional within errors (A/τ rises 54 %), so it does not verify linearity.
- A-04: χ² ≈ 48/11 in Fig. 3d; 12 of 22 fields shown; Fig. 3c's fit has an offset that Eq. (4) lacks.
- A-05: by Eq. (2), α should scale with f (15 % across the bands); θ varies 2.2×, not 1/f.
- A-06: the earlier α is not quoted (Cannot Evaluate).
- A-07: 30 µs corresponds to 10.6 kHz, not 9 kHz.
- B-04: 3.6×10⁻⁴² GeV⁴ is 0.47 GeV/cm³; the cited source uses 0.3 [C-004], which would weaken g_d by 1.25.
- C-01: "do not get suppressed" conflicts with the 9 % of Fig. 6.
- C-05: injected couplings are recovered only from 1.5×10⁻³ upward (see I-5).
- C-07: 68 blocks of 30 s is 34 min, not 5+5 min.
- No data or code availability statement.

## 6. References

[58], [60], [56] support their use. [61] and [38] support the method but not, respectively, converting the threshold value, or the absence of suppression. [31] does not give the quoted density. [59] could be read only as an abstract.

## 7. Methods

Calibration by saturation is a sound idea; its reporting has gaps. The lineshape measurement is limited by the excitation pulse. Threshold statistics are standard; the conversion to coupling is not documented. Filter attenuation is handled well; vetoes are untested. Several ranges and numbers disagree between text and figures.

## 8. What would settle the open questions

Smallest set for the headline limit (1–3):
1. The PSD-to-g_d formula with one worked field point, including λ, its normalization and the combination rule.
2. A lineshape measured with pulses of 300 µs or more, or a deconvolution of Fig. 4.
3. End-to-end injections at g_d ≈ 4×10⁻⁴ through both vetoes.
4. α, θ and frequency for all 22 fields.
5. Corrected ranges, integration time and density convention.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: 207Pb NMR detected broadband | established |
| A-12: detection and small-tip calibration | established |
| D-01: mass ranges searched | established in part |
| D-02: calibrated frequency bands | established in part |
| D-03: g_d < 4×10⁻⁴ GeV⁻² | established in part |
| D-04: no discovery | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | E* and polarization | 1 | Supported | none | High |
| A-02 | 207Pb NMR detected | 2 | Supported | none | High |
| A-03 | linearity verified | 1 | Unsupported | Minor | High |
| A-04 | α = 3.6 mV/rad | 2 | Partially Supported | Minor | Medium |
| A-05 | α frequency independent | 1 | Contradicted | Minor | Medium |
| A-06 | agrees with Ref. 59 | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | T2* and linewidth | 1 | Partially Supported | Minor | High |
| A-08 | matches 2000 ppm | 1 | Supported | none | High |
| A-09 | T1 = 17 s | 1 | Supported | none | High |
| A-10 | short T1 from low field | 1 | Supported | none | Medium |
| A-11 | lineshape λ measured | 2 | Contradicted | Major | High |
| A-12 | calibration demonstrated | 2 | Supported | none | Medium |
| B-01 | Eq. (1) | 2 | Partially Supported | Major | Medium |
| B-02 | weak-drive regime | 1 | Supported | none | High |
| B-03 | τa ≈ 60 ms | 1 | Supported | none | Medium |
| B-04 | ρDM value | 1 | Contradicted | Minor | High |
| C-01 | filter does not suppress | 2 | Contradicted | Minor | High |
| C-02 | threshold 3.355σ | 1 | Supported | none | High |
| C-03 | Gaussian model | 1 | Supported | none | Medium |
| C-04 | candidate veto | 2 | Partially Supported | Major | Medium |
| C-05 | injection agrees | 2 | Partially Supported | Minor | Medium |
| C-06 | threshold converted to g_d | 2 | Contradicted | Major | Medium |
| C-07 | acquisition time | 1 | Contradicted | Minor | High |
| D-01 | mass ranges | 2 | Partially Supported | Major | High |
| D-02 | frequency bands | 2 | Partially Supported | Major | High |
| D-03 | limit on g_d | 2 | Partially Supported | Major | Medium |
| D-04 | no discovery | 2 | Supported | none | High |
| D-05 | E* 50 % uncertainty | 1 | Supported | none | High |
| D-06 | orders of magnitude gain | 2 | Supported | none | Medium |
| D-07 | neV sensitivity | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. Aybas et al., doi:10.1103/PhysRevLett.126.141802 | full_text | confirmed |
| C-002 | B. M. Brubaker et al., doi:10.1103/PhysRevD.96.123008 | full_text | confirmed |
| C-003 | J. Ádám et al., arXiv:2604.25548 | full_text | confirmed |
| C-004 | P. W. Graham et al., doi:10.1103/PhysRevD.88.035023 | full_text | confirmed |
| C-005 | A. V. Gramolin et al., doi:10.1103/PhysRevD.105.035029 | full_text | confirmed |
| C-006 | A. J. Winter et al., doi:10.1002/andp.202300252 | abstract | confirmed |
| C-007 | A. J. Winter et al., doi:10.3390/universe12110327 | abstract | confirmed |
| C-008 | A. V. Gramolin et al., doi:10.1038/s41567-020-1006-6 | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. [59]: abstract only. The published version of this paper: Crossref abstract only, so whether it changes anything beyond the ranges is unknown.
- Refs. [31], [38], [56], [58], [61] read as arXiv versions.
- Background references without identifiers were not checked.
- Ref. [59] was opened only as an abstract; the agreement claimed with it (A-06) could not be judged.
- No raw data or code; the signal estimate in I-3 rests on stated assumptions.
- Values from figures were read from 300–600 dpi renders.
