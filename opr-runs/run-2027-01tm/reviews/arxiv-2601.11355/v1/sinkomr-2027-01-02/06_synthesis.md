# Review of "Conductance Oscillations in a Topological Insulator-Disordered Superconductor Hybrid Interface"

| | |
|---|---|
| Paper | arXiv:2601.11355v1 |
| Notices on the paper | none found (arXiv listing; Crossref record of the published version, doi:10.1016/j.physb.2026.418248, which was not compared with v1) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper puts a 30 nm insulating amorphous indium oxide film on a BiSbTeSe2 flake and reports a resistance downturn below about 2 K, a zero-bias conductance maximum and sharp finite-bias peaks, which it reads as proximity superconductivity persisting to about 10 K, shaped by topological surface states. The features at 1.7 K are clearly present. The headline readings go further than the data: in Fig. 5 the oscillations are already gone at 5 K, and nothing measured tests the role of topology. The finite-bias peaks are only roughly regular, and the length analysis uses two formulas that are identical yet reports two different lengths.

**In plain language.** The authors see interesting electrical signals in a device at very low temperature. Those signals are real in the plots, but their own graph shows most of them disappearing at a much lower temperature than stated. The experiment also does not show that the special "topological" surface of the material matters.

## 2. What the paper establishes

- The InO film type used is insulating (A-01), and InO is known to be electronically inhomogeneous (A-02). The flake shows the R(T) of bulk-insulating BSTS (A-04, B-01, B-07).
- The bilayer has a downturn of about 2 % in resistance below 2 K (B-02).
- The gate response shows ambipolar behaviour, and the resistance maximum moves to negative gate voltage with InO, consistent with electron doping (C-02, C-03).
- At 1.7 K there are sharp, bias-symmetric conductance peaks at |V| of about 2.7–4.7 mV at all seven gate voltages, with no sharp structure inside them (D-03, D-05). They are reproducible between separately measured traces.
- A disorder-driven increase of the gap is predicted in the cited theory (F-06).

The figures are vector graphics with dense traces, which let the curves be recovered and checked.

## 3. Main problems

### 3.1 Critical

#### I-1: The temperature claims are not what Fig. 5 shows (F-02, F-03, F-04; with F-01, Minor)

The conclusion says the zero-bias peak and oscillations vanish above 10 K. In Fig. 5 (Vg = −170 V) the sharp peaks are strong at 1.7 K, weak and moved inward at 3 K, and absent at 5 and 7.5 K. Only a broad hump of about 2 % remains there, and it is gone at 15 K; nothing was measured between. The hump does not fall steadily (3.2, 1.1, 1.9, 2.1, 0.1 %; the 3 K value is affected by nearby peaks). So neither "superconductivity up to approximately 10 K" nor the abstract's statement that the disappearance marks T* of the InO islands is supported. The body itself says T* "remains undetermined" (p. 4). The temperature series was taken at one gate voltage only.

Resolution: temperature and field dependence in fine steps from 1.5 to 15 K, and tunneling spectroscopy of the InO gap.

#### I-2: No measurement tests the role of the topological surface states (C-06; C-05, Major)

The downturn appears only below 2 K, where bulk carriers are expected to be frozen out anyway, and no control replaces the topological flake with another channel. The coincidence of surface-dominated transport and low-temperature features is real but follows from temperature alone, so only that narrower statement (C-05) stands. The influence of topology (C-06) has no narrower form in the data: the gate response of the features is expected of any thin channel. Resolution: the same InO overlayer on a non-topological or bulk-conducting flake of similar resistance.

### 3.2 Major

#### I-3: The spacing and length analysis does not hold (E-01, E-03, E-04)

The paper's formulas are πħvF/(2eL) for Tomasch and hvF/(4eL) for McMillan–Rowell. Since πħ = h/2, they are the same expression, so one spacing cannot give LN = 138–250 nm and LS = 190–260 nm. With vF = 3×10⁵ m/s, ΔV = 1.6 and 1.2 mV give L = 194 and 259 nm for both. The preference for McMillan–Rowell therefore has no basis. The input spacing is also unclear: the main peaks in Fig. 4 are about 0.2–0.35 mV apart (which would give about 1.1 µm), and no definition of the 1.6–1.2 mV figure is given. Resolution: the peak list and the inputs for each length.

#### I-4: The peaks are not shown to be periodic interference oscillations (D-04, E-05)

