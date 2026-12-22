# Review of "Cavity-enhanced second-harmonic generation from Rydberg excitons in Cu2O"

| | |
|---|---|
| Paper | arXiv:2611.09705v1 |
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

The paper reports second-harmonic spectroscopy of even-parity Rydberg excitons in a Cu2O microcavity resonant at both pump and harmonic. The spectroscopy holds: S and D resonances are seen, a weak n = 10 D feature extends cavity work, and intensity clearly follows the pump-cavity resonance. The headline enhancement does not hold as stated. The factor 21 ± 2 is a ratio between pump detunings of the same device, not an enhancement over a cavity-free reference, and the "additional enhancement" from the harmonic cavity is inferred by comparing it with a model of a different quantity. Under the Airy model the paper uses for finesse, a resonance to near anti-resonance contrast from the pump cavity alone would already be about 56.

**In plain language.** The authors put a crystal between mirrors and saw its excited states light up at twice the laser frequency. That part is convincing. Their number for how much the mirrors boost the light compares the device with itself at different tunings, so it does not show how much better it is than no mirrors, or that the second mirror resonance helps.

## 2. What the paper establishes

- A doubly resonant Cu2O cavity with modes in both bands (A-01) and a pump-cavity Q consistent with its mode spacing (A-03).
- Even-parity excitons seen by SHG in a cavity, with no earlier report found (B-01), reaching a D feature at n = 10 (B-02).
- Quadratic power dependence (B-05), strong pump-detuning dependence (C-01) dominated by the pump field (C-02).
- An n dependence that is not imposed by the pump resonance (C-05), as also reported without a cavity (C-06).
- A strain explanation of the 1 meV shift (A-09), correct arithmetic for the model values (D-05), and a measured η within the stated sample-to-sample range (D-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The harmonic-cavity contribution is not shown (D-01)

Eq. (1) gives enhancement relative to a single pass: 12.2 from the pump cavity, 11.7–26 with the harmonic cavity. The measurement compares Δp = 0 with Δp = 8 meV, roughly half the 17 meV mode spacing. For F = 4 (ρ = 0.465) the pump-only value of that contrast is ((1+ρ)/(1−ρ))⁴ = 56, and the paper's measured pump transmission (Fig. 1d, squared) falls further still. The measured 21 therefore cannot show a surplus from the harmonic cavity. A harmonic-detuning scan at fixed pump resonance would test it.

### 3.2 Major

#### I-2: What the factor 21 measures (D-02, D-03, D-06)

Both methods are contrasts between pump detunings of one device, with no cavity-free reference; the conclusion nevertheless calls 21 an increase in SHG efficiency (D-02). The 8 meV data are not shown (Fig. 3c spans ±5 meV). The second method's 40/1.9 rests on a ratio for which no spectrum is shown; the fitted curves give about 15 or less near resonance and at most about 27 (D-03). Because 21 is not the quantity in Eq. (1), its closeness to 26 does not constrain the phase (D-06). What stands is that pump detuning changes the signal by about an order of magnitude or more. A cavity-free reference on the same crystal would resolve this.

## 4. Minor and cosmetic points

- Q and finesse at 2.18 eV do not fit the mode spacing of Fig. 1c; 1.22 ± 0.05 appears for both k = 0 and integrated finesse (A-02).
- Misalignment as the cause of low pump Q is not quantified (A-04).
- No avoided crossing is visible or fitted in Fig. 1c (A-05).
- Ref. [6] reports polaritons to n = 6, not 7; n = 7 is in Ref. [7] (A-06).
- The 3 GPa clamped-crystal estimate is too large; about 0.8 GPa is a generous upper bound (A-08).
- S, P and D "up to n = 10": only 10D is shown (B-03, E-02).
- D-line broadening and the heating shift are not shown (B-04, B-06).
- "n = 5 not enhanced" follows from normalising at 5S (B-07).
- Only S states peak at n = 7 in Fig. 3d (C-03); αP falls below n⁻³ above n = 7 (C-04).
- 5S and 8S exceed one linewidth only for the squared pump lineshape of Fig. 2a, not the cavity transmission linewidth (D-04).
- The 20 µm coherence length is given without indices or calculation; no measured result depends on it (A-07).
- The optimised-device numbers assume identical lossless mirrors (E-01).
- The usefulness of the technique and the route to nonlinearities are prospects (E-03).
- The data DOI returned 404 (E-04).

## 6. References

Ref. [24] supports its uses. Ref. [6] supports polaritons but only to n = 6 (abstract read). Ref. [7] supports its use. Ref. [36] supports the pressure conversion (abstract). Ref. [44] and Ref. [32] could not be read.

## 7. Methods

Sound: NA-integrated finesse for a filled-aperture experiment, power stabilisation and a power series. Gaps: no fit tables or residuals, enhancement defined without a cavity-free reference, phase matching not quantified, data deposit not resolving.

## 8. What would settle the open questions

1. SHG intensity against harmonic detuning at Δp = 0 (smallest set for I-1; item 2 settles I-2).
2. Absolute SHG from the device and from a bare 25 µm piece of the same crystal at matched power.
3. The off-resonance data at 8 meV and I8S/I5S against Δp.
4. Refractive indices and phase calculation.
5. Fit tables, cavity linewidth fits and a resolving data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: doubly resonant cavity used for SHG | established |
| B-01: even-parity states in a cavity, first time | established |
| B-02: cavity measurements to n = 10 | established |
| C-01: strong pump-detuning dependence | established |
| C-02: pump-field enhancement dominates | established |
| D-01: additional enhancement from the SH cavity | not established |
| D-02: overall enhancement 21 ± 2 | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Doubly resonant microcavity used for SHG | 2 | Supported | none | High |
| A-02 | SH-cavity Q and finesse | 1 | Contradicted | Minor | Medium |
| A-03 | Pump-cavity Q | 1 | Supported | none | Medium |
| A-04 | Finesse limited by mirror misalignment | 1 | Partially Supported | Minor | Low |
| A-05 | Avoided crossings in Fig. 1c | 2 | Unsupported | Minor | Medium |
| A-06 | Polaritons observed to n = 7 in Ref. [6] | 1 | Contradicted | Minor | Medium |
| A-07 | Coherence length of 20 µm | 2 | Unsupported | Minor | Medium |
| A-08 | 3 GPa thermal-pressure estimate | 1 | Contradicted | Minor | Medium |
| A-09 | Blue shift from thermal strain | 1 | Supported | none | Medium |
| B-01 | Even-parity states seen in a cavity, first time | 2 | Supported | none | Medium |
| B-02 | Cavity measurements extended to n = 10 | 2 | Supported | none | Medium |
| B-03 | S, P and D up to n = 10; similar to bare crystal | 1 | Partially Supported | Minor | High |
| B-04 | D states 10–20% broader | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | Quadratic power dependence | 1 | Supported | none | High |
| B-06 | Red shift from 10 K heating | 1 | Cannot Evaluate | Minor | Medium |
| B-07 | n ≈ 9 enhanced, n ≈ 5 not | 1 | Partially Supported | Minor | High |
| C-01 | Strong pump-detuning dependence | 1 | Supported | none | High |
| C-02 | Dominant role is pump-field enhancement | 1 | Supported | none | Medium |
| C-03 | Maximum at n = 7 | 2 | Contradicted | Minor | High |
| C-04 | Linear absorption follows n⁻³ | 1 | Partially Supported | Minor | Medium |
| C-05 | n dependence reflects SHG, not the cavity | 2 | Supported | none | Medium |
| C-06 | Bare crystals do not always show this n dependence | 1 | Supported | none | High |
| D-01 | Additional enhancement from the SH cavity | 2 | Unsupported | Critical | Medium |
| D-02 | Enhancement factor 21 ± 2 | 2 | Partially Supported | Major | Medium |
| D-03 | I8S/I5S maximum of 40 | 2 | Unsupported | Major | Medium |
| D-04 | 5S and 8S separated by more than a linewidth | 1 | Partially Supported | Minor | Medium |
| D-05 | Theoretical values from Eq. (1) | 1 | Supported | none | High |
| D-06 | Phase condition partially satisfied | 2 | Unsupported | Major | Medium |
| D-07 | η measured against predicted | 1 | Supported | none | Medium |
| E-01 | Optimised-device prediction | 2 | Partially Supported | Minor | Medium |
| E-02 | S and D observed up to n = 10 | 1 | Partially Supported | Minor | High |
| E-03 | Cavity-enhanced SHG as a tool | 2 | Partially Supported | Minor | Medium |
| E-04 | Data openly available | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rogers et al. 2022 | full_text | confirmed |
| C-002 | Orfanakis et al. 2022 | abstract | confirmed |
| C-003 | Makhonin et al. 2024 | full_text | confirmed |
| C-004 | Reimann and Syassen 1989 | abstract | confirmed |
| C-005 | Rimmer et al. 2014 | full_text | confirmed |
| C-006 | Berger 1997 | metadata | unverified |
| C-007 | Morin, Chakrabarti et al. 2026 (arXiv:2601.05372) | abstract | corrected |

## Appendix C: Limits of this review

Refs. [32] and [44] and the full text of [6] were not read. No source for Cu2O refractive indices was opened. The paper's data deposit did not resolve. Ratios from Fig. 3c rest on its fitted curves, not raw points. The novelty check rests on two searches and two prior papers. The Airy estimates idealise the pump cavity as symmetric with effective ρ from the measured finesse.
