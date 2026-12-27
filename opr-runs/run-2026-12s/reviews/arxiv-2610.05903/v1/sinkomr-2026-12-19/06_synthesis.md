# Review of "Giant nonlinearity of kinetic inductance in superconducting hybrid strip"

| | |
|---|---|
| Paper | arXiv:2610.05903, version v1 (5 Oct 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0 to 6); Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a large, sharply peaked current dependence of the kinetic inductance of NbN(40 nm)/Al(30 nm) strips, measured by lock-in impedance below 1 MHz, with Lk,sq rising from ≈ 2 pH to ≈ 107 pH (about 50-fold) near 1.7 mA at 3 K in the main strip, and a similar order of magnitude in a second strip. That measurement holds, and the ordinary-superconductor comparison (tens of percent) is supported by the sources read. The peak, the temperature evolution of its position and height, and the position and shape of the plateau in the derived I(q) agree with the Usadel model the authors cite, qualitatively for the evolution and, on recomputation, closely for the plateau position; the paper itself states that its "confirmation" is qualitative where the model's T* (the observed ≈ 3 K is 28% below it), the second maximum of I(q) and the two-valued branch are not reproduced (C-03, Minor). What does not hold as written is the abstract's statement of the mechanism as established: the position of I* relative to the depairing current is a model value that the experiment never reaches, the model inputs NN/NS, TcN and the barrier are unmeasured and untested for sensitivity, no vortex-related alternative is tested, and the applications named in the abstract rest on no device-level measurement. The single most important reason is that the mechanism and the application claims go beyond what a single-device, below-1-MHz measurement can establish.

**In plain language.** The authors made a thin sandwich of two metals and show that its inductance changes about fifty times when a current close to, but below, the current at which it stops superconducting is applied, far more than in ordinary superconducting films. The size of the effect is believable and fits the shape of a theory proposed earlier by one of the authors, although the temperature at which it occurs differs from the theory by about 30% and other possible causes were not ruled out by measurement; the idea that this could make better detectors or amplifiers is not tested.

## 2. What the paper establishes

- A large inductance peak. B-01, B-02, B-03, B-04 and B-06 stand: in the strip Smed (w = 1.6 µm) the measured inductance rises from ≈ 3 nH to ≈ 36 nH, Lk,sq from ≈ 2 to ≈ 107 pH, with a near-linear rise (threefold from 30 to 90 pH over 0.040 mA) and a near-linear fall, and a peak position that moves from 1.43 mA at 3.8 K to 2.04 mA at 2.3 K; the peak shrinks below 3 K and disappears by 2.1 K. A second strip (Swide) gives a ratio of 33 to 44 and a third (Snarr) a smaller change in total L (E-02, D-03).
- The 50-fold figure survives the uncertainty the paper does not propagate (Lg and baseline); the ratio is at least about 30 for any reading of Lg and the baseline within their stated uncertainties, 49 to 57 by the paper's two-technique route, and the total inductance changes about 12-fold without any Lg subtraction. It is cross-checked by independent numbers (Table I and Fig. 4 give Lk,sq(3 K) ≈ 2.0 pH; the estimated Pearl length and the dirty-limit estimate agree in order of magnitude).
- Relative to the references opened (10% and 70% in earlier NbN and NbN/Mo work, 28 to 31% in NbN and WSi nanowires), the change is larger by about two orders of magnitude (E-02, partly E-01).
- The calculated q(I) from the data is arithmetically consistent: recomputed qξc = 0.22 against 0.22 (C-08), and the model's units and ratios check (ξc = 6.18 nm; DN/DS = 83 from 50/0.6; thicknesses 39 and 30 nm).
- The derived I(q) at 3 K, normalised to the peak current, follows the model curve at T* closely (I/I* = 0.96, 1.00, 1.08 at qξc = 0.06, 0.12, 0.20 against 0.89, 1.00, 1.075), with the flat point at qξc ≈ 0.12 in both; the paper's statement that 0.06 is "close to" 0.08 holds (C-04), and the qualitative evolution of the peak with temperature holds (C-05). This is a re-plot of the same data, but its q scale is not fitted to the plateau.
- Thermometry sensitivity: the steep Lk,sq(T) slope at fixed bias (≈ −0.5 pH/mK, twofold per 0.1 K) is shown (E-04), and the 2 mK figure is arithmetically right for lock-in noise alone (E-05).
- The measurement method is cross-checked by an independent technique for Lk(T): the two-coil and impedance curves agree within scatter (Fig. 4).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mechanism is stated as established, but the cause rests on a model with unmeasured inputs and untested alternatives (C-01)