Between about 3.0 and 4.4 mV the peaks form a roughly regular ladder (spacings 0.22–0.36 mV), but heights are very unequal, extra peaks sit 0.1–0.2 mV from their neighbours (more at 35 and 70 V), and no index or Fourier analysis is given. The peak widths (0.046–0.14 mV, mostly below 0.09 mV) are far below the thermal width of about 0.51 mV (3.5 kBT at 1.7 K) expected for an energy-resolved feature [C-009]; sharing the bias among series elements would widen them, not narrow them. The onset also moves from about 2.9 to 2.2 mV between 1.7 and 3 K. Current-driven structure at non-ideal contacts or in a granular network is an ordinary alternative [C-010, where critical-current effects at point contacts appear as dips] that is not tested. It is a hypothesis here, not a demonstrated explanation; it would be refuted if the peaks stayed at fixed voltage under a perpendicular field and did not track a fixed current in two- and four-terminal measurements, with widths limited by temperature.

#### I-5: Superconducting origin of the low-temperature features is not demonstrated (B-03, B-05, C-04)

The evidence is an unsaturated 2 % downturn and bias structure that disappears on warming. That is consistent with proximity pairing. But there is no magnetic-field or current dependence, and the bare-flake R(T) stops at about 2.7 K, above the onset. The fluctuation mechanism is not analysed, and the gate shift of the Dirac point measures doping, not pairing. Resolution: R(T, B, I) of the same flake before and after InO.

#### I-6: The zero-bias maximum is weak and its origin open (D-01, D-02)

It is a broad hump of 2.3–3.6 % over about ±2 mV, not a prominent peak. It is wider than the InO gap scale of about 0.5 meV [C-003] and is about as large at 5 and 7.5 K as at low temperature after all sharp features have gone. No test identifies Andreev reflection, and a narrow peak is not by itself a measure of strong coupling [C-009].

## 4. Minor and cosmetic points

- Bare-flake gate modulation is about 7 %, not 10 %, with the maximum near 18 V (C-01).
- TC ∼ 2 K is the onset of a downturn (B-04).
- Fig. 1 shows monotonic InO resistance, not the "non-monotonic" behaviour invoked for 2–12 K; a parallel InO path could still contribute (B-06).
- vF ≈ 3×10⁵ m/s is reasonable, but ref. [42] gives 6–8×10⁵ m/s for Bi2Te2Se, ref. [41] states no number, and ref. [14] does give it [C-001, C-002, C-005] (E-02).
- Eq. (1) sets the Tomasch threshold at Δ, not 2Δ; "predominantly above 2Δ" needs a large level spacing, which is not stated (E-06).
- Peaks and zero-bias hump do weaken or vanish by 15 K, but the hump does not fall monotonically (F-01).
- Ref. [30] reports films with Tc of 1.2–1.7 K, not about 3 K [C-003] (F-05).
- The carrier density of InO is a literature value presented as a determination (A-03).
- Fig. 1 data extend below the 1.5 K base temperature stated for the measurements; the run or system should be given.
- dI/dV at zero bias departs from the gate dependence of Fig. 3 by about 10 % at 35 and 70 V.
- Terminal configuration, lock-in excitation, device count and data availability are not stated.
- "Both effect disappears", "purchsed".

## 6. References

Supporting their use: [14], [28], [29]. In part: [15] (abstract; laser-deposited films, not exfoliated flakes), [41] (vF only from a figure). Not supporting: [42] (different compound and value). [30] differs on Tc (preprint read). Not readable: [36] (abstract only), [37], [40]. Ref. [5] reports dI/dV ripples above the gap in a related BSTS heterostructure.

## 7. Methods

Sound: separate gate-dependent traces with independent noise; a bare/bilayer comparison of gate response; zero-bias conductance consistent with Rs(Vg) from −135 to 0 V. Gaps: no dI/dV or sub-4 K R(T) control; undocumented measurement configuration; no magnetic field; coarse temperature series; undefined spacing; no uncertainties; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings (first two):

