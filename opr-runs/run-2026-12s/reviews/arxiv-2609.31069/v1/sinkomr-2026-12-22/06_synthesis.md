# Review of "Plasmonic Modes in hybrid Josephson Junction Arrays"

| | |
|---|---|
| Paper | arXiv:2609.31069, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds coplanar-waveguide resonators whose centre conductor is a chain of planar Al/InAs Josephson junctions, reads the Josephson inductance from the resonance frequencies, and uses its out-of-plane field dependence to get the current-phase relation (CPR) and an effective transparency. The central results hold for device A: the field modulation is large and persists over about nine side lobes, and the CPR is clearly non-sinusoidal (the side-lobe heights, which were not fitted, are also far from sinusoidal). The weaker parts are what is built on the single fitted number: a narrow spread of channel transparencies is not shown, and the statements on vortex loss, gating and superinductor use have no loss or gate data. The channel count of about 123 needs an uncertainty and a cooldown label (minor). No finding is rated Critical.

**In plain language.** The authors made chains of many tiny superconducting junctions and listened to the microwave "notes" the chain rings at. How the note shifts in a magnetic field shows how current flows through each junction, and that part is convincing for one chip. Some further conclusions about the junctions' microscopic uniformity and the chip's usefulness for quantum circuits go further than the measurements.

## 2. What the paper establishes

- The array modes give access to the junction inductance, with a stated 20% uncertainty on its absolute value (B-01, B-05).
- Device A's resonance is tunable through many interference lobes to 8 mT, in field-cooled operation (B-07).
- The critical-current pattern stays sinc-shaped for any τ while the inductance pattern does not; the central-lobe inversion formula is correct (C-01, C-02, C-03). This review reproduced both.
- Device A's CPR is non-sinusoidal with an effective τ near 0.9-0.94, seen in two cooldowns (C-05, C-07, C-08).
- Mode coupling does not spoil f ∝ 1/√LJ (B-03); modes of both device-B arrays are seen (B-06).
- Good practice shown: warming above Tc before each field point, a second cooldown, and a stated offset-field uncertainty.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A single effective τ does not show a narrow transparency distribution (C-10)

The paper infers that most channel transparencies cluster around the average, and calls the transport highly homogeneous. In a review calculation, a CPR made of 70% channels at τ = 0.99 and 30% at τ = 0.5 is fitted by a single τ = 0.94 with a largest misfit of 0.022 in normalised frequency (field scale rescaled 5%; the fitted τ depends on the fit range, 0.88-0.97), and it gives nearly the same side lobes. The data as shown do not separate these. Ref. [57] argues for a narrow spread in its own array from its near-unity average, on another wafer and at small phase bias [C-001]. What stands: a high average effective transparency.

#### I-2: The vortex-loss claim has no loss measurement (A-04)

No quality factor or control resonator is reported. The paper argues from design that islands restrict vortex motion (Sec. I), but also says Qi is strongly suppressed at high field (Sec. II); the visibility of resonances, with deliberately strong coupling and warming above Tc at each field, measures neither. A plot of Qi against field beside a film resonator would settle it.

#### I-3: Tool and superinductor conclusions go beyond the data (E-01, E-06)

One device is analysed quantitatively; the second could not be fitted. No gate is measured, no loss is reported, and 1.1 kΩ is near ħ/(4e²) but far below h/(4e²). Al/InAs chains with about 5 kΩ and low quality factors are already reported [C-002]; the usual superinductance definition also requires low dissipation [C-004].

## 4. Minor and cosmetic points

- The channel number (C-11): ΔN = ħ²/(e²τLJ) gives 16 meV for 180 pH. LJ carries a stated 20%, the gap is taken from other devices (125-140 µeV in [C-003], [C-001]), and Fig. C.2a shows the zero-field frequency rising from about 2.37 to 2.85 GHz after 120 days in air. At fixed capacitances that means LJ ≈ 124 pH and N ≈ 187 in cooldown 2. Quote 123 as a cooldown-1 value with its uncertainty.
- Fig. 3g peaks at 0.05 on an unlabelled axis (read as µA, as in 3e) although LJ = 1.5 nH implies 0.22 µA (D-02, Contradicted). Please check the panel.
- Zero-field LJ is cooldown-specific and the figures are not labelled by cooldown; C0 is not given (B-04).
- Fitted field periods (about 0.77 and 1.0 mT) differ from Φ0/(a w) = 0.67 mT and are not quoted (C-04).
- The single-τ fit leaves smooth residuals and the unfitted side lobes sit above its τ ≈ 0.9 prediction; "remarkably well" is not quantified (C-06).
- Device B's "nearly sinusoidal" rests on an overlay by eye (D-01); the film-quality explanation is an assumption (D-03).
- The two-parameter coupling model is fitted to two points (B-02). App. A: "real part" should be imaginary part; CJ should be C0 in β and Eq. A2.
- The factor-100 inductance margin has no numbers (A-03); 0.1% fit accuracy is not shown (C-09); the Andreev test-bed statement is an outlook (E-03).
- Fig. 3c caption says "inverse squared" but plots 1/√LJ (inverse square root). N denotes both junctions and channels. τ ≈ 0.9385 carries more digits than the ±0.06 allows.
- Sec. VI speaks of "our high-transparency devices", while Sec. V describes device B as low-transparency.