What is wrong. The abstract says the effect "is connected with the proximity-induced superconductivity in the Al layer" and with a plateau in I(q) "well below the depairing current". What the paper shows is a measured peak in Lk(I) at 0.83 to 0.96 of Ic, a temperature evolution like the model's (Fig. 1b against Fig. 2a), and a derived I(q) whose plateau position and shape match the model at T* (recomputed: flat point at qξc ≈ 0.12 in both; I/I* within 7% over qξc = 0.06 to 0.22), and an Ic upturn below 2 K. That is good evidence for a plateau of this kind. It does not establish the abstract's sentence as written, for four reasons. (a) "Well below the depairing current" is a model value (I* ≈ 0.28 against ≈ 0.60 Idep,S at the second maximum): the experiment never reaches the depairing point (qmax ξc = 0.22 against 0.7 to 0.8), which the paper states on p. 3 and ascribes to edge defects. (b) The model's T* (4.15 to 4.2 K) is not reproduced: the observed ≈ 3 K is 28% below it, as stated on p. 2; the cited theory says a finite barrier or a thicker N layer lowers T*, the direction of the offset, but the paper assumes zero barrier and takes NN/NS and TcN without a measurement, and gives no sensitivity. (c) The main alternative, vortex entry or an edge-limited response close to Ic (the peak is only 4 to 17% below Ic, and the paper itself invokes vortex entry at q < qc), is not tested by Zre(I), sweep hysteresis or amplitude dependence at the peak. (d) There is no same-run single-layer NbN strip, which is a note and not a ground for the verdict, since single-layer NbN gives only 10 to 28% in the sources read. The paper's own explanations for the shortfalls (edge defects, width variation) are not tested (C-06, C-07). The related sentence "In our work we confirm this theoretical prediction experimentally" (C-03) is rated Minor: the discrepancies are stated next to it and in the Conclusion. Evidence: Fig. 1, Fig. 2, pp. 2 to 3; [C-001], [C-002], [C-003]. What would resolve it: the model I*(T) and peak positions with the sensitivity to barrier, NN/NS and TcN overlaid on Fig. 2a, Zre(I) with up/down sweeps and amplitude dependence at the peak, and ideally a same-run single-layer NbN strip.

#### I-2: Applications are named without any device-level measurement (E-06)

What is wrong. The Abstract and Conclusion say the results "open a new route" for detectors, calorimeters, parametric amplifiers and magnetometers. All data are below 1 MHz on three strips, with the large effect confined to about 0.23 K (full width at half maximum) in temperature (Fig. 3b) and about 0.10 mA in current (Fig. 3a) around a working point at 3 K that sits 4 to 17% below the switching current. No noise, loss, quality factor or response to heat or radiation is measured; the 2 mK figure counts lock-in noise only (E-05); the cited theory says that the gapless regime makes Q small compared with ordinary resonators, with a broadening that "could be compensated by extremely large change of Lk" (E-08), the factor-100 amplifier length reduction is not derived (E-07), and calorimeter or detector function is not tested (E-10). The narrower statement the evidence supports is that the large low-frequency tunability is a necessary ingredient worth testing. Evidence: Figs. 3a, 3b, pp. 3 to 4; [C-001]. What would resolve it: a resonator including the strip measured at GHz at the working point (Q, frequency shift versus T and I, noise), or a response to a known heat pulse.

## 4. Minor and cosmetic points