1. Temperature series of dI/dV in 1 K steps to 15 K with perpendicular field, on the bare flake and the bilayer.
2. An InO overlayer on a non-topological channel.
3. dV/dI against DC current in two- and four-terminal configurations, with the lock-in amplitude stated.
4. Peak table with index plot and propagated vF.
5. Tunneling spectroscopy of the InO film.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: resistance drop with insulating InO | established |
| B-03: drop due to proximity superconducting correlations | established in part |
| C-05: superconductivity emerges with surface-dominated transport | established in part |
| C-06: topological surface states influence the proximity effect | not established |
| D-01: prominent zero-bias peak | established in part |
| D-04: nearly periodic oscillations | established in part |
| F-02: features vanish above 10 K | contradicted |
| F-03: superconductivity persists to about 10 K | not established |
| F-04: disappearance marks T* | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | InO is insulating | 1 | Supported | none | High |
| A-02 | Emergent granularity in InO | 1 | Supported | none | Medium |
| A-03 | InO carrier density | 1 | Cannot Evaluate | Minor | Low |
| A-04 | Bulk-insulating BSTS | 1 | Supported | none | Medium |
| B-01 | Low-temperature surface channel | 1 | Supported | none | Medium |
| B-02 | Resistance drop below 2 K | 1 | Supported | none | Medium |
| B-03 | Drop attributed to proximity superconductivity | 2 | Partially Supported | Major | Medium |
| B-04 | Onset temperature near 2 K | 1 | Partially Supported | Minor | High |
| B-05 | Fluctuation mechanism | 2 | Unsupported | Major | Medium |
| B-06 | Origin of the 2–12 K slope | 1 | Contradicted | Minor | High |
| B-07 | Similar high-temperature shape | 1 | Supported | none | High |
| C-01 | Bare-flake gate modulation | 1 | Partially Supported | Minor | High |
| C-02 | Ambipolar response and Dirac point | 1 | Supported | none | Medium |
| C-03 | InO dopes the flake n-type | 1 | Supported | none | Medium |
| C-04 | Doping shift as evidence of proximity | 2 | Unsupported | Major | High |
| C-05 | Superconductivity tied to surface-dominated transport | 2 | Partially Supported | Major | High |
| C-06 | Influence of topological surface states | 2 | Unsupported | Critical | High |
| D-01 | Zero-bias peak | 2 | Partially Supported | Major | High |
| D-02 | Hump assigned to Andreev reflection | 2 | Unsupported | Major | Medium |
| D-03 | Sharp finite-bias peaks | 1 | Supported | none | High |
| D-04 | Near periodicity | 2 | Partially Supported | Major | Medium |
| D-05 | No subharmonic structure at low bias | 1 | Supported | none | Medium |
| E-01 | Spacing 1.6 to 1.2 mV | 2 | Contradicted | Major | Medium |
| E-02 | Fermi velocity and its source | 1 | Partially Supported | Minor | High |
| E-03 | Extracted path lengths | 2 | Contradicted | Major | High |
| E-04 | McMillan–Rowell dominance | 2 | Unsupported | Major | High |
| E-05 | Geometric-resonance origin | 2 | Unsupported | Major | Medium |
| E-06 | Tomasch onset voltage | 1 | Partially Supported | Minor | High |
| F-01 | Progressive temperature decrease | 2 | Partially Supported | Minor | Medium |
| F-02 | Features persisting to 10 K | 3 | Contradicted | Critical | High |
| F-03 | Superconductivity up to 10 K | 3 | Unsupported | Critical | High |
| F-04 | Disappearance marks T* | 3 | Unsupported | Critical | High |
| F-05 | STM comparison | 1 | Contradicted | Minor | Medium |
| F-06 | Gap growth with disorder | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Arakane et al. [41] | full_text | confirmed |
| C-002 | Neupane et al. [42] | full_text | confirmed |
| C-003 | Sacépé et al. [30] | full_text | confirmed |
| C-004 | Bouadim et al. [29] | full_text | confirmed |
| C-005 | Xu et al. [14] | full_text | confirmed |
| C-006 | Biswas et al. [15] | abstract | confirmed |
| C-007 | Kowal and Ovadyahu [28] | full_text | confirmed |
| C-008 | Ovadyahu [36] | abstract | confirmed |
| C-009 | Daghero and Gonnelli 2010 | full_text | confirmed |
| C-010 | Sheet et al. 2004 | full_text | confirmed |
| C-011 | Banerjee et al. [5] | full_text | confirmed |
| C-012 | Tomasch [37] | metadata | unverified |
| C-013 | McMillan and Anderson [40] | metadata | unverified |

## Appendix C: Limits of this review

- The published Physica B version was not read.
- Refs. [37] and [40] were not reached, and [36] and [15] only as abstracts (no open copy in OpenAlex or by arXiv title search). [29], [30], [42], [14], [28] were read as preprints.
- A copy of Ref. [38] on an institutional repository was refused by this session's network settings; no finding depends on it.
- Curve values come from the PDF's vector coordinates; raw data are not available.
- No supplementary material exists.