## 6. References

[57] supports the method and the sinc result, and a high average τ; it does not establish a narrow distribution here (its own argument for one concerns its own array). [90] supports its listed use and also bears on novelty of the superinductor outlook. [56] gives 125 µeV for a similar device. [99], [86], [94], [79], [58], [78] were checked as records only. [102] is in preparation and was not available. No notice was reported for any record looked up.

## 7. Methods

Sound: the frequency-ratio method, the field-cycling protocol, the inversion formula, the second cooldown. Gaps: circuit parameters and B0 not reported; no residuals; cooldown difference not carried into LJ and N; no loss, gate or data-availability information.

## 8. What would settle the open questions

1. A table per device and cooldown of C0, CC, f0, B0, LJ, τ and N with uncertainties (C-11).
2. Fits of two-component or continuous τ distributions to the frequencies with error bars (I-1).
3. Qi against field for the array and a continuous-film control (I-2).
4. Gate sweeps, loss versus frequency, and a fit of a second good device (I-3).

There are no Critical findings, so no minimal set is marked.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: LJ from plasmon modes | established |
| B-07: broad field tunability | established |
| C-05: non-sinusoidal CPR (device A) | established |
| C-07: CPR and τ from the pattern | established |
| C-08: τ ≈ 0.93 ± 0.06 | established |
| E-01: robust general characterisation tool | established in part |
| E-02: high inductances for circuits | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device structure | 1 | Supported | none | High |
| A-02 | Linear dispersion regime | 1 | Supported | none | Medium |
| A-03 | Josephson inductance dominates | 1 | Partially Supported | Minor | Medium |
| A-04 | Vortex dissipation mitigated | 2 | Unsupported | Major | Medium |
| B-01 | LJ from plasmon modes | 1 | Supported | none | High |
| B-02 | Coupling shifts the mode spacing | 1 | Partially Supported | Minor | High |
| B-03 | Scaling survives strong coupling | 1 | Supported | none | High |
| B-04 | Zero-field inductance values | 2 | Partially Supported | Minor | Medium |
| B-05 | Relative shift free of the geometry error | 1 | Supported | none | High |
| B-06 | Modes of device B | 1 | Supported | none | High |
| B-07 | Tunability over a broad field range | 2 | Supported | none | High |
| C-01 | Critical-current pattern stays sinc | 1 | Supported | none | High |
| C-02 | Inductance pattern depends on transparency | 1 | Supported | none | High |
| C-03 | Central-lobe relation between LJ and CPR | 1 | Supported | none | High |
| C-04 | Effective length set by the lattice spacing | 1 | Partially Supported | Minor | Medium |
| C-05 | Non-sinusoidal CPR in device A | 2 | Supported | none | Medium |
| C-06 | Quality of the single-τ description | 2 | Partially Supported | Minor | Medium |
| C-07 | CPR and transparency from the pattern | 2 | Supported | none | Medium |
| C-08 | Effective transparency value | 2 | Supported | none | Medium |
| C-09 | Claimed fit accuracy | 2 | Unsupported | Minor | High |
| C-10 | Narrow distribution of channel transparencies | 2 | Unsupported | Major | Medium |
| C-11 | Number of channels | 2 | Partially Supported | Minor | High |
| D-01 | Low transparency of device B | 2 | Partially Supported | Minor | Medium |
| D-02 | Plotted CPR amplitude of device B | 1 | Contradicted | Minor | Medium |
| D-03 | Origin of low transparency | 2 | Unsupported | Minor | High |
| E-01 | General characterisation tool | 2 | Partially Supported | Major | Medium |
| E-02 | High inductance for circuits | 1 | Supported | none | High |
| E-03 | Test-bed for Andreev physics | 2 | Unsupported | Minor | Medium |
| E-04 | Total inductance and impedance | 2 | Supported | none | Medium |
| E-05 | Route to higher impedance | 1 | Supported | none | High |
| E-06 | Candidate for tunable superinductors | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Baumgartner et al., PRL 126, 037001 | full_text | confirmed |
| C-002 | Oh et al., APL 129, 014004 | full_text | confirmed |
| C-003 | Scherübl et al., PRResearch 7, 023173 | full_text | confirmed |
| C-004 | Masluk et al., PRL 109, 137002 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data or code; values from figures are read by eye from 600 dpi renders (typically ±0.02-0.03 in the units plotted).
- The four sources were read as arXiv versions, searched for the relevant passages, not as published versions.
- Refs. [101], [102] were not read; other references were checked as records at most.
- The distribution test is a model calculation on noiseless curves; it assumes the short-junction, zero-temperature CPR and ignores frequency noise; with error bars some distributions might be excluded.
- The cooldown-2 LJ and N assume unchanged C0 and coupling.
- The intake question was not asked (automated run).