- A-03: Lg uncertainty ±0.1 nH (text) against ±0.2 nH (Table I); no fit uncertainty; the 50-fold uncertainty (±0.2 pH on Lk(0)) omits it.
- A-04: amplitude independence of Zim is asserted, not shown, and the peak FWHM (≈ 99 µA) is of the same order as the peak-to-peak ac excitation (60 µA); Zre(I) is not shown. The finite amplitude lowers and widens the measured peak, so it does not inflate the 50-fold figure.
- B-05: peaked Lk(I) was already discussed and reported ([C-001]: Fig. 4(d) and a MoN/Cu experiment), so the novelty statement is narrower than written.
- B-07: the Ic upturn is called a "fingerprint"; uniqueness is not shown and the cited prediction [21] could not be read; Swide's upturn is gradual.
- C-03: the "confirmation" is qualitative; T*, qmax and the two-valued branch are not reproduced, and the paper states this beside the claim (p. 2 to 3) and in its Conclusion.
- C-06, C-07: edge-defect and width-variation explanations are untested (the SEM images are not shown); the scale of the width effect is plausible (6% against a 5.8% FWHM).
- D-01, D-02: I* ∝ w holds within ±7% but Ic scales the same way; T* differs by 0.2 to 0.3 K between strips, not within 0.1 K.
- E-01: "record-breaking" holds against the sources read; a universal record is not shown.
- E-03: I* is 0.87 Ic (Smed), 0.96 (Swide), 0.82 (Snarr), not "well below"; the paper links this to edge quality.
- E-09: a large resistivity ratio is necessary, but the cited theory also needs DN/DS ≳ 20, a minimum dS and finite-barrier shifts of T*.
- Table I gives Tc = 9.5 K while the Fig. 2a inset has Ic → 0 near 8.8 K; the Ic criterion and the thermometer are not described. The text has a typo ("about of 40"); the figure x-axes of Fig. 5 start at 2 mA, so the zero-current baseline is not shown. No data or code availability statement is given.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Deep-dives were done for [20], [18], [12] and [14], all read; [20] supports the plateau and divergence but not "the only necessary condition" and not a large Q (it expects a small Q compared with ordinary resonators, a broadening that "could be compensated by extremely large change of Lk"); [18] and [12] support the "tens of percent" baseline; [14] is used only to define the small-signal quantity. [19] (NbN/Al bilayers) and [21] (the prediction of the Ic upturn) could not be opened and are unverified; no negative verdict rests on either. References [1] to [11], [13], [15] to [17], [22] to [32] were not read; records for [1], [3], [6], [12], [14], [18], [20], [31] were checked and match (the [1] mismatch is a name-splitting artefact of the registry).

## 7. Methods

Sound: the Lk(T) of strips and film agree within scatter (Fig. 4); numbers derived from the paper's quantities (Λ, qξc, ratios, the lock-in noise) recompute; the model is described in enough detail. Gaps: the small-signal condition and Zre near the peak; the Lg uncertainty; a single-device main result without a control; unmeasured model inputs; undocumented thermometry and bias circuit; no data statement (05_methods.md).

## 8. What would settle the open questions

