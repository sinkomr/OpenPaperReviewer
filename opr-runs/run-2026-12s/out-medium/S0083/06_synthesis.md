# Review of "Phonon-Bottleneck-Governed Ultrafast Hot-Carrier Super-Diffusion in Transition Metal Dichalcogenides"

| | |
|---|---|
| Paper | arXiv:2609.10500v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: medium (Phases 0-6); Phase 7 by a separate sub-agent on the same model, effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification: partial | |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: three outside sources were opened at the abstract level (C-001 to C-003); the records of four others were read (C-004, C-005, C-006, C-009) and two printed references could not be found (C-007, C-008). Statements resting on those are marked unverified.

## 1. Summary

The paper reports zero-bias photocurrent transients, sampled with an on-chip LT-GaAs gate, at metal/TMDC contacts (decay 48.5 ps for MoS2/Au and 14.2 ps for MoSe2/Ag), argues from position-independence and bias-independence that the response is hot-carrier super-diffusion, and argues from a three-thickness comparison with pump-probe data that a phonon bottleneck sets the speed. The recorded waveforms, the bias-independent fast component and the linear slow component are real observations of one device each. The reasons the conclusions do not follow are, most important first: the τph-ph values of Fig. 4c are undefined and rise with thickness while the kinetics of Fig. 4a decay faster with thickness, so the phonon-bottleneck link is not established (I-1); the "intrinsic" response is not separated from the readout circuit and photocurrent is also found with the pump on the Au (I-2); the data fit an ordinary photothermoelectric response (the paper's own label) and the cited super-diffusion sources could not be verified (I-3); and the Ohmic character of the contacts is asserted without I–V data (I-4).

**In plain language.** The authors measured how fast a tiny current dies away after a laser pulse hits the edge of a metal contact on a 2D semiconductor, and found tens of picoseconds. They say this reveals very fast "hot" electrons whose speed is set by how slowly lattice vibrations carry heat away. The measurement itself looks real, but the paper does not show that the circuit is not setting the speed, does not tell a heating effect apart from the exotic mechanism, and its key plot linking the optical and electrical timescales does not match its own raw optical data.

## 2. What the paper establishes

- A zero-bias photocurrent transient with a fast component (≈14–50 ps) was recorded at metal/TMDC edges with a picosecond-gated sampler (A-03 partly, B-01 in part).
- The fast component's amplitude and sign do not change over ±1 V in one MoS2/Au device (C-04, narrower form), and a separate slow component is linear and odd in bias, as drift photoconduction is (C-05, Supported).
- The decay constant does not depend on the spot position over ±6 µm (C-01, Supported), which rules out a decay set by the transit time from the spot to the contact over this range (C-02, narrower form).
- Methods done well: the choice of a picosecond-gated electrical readout; the two-component separation of the fast and slow parts by their bias dependence; positions scanned on both sides of the interface and reported.

## 3. Main problems

### 3.1 Critical

#### I-1: The phonon-bottleneck link and the "phonon engineering" paradigm are not established (E-02, E-03, F-01, E-04)

Fig. 4c plots τph-ph rising from ≈32 to ≈65 ps for 5, 13, 30 nm flakes, matching τPTE (≈29, 45, 70 ps). τph-ph is defined nowhere: the Methods say only that ΔR/R0 was fitted with a bi-exponential (p. 12). The kinetics actually shown in Fig. 4a decay faster for thicker flakes: ΔR/R0 at 100 ps is 0.37, 0.19, 0.05 (±0.03) and an exponential of ≈65 ps would leave ≈0.21 at 100 ps for the 30 nm flake. The cited "Fig. 4d" does not exist. Even if the match held, three points of one correlation cannot identify a rate-limiting step; thickness also changes recombination, heat spreading and annihilation, and ΔR/R0 at the A-exciton does not isolate optical-phonon decay. The MoSe2 comparison (E-04) is one device with a different metal, with no pump-probe or phonon data and a source [28] that could not be found. "Phonon engineering" (F-01) would need a phonon property varied independently. What would resolve it: the fit table and definition of τph-ph per thickness, several devices per thickness, and a phonon-specific control (temperature, strain, alloy).

### 3.2 Major

#### I-2: The response is not shown to be the intrinsic device response (A-01, B-02, C-02)

No instrument response, reference excitation or line de-embedding is given. The decay constant is the same with the pump on Au as on MoS2 (Fig. 2c inset) and photocurrent of ≈100–200 pA is found with the pump on the Au (Fig. 2d, negative positions), which a TMDC-carrier mechanism does not explain and a thermal or circuit time constant does. The bandwidths (B-02) are half-amplitude points of the FFT of noisy waveforms; the bandwidth ratio (1.7) is not the lifetime ratio (3.4), and the 7.5 GHz of 14.2 ps is 1.5–2.6 times below a single-exponential value (11.2 GHz at 0.707, 19.4 GHz at 0.5). Resolution: a reference-source response, deconvolution kernel, metal-only illumination control.

#### I-3: Super-diffusion is not distinguished from a photothermoelectric response, and its sources are unverified (D-01, D-03, E-05, C-04)

Bias-independent amplitude and sign (Fig. 3e; the paper labels the component "PTE") and the Au-side signal fit a temperature-gradient-driven current; no carrier energy, transport length or diffusion coefficient is measured. The lifetime vs bias, claimed in the text, is not plotted (Fig. 3e caption says response time, panel shows current), and panels 3c/3e and 3a/3f differ by ≈25 pA and ≈55 pA. Reference [14] could not be found and [21] is misattributed (C-004, C-007), so D_hot ≫ D_cold has no verified source. A hot-phonon bottleneck would sustain a thermalized electron temperature, not non-thermal carriers (E-05). The pump excitation density (estimated 1e14–1e15 cm⁻² per pulse; Topic 6) and no power dependence leave carrier-carrier effects open. Resolution: arrival time vs distance, fluence and gate dependences.

#### I-4: Ohmic, field-free contacts are asserted, not shown (A-02, B-04, D-02)

No I–V or barrier data are shown for any device. The cited [20] describes disorder and Fermi-level pinning as the usual outcome at typical interfaces, in contrast with the statement that evaporation ensures defect-minimal interfaces (C-003). The Schottky comparison is a different material (WSe2) whose fabrication is not described. Bias independence excludes externally biased drift, not built-in-field drift at zero bias. Resolution: I–V data and same-material contact comparison.

#### I-5: No device figure of merit supports the "blueprint" (F-02)

No responsivity, quantum efficiency or noise is reported; the sampled current of ≈0.2 nA at 1 mW implies a responsivity of order 1e-7 A/W (my estimate), and the paper does not discuss the efficiency cost that fast, short-lifetime response may carry (the short lifetimes of [C-001] suggest this; reviewer's inference).

## 4. Minor and cosmetic points

- B-01: no uncertainties on 48.5 and 14.2 ps; 48.5 ps is not reproduced by eye from Fig. 1b (readings imply ≈70–85 ps for a single exponential from t = 0); 44.6 ps in Fig. 2c vs 48.5 ps in Fig. 1b.
- B-03: ≈10% baseline remains at 150–350 ps in Fig. 2b.
- C-03: the peak current in Fig. 2d is not exponential, and the Au-side signal is not mentioned.
- A-03, A-04, D-04, F-03: gate resolution not demonstrated; [7] reports 3 ps; "completely circumvents" overstated; [15] is itself an electrical time-domain measurement.
- E-01: the cited "Fig. 4a" is not a phonon dispersion; the 1.0 THz gap is unchecked.
- Text cites ±4 µm but Fig. 2 spans ±6 µm; [19] and [20] are cited for an on-chip sampling platform they do not describe; [21], [22], [24], [25] titles differ from their records.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

[7] reports 3 ps response, contrary to its use (C-001, "Does not support"). [15] is an electrical time-domain measurement (C-002, "Supports in part"). [20] does not support the platform or the contact statement (C-003, "Does not support"). [21] could not be matched to a record with the printed title (C-004); [14] and [28] were not found (C-007, C-008); not read: [5], [6], [23]–[27].

## 7. Methods

Eight topics were assessed (05_methods.md): the sampling approach is sound in principle, but the instrument response, contacts, fits and bandwidth convention, pump-probe assignment, excitation density, replication and data availability have gaps.

## 8. What would settle the open questions

1. (Resolves I-1) Fit table and definition of τph-ph for each thickness, several devices per thickness, and a phonon-sensitive control.
2. (Resolves I-2) The sampler response to a reference photocurrent source, the deconvolution kernel and the FFT noise floor with a stated amplitude level; a metal-only illumination control.
3. (Resolves I-3) Peak arrival time vs distance, fluence dependence and the fitted lifetime vs bias with uncertainties.
4. (Resolves I-4) I–V and barrier data for all devices and a same-material Schottky comparison.
5. Several devices per condition, and raw data in a repository.

The smallest set that would resolve the Critical finding is item 1.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: eliminate parasitic delays, capture intrinsic response | established in part |
| B-02: intrinsic 3-dB bandwidths 4.4 and 7.5 GHz | established in part |
| C-04: fast component bias immune | established in part |
| D-01: hot-carrier super-diffusion is the operative mechanism | established in part |
| D-02: drift-limited transport ruled out | established in part |
| E-02: τextraction tracks τph-ph | not established |
| E-03: phonon bottleneck is rate-limiting | not established |
| F-01: phonon engineering established as a paradigm | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | we eliminate external parasitic delays and directly capture the intrin… | 2 | Partially Supported | Major | Medium |
| A-02 | The thermally evaporated contacts ensure intimate metal-semiconductor … | 2 | Unsupported | Major | Medium |
| A-03 | defect-assisted non-equilibrium carrier lifetime of <2 ps enables sub-… | 1 | Partially Supported | Minor | Medium |
| A-04 | limit the response times of typical TMDC photodetectors to the microse… | 1 | Partially Supported | Minor | Medium |
| B-01 | The devices achieve ultrafast relaxation lifetimes of 48.5 ps in MoS2/… | 1 | Partially Supported | Minor | Medium |
| B-02 | translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respe… | 2 | Partially Supported | Major | Medium |
| B-03 | the Ohmic devices exhibit clean single-exponential decay profiles free… | 1 | Partially Supported | Minor | Medium |
| B-04 | The absence of a Schottky barrier directly verifies that the ultrafast… | 2 | Unsupported | Major | Medium |
| C-01 | the extracted relaxation lifetime remains virtually constant at ~44.6 … | 1 | Supported | none | Medium |
| C-02 | this spatial invariance of the relaxation lifetime demonstrates that c… | 2 | Partially Supported | Major | Medium |
| C-03 | the peak photocurrent decreases exponentially as the excitation beam m… | 1 | Partially Supported | Minor | Medium |
| C-04 | the fast component exhibits complete bias immunity: its polarity, ampl… | 2 | Partially Supported | Major | Medium |
| C-05 | The slow component scales linearly with the applied bias and reverses … | 1 | Supported | none | Medium |
| D-01 | identifying hot-carrier super-diffusion driven by an interfacial elect… | 3 | Partially Supported | Major | Medium |
| D-02 | ruling out conventional drift-limited transport | 2 | Partially Supported | Major | Medium |
| D-03 | these hot carriers possess a diffusion coefficient order of magnitude … | 2 | Unsupported | Major | Low |
| D-04 | The realization of a multi-GHz photoresponse at zero bias demonstrates… | 2 | Partially Supported | Minor | Medium |
| E-01 | opens an acoustic-optical phonon bandgap of ~1.0 THz in the phonon dis… | 1 | Cannot Evaluate | Minor | Low |
| E-02 | the macroscopic electrical extraction lifetime (τextraction) quantitat… | 3 | Unsupported | Critical | Medium |
| E-03 | the dissipation rate of the hot-phonon bottleneck constitutes the rate… | 3 | Unsupported | Critical | Medium |
| E-04 | the hot-carrier extraction lifetime in the MoSe2/Ag device is compress… | 2 | Unsupported | Major | Medium |
| E-05 | acting as an internal microscopic energy reservoir that sustains hot-c… | 2 | Unsupported | Major | Medium |
| F-01 | Our findings establish phonon engineering as a viable paradigm to tail… | 3 | Unsupported | Critical | High |
| F-02 | offering a blueprint for zero-bias, ultrafast, self-powered devices | 2 | Unsupported | Major | Medium |
| F-03 | have remained elusive due to the lack of direct time-domain experiment… | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., Nat. Commun. 6, 8831 (2015) | abstract | confirmed |
| C-002 | Massicotte et al., Nat. Nanotechnol. 11, 42 (2016) | abstract | confirmed |
| C-003 | Liu et al., Nature 557, 696 (2018) | abstract | confirmed |
| C-004 | Sung et al., Nat. Phys. 16, 171 (2020) (record for ref. [21]) | metadata | unverified |
| C-005 | Nie et al., ACS Nano 8, 10931 (2014) (record for ref. [25]) | metadata | unverified |
| C-006 | Tielrooij et al., Nat. Nanotechnol. 10, 437 (2015) (record for ref. [22]) | metadata | unverified |
| C-007 | Block et al., ref. [14] as printed | none | unverified |
| C-008 | Wang et al., ref. [28] as printed | none | unverified |
| C-009 | Ridley, Semicond. Sci. Technol. 4, 1142 (1989) (record for ref. [24]) | metadata | unverified |

## Appendix C: Limits of this review

No supplementary material exists. Of the paper's 30 references only [7], [15] and [20] were opened (abstracts), and the abstract level cannot show every detail of what they report. References [5], [6], [14], [21], [23]–[28] were not read; [14] and [28] were not found, so statements that rest on them are unverified and no Critical verdict rests on them. Values from plots are read to the uncertainties given in 00_extraction.md. The excitation-density and diffusion-coefficient estimates are order-of-magnitude estimates under stated assumptions. The reading of Fig. 4a vs Fig. 4c depends on the unstated definition of τph-ph.
