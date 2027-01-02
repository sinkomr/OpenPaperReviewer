# Review of "Cyclotron mass-selective de Haas–van Alphen measurements using temperature modulation"

| | |
|---|---|
| Paper | arXiv:2606.12514v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a compact temperature-modulated dHvA insert and measures MoSi2, where many harmonics of one light orbit serve as stand-ins for heavier masses. The instrument works and the temperature maxima move to lower T for higher harmonics. The quantitative case for mass selectivity is weaker than stated: at high field the curves for the highest harmonics do not follow the paper's derivative formula and can be produced by the Fourier filtering; the 5th and 10th harmonics agree with each other but not with 5 and 10 times the fitted fundamental mass; and the isolation of heavy orbits hidden under light ones is shown only in a simulation without damping or noise.

**In plain language.** The idea is to wiggle a crystal's temperature so that "heavy" and "light" electrons respond at different temperatures. The apparatus does respond in the expected direction. The paper has not yet shown that it can dig a weak heavy signal out from under a strong light one in a real experiment, and some of its curves are probably shaped by the data processing.

## 2. What the paper establishes

- A small TM-dHvA setup gives a clean demodulated signal with negligible background in MoSi2 (B-01), with fundamentals at 723 and 819 T that agree with published dHvA (B-03).
- Changing the field window or temperature changes the relative weight of the harmonics (C-01, C-02), and the temperature maxima are ordered: about 3.5 K, 1.1 K and 0.5 K for the 1st, 5th and 10th harmonics (D-06). This supports choosing a temperature to favour one damping scale.
- The underlying LK statement that conventional spectra tend to favour light masses is sound (A-01).

## 3. Main problems

### 3.1 Critical

None: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Field dependence is not explained by ∂R_T/∂T alone (C-03, C-04)

The paper says the other factors rise with B, so any non-monotonic field dependence comes from ∂R_T/∂T. The amplitude then cannot fall faster than |∂R_T/∂T|. For p = 7–13 it does: from its peak to 15 T, Fig. 4(e) keeps 0.31–0.71, where the derivative alone keeps at least 0.72–0.98, even for the lightest mass the data suggest (0.25 m_e per harmonic). With the paper's mass (p × 0.362 m_e, 690 mK), the maxima for p = 10, 12, 13 also lie below the derivative-only peaks (14.7, 17.6, 19.0 T; observed 12.5, 12.8, 13.3 T). Cutting one FFT peak and transforming it back smooths the envelope near the 15 T end of the record; a calculation made for this review reproduces maxima of this kind from envelopes that only rise. The field selection that remains is broad. A model passed through the same processing would settle it.

![Measured high-harmonic envelopes compared with the derivative factor](figures/field_dependence.png)

*The data (solid) turn over where |∂R_T/∂T| for the paper's α1 mass (dashed, damping omitted) is still rising. Redrawn from vector data of Fig. 4(e) of Hollricher et al., arXiv:2606.12514v1; calculated curves added.*

#### I-2: The harmonic "mass comb" does not match the reported mass (D-05)

Fitted at 12 T, the 5th and 10th harmonic curves of Fig. 4(f) give 1.24 and 2.51 m_e. Both are about 0.25 m_e per harmonic, so these two form a linear comb, but not the comb built on 0.362 m_e. The filtering changes such fits by only a few per cent. The α1 fit itself varies from 0.34 to 0.39 m_e with fit range, beyond the quoted ±0.009 (D-03), and published α1 masses are 0.29 m_e [C-001] and 0.25 m_e [C-002], so the fault may lie in the fit of the fundamental. Magnetic interaction, reported in MoSi2 [C-002], is not discussed (B-05); a calculation for this review indicates that it alone would not give the same mass per harmonic at p = 5 and 10.

![Temperature curves compared with LK derivative fits](figures/temperature_dependence.png)