Smallest set for I-1: (1) the Usadel I*(T) and peak amplitude overlaid on Fig. 2a with sensitivity to barrier, NN/NS and TcN; (2) Zre(I), up/down sweeps and amplitude dependence at the peak bias; (3) optionally, a single-layer NbN strip from the same run. Then: (4) the fit uncertainty of Lg; (5) a second fabrication run; (6) a GHz resonator with the strip at the working point (for I-2).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: "we observe a 50-fold change in Lk" | established |
| C-01: mechanism, plateau in I(q) well below the depairing current | established in part |
| E-02: ordinary superconductors vary by at most tens of percent | established |
| E-06: "open a new route" for detectors, amplifiers, magnetometers | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Layer thicknesses by XRR | 1 | Supported | none | Medium |
| A-02 | Resistivities and ratio 50 | 1 | Supported | none | Medium |
| A-03 | Geometric inductance Lg from two-coil and impedance comparison | 1 | Partially Supported | Minor | Medium |
| A-04 | Zim proportional to f and independent of excitation amplitude | 1 | Unsupported | Minor | Medium |
| B-01 | 50-fold change in Lk | 3 | Supported | none | Medium |
| B-02 | Evolution of the peak with temperature | 2 | Supported | none | High |
| B-03 | Threefold change from 30 to 90 pH in a small current range | 1 | Supported | none | High |
| B-04 | Falling branch of Lk,sq(I) | 1 | Supported | none | High |
| B-05 | Novelty of the Lk,sq(I) shape | 2 | Partially Supported | Minor | Medium |
| B-06 | Sharp rise of Ic below 2 K | 1 | Supported | none | High |
| B-07 | Ic upturn as a "fingerprint" of two maxima in I(q) | 2 | Partially Supported | Minor | Low |
| C-01 | Mechanism: proximity-induced plateau in I(q), well below the depairing current | 2 | Partially Supported | Major | Medium |
| C-02 | Lk diverges at the plateau | 2 | Supported | none | High |
| C-03 | "we confirm this theoretical prediction experimentally" | 2 | Partially Supported | Minor | Medium |
| C-04 | Plateau at qξc = 0.06 versus predicted 0.08 | 2 | Supported | none | Medium |
| C-05 | Qualitative following of the Usadel model above T* | 2 | Supported | none | Medium |
| C-06 | Edge defects explain the reduced qmax | 2 | Unsupported | Minor | Medium |
| C-07 | Width variation may smear the peak | 1 | Partially Supported | Minor | Medium |
| C-08 | I(q) calculated from Lk(I) | 1 | Supported | none | Medium |
| D-01 | I* scales linearly with strip width, as expected from theory | 2 | Partially Supported | Minor | Medium |
| D-02 | T* varies within 0.1 K between widths | 1 | Partially Supported | Minor | Medium |
| D-03 | Swide maximum change about 40 | 1 | Supported | none | Medium |
| E-01 | "record-breaking" | 2 | Partially Supported | Minor | Medium |
| E-02 | Ordinary superconductors vary by at most tens of percent | 1 | Supported | none | Medium |
| E-03 | I* is "well below the critical current" | 2 | Partially Supported | Minor | High |
| E-04 | Twofold decrease for 0.1 K | 1 | Supported | none | High |
| E-05 | A 2 mK temperature resolution | 2 | Partially Supported | Minor | Medium |
| E-06 | New route to detectors, calorimeters, parametric amplifiers, magnetometers | 2 | Partially Supported | Major | Medium |
| E-07 | Shorter parametric amplifier by two orders of magnitude | 2 | Unsupported | Minor | Medium |
| E-08 | Resonator Q plausibly reasonably large | 2 | Unsupported | Minor | Medium |
| E-09 | The only necessary condition is ρS/ρN ≫ 1 | 2 | Partially Supported | Minor | High |
| E-10 | The strip can serve as a calorimeter, thermometer or detector | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vodolazov, Nonlinear kinetic inductance sensor (arXiv:2312.08296; JETP Lett. 118, 769) | full_text | confirmed |
| C-002 | Korneeva et al., Practical way to increase nonlinearity of kinetic inductance (arXiv:2504.18997) | full_text | confirmed |
| C-003 | Frasca et al., Determining the depairing current in SNSPDs (arXiv:1904.08596) | full_text | confirmed |
| C-004 | Clem and Kogan, Kinetic impedance and depairing (arXiv:1207.6421) | abstract | confirmed |
| C-005 | Annunziata et al., Tunable superconducting nanoinductors (arXiv:1007.4187) | full_text | confirmed |
| C-006 | Claassen, Adrian, Soulen, IEEE TAS 9, 4189 (1999) | metadata | unverified |
| C-007 | Ustavshikov et al., J. Phys. D 53, 395301 (2020) | metadata | unverified |
| C-008 | Eom et al., Nat. Phys. 8, 623 (2012) (the paper's [1]; record only) | metadata | unverified |
| C-009 | Malnou et al., PRX Quantum 2, 010302 (2021) (the paper's [3]; record only) | metadata | unverified |
| C-010 | Luomahaara et al., Nat. Commun. 5, 4872 (2014) (the paper's [6]; record only) | metadata | unverified |
| C-011 | Vodolazov et al., Supercond. Sci. Technol. 31, 115004 (2018) (the paper's [31]; record only) | metadata | unverified |

## Appendix C: Limits of this review

- References [19] (C-006) and [21] (C-007) could not be opened (their Crossref records match the reference text, Phase 7); E-01 and B-07 note this and no verdict rests on them. Refs [1] to [6], [8] to [11] behind E-02 were not opened; E-02 rests on three sources that were.
- The journal versions of [12], [14], [18], [20] were not opened; the arXiv preprints were.
- No supplementary material exists; no data were available, so values were first read from the figures at 300 dpi and, in Phase 7, re-read from the vector data embedded in the PDF figures, with the reading uncertainties given in the claim blocks.
- Method references [29] to [31] for the two-coil and Pearl-length method were not read (P-26 is an unverified judgement).
- The 1D Usadel calculation was not repeated.