*Compare the dashed curve (p times the paper's α1 mass) with the points for p = 5 and 10. Redrawn from vector data of Fig. 4(f) of Hollricher et al., arXiv:2606.12514v1; calculated curves added.*

#### I-3: Isolation of hidden heavy orbits and a sensitivity gain are not demonstrated (A-03, E-01, E-04)

No overlapping pair is measured and no conventional dHvA measurement is shown. The simulation has no Dingle damping or noise; with equal Dingle temperature above about 0.38 K, the light orbit in its own example still dominates as T → 0 at 12 T. The unbounded growth of ∂R_T/∂T does not give a signal gain, because ΔT must stay well below T; at 690 mK and ΔT = 16 mK at most about 1.5 % of the oscillation is modulated. A side-by-side measurement on a crystal with a known overlapping heavy orbit would resolve this.

## 4. Minor and cosmetic points

- A-02: heavy contributions also vanish as T → 0.
- A-04: high-field selection is stated without Dingle damping.
- B-02: absence of eddy heating holds for AC fields; the field is still swept.
- B-04: α2 p = 13 is not marked.
- B-05: the origin of the harmonics is asserted, without a test of magnetic interaction.
- B-06: whether β was seen before could not be checked; a later paper suggests it may have been [C-002].
- D-01: at 4.05 K the second harmonics exceed the fundamentals.
- D-02: "≈ 20 %" is reached only near 0.5 K, not throughout "below 1 K".
- D-03: the α1 mass uncertainty understates the fit-range dependence, and published values are not compared.
- D-04: no data for the α2 and β masses.
- E-02: "fully independent" of phase is too strong.
- E-03: observability below the noise floor is an argument, with no noise levels (the paper words it "may").
- E-05: the harmonics span about 0.36–4.7 m_e, not up to 4 m_e.
- E-06: magnetocaloric work already used the derivative form to weigh a newly found heavy orbit [C-003].
- The Fig. 4 caption cites a "Fig. 3(a)" that has no panel letter; Fig. 3's legend reads "Polynominal".

## 6. References

The MoSi2 dHvA [C-001] and SdH [C-002] papers support the frequencies; their masses are lower than the paper's. The magnetocaloric [C-003] and thermopower [C-004] papers show the derivative dependence, and the first also a heavy-orbit use. The 1987 dHvA paper [C-005] and the 1965 temperature-modulation paper [C-006] could not be read.

## 7. Methods

The instrument and raw signal are sound. Gaps: thermometry and ΔT against field and temperature; untested FFT filtering; masses without shown fits; no conventional-dHvA or magnetic-interaction check; idealized simulations; data only on request.

## 8. What would settle the open questions

Smallest set for the Major issues (there are no Critical ones): items 1–3.

1. Pass a calculated LK signal with Dingle damping through the authors' filtering and overlay Fig. 4(e,f).
2. Fit every harmonic's temperature curve, plot m* against p, and search for combination frequencies.
3. Measure conventional and TM dHvA on one crystal with a known overlapping heavy orbit, with noise levels.
4. Report T0, ΔT and phase against B and T.
5. Deposit raw sweeps and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: negligible background | established |
| C-03: field non-monotonicity due to ∂R_T/∂T | established in part |
| C-04: field window selects mass ranges | established in part |
| D-05: harmonics have masses p m* | established in part |
| D-06: temperature selects mass ranges | established |
| E-01: reliably isolates hidden heavy orbits | established in part |
| E-04: isolation not possible conventionally | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Light masses dominate conventional spectra | 1 | Supported | none | High |
| A-02 | Low T: light vanish, heavy maximized | 1 | Partially Supported | Minor | High |
| A-03 | Unbounded derivative gives signal gain | 2 | Partially Supported | Major | High |
| A-04 | High field selects heavy masses (model) | 1 | Partially Supported | Minor | High |
| B-01 | Background negligible | 1 | Supported | none | High |
| B-02 | No eddy-current heating | 1 | Partially Supported | Minor | Medium |
| B-03 | Fundamental frequencies 723, 819 T | 1 | Supported | none | High |
| B-04 | Harmonics to p = 13 | 1 | Partially Supported | Cosmetic | Medium |
| B-05 | Harmonics from flat section and Zeeman splitting | 2 | Unsupported | Minor | Medium |
| B-06 | β not seen before | 2 | Cannot Evaluate | Minor | Low |
| C-01 | High-field window favours harmonics | 1 | Supported | none | High |
| C-02 | Peaks shift to higher B with p | 1 | Supported | none | High |
| C-03 | Field non-monotonicity from ∂R_T/∂T | 2 | Partially Supported | Major | High |
| C-04 | Field window selects masses | 2 | Partially Supported | Major | High |
| D-01 | Fundamentals at 4.05 K | 1 | Partially Supported | Minor | High |
| D-02 | 1× falls to 20 % below 1 K | 1 | Partially Supported | Minor | High |
| D-03 | α1 mass 0.362 m_e | 2 | Partially Supported | Minor | Medium |
| D-04 | α2 and β masses | 2 | Unsupported | Minor | High |
| D-05 | Harmonics have mass p m* | 2 | Partially Supported | Major | Medium |
| D-06 | Temperature selects masses | 2 | Supported | none | High |
| E-01 | Isolates hidden heavy orbits | 2 | Partially Supported | Major | High |
| E-02 | Independent of phase | 2 | Partially Supported | Minor | High |
| E-03 | Heavy signals below noise floor observable | 2 | Unsupported | Minor | Medium |
| E-04 | Isolation beyond conventional dHvA | 2 | Partially Supported | Major | High |
| E-05 | Range 0.3–4 m_e | 1 | Contradicted | Minor | High |
| E-06 | Mass selectivity not studied before | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Matin et al., PRB 97, 205130 (2018) | full_text | confirmed |
| C-002 | Pavlosiuk et al., PRB 105, 075141 (2022) | full_text | confirmed |
| C-003 | Mercure et al., PRB 81, 235103 (2010) | full_text | confirmed |
| C-004 | Palacio Morales et al., PRB 93, 155120 (2016) | full_text | confirmed |
| C-005 | van Ruitenbeek et al., PRB 35, 7936 (1987) | metadata | unverified |
| C-006 | Oder and Maxwell, Phys. Lett. 19, 108 (1965) | metadata | unverified |

## Appendix C: Limits of this review

- [C-005] and [C-006] were not read. C-001 to C-004 were read as arXiv versions, not the published ones.
- Raw data and analysis code were not available; figure values come from the PDF vector paths.
- The filtering calculation assumes rectangular cuts of ±10 to ±40 T, a single frequency, a √B prefactor and uniform sampling in 1/B. It shows that processing can produce the high-field fall, not that it did.
- The mass fits assume B = 12 T, unweighted least squares and one free amplitude.
- Shoenberg's book and the Lifshitz–Kosevich paper were not opened.
