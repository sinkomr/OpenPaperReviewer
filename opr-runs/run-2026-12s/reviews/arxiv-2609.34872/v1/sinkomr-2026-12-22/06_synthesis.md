# Review of "Optimization of InAs/InAlGaAs/InP quantum dots for O-band laser applications"

| | |
|---|---|
| Paper | arXiv:2609.34872v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Some outside sources were read only as abstracts, and two of the paper's references could not be read.

## 1. Summary

The paper reports photoluminescence (PL), photoreflectance (PR) and PL excitation (PLE) of three InAs quantum-dot structures on InP. The data support that the final ten-layer structure C emits near 1.23-1.26 µm at 5 K, should emit in the O-band at room temperature, and has a deeper dot-to-barrier energy spacing than the first structure. Better carrier capture is claimed but never measured. Suppressed thermal escape is claimed without any temperature-dependent measurement. The 120 meV ground-to-excited-state spacing behind that claim is tentative: the PLE shows no maximum at the fitted 1.06 eV, and a refit of the plotted PR data moves that energy between about 1.01 and 1.09 eV.

**In plain language.** The authors grew tiny light-emitting dots meant for fibre-optic lasers and got them to glow at about the right colour. They argue the dots will hold their charge well when warm. They did not measure that, and the energy gap they use to argue it is not pinned down by their data.

## 2. What the paper establishes

- Low-temperature emission of all three structures and its dependence on pump power over about four decades (B-01, B-06, B-09, B-08).
- Raising the barrier Al content raises the barrier emission (B-04).
- Structure C emits close to the O-band at 5 K and, with a reasonable temperature shift, inside it at room temperature (E-02).
- C has a barrier-to-dot PL spacing of about 240 meV against about 160 meV in A (E-03).
- C shows absorption between the dot emission and the barrier (D-02), and its lowest PR transition agrees with its emission (D-04).
- The power-series PL is clear and smooth, and using PR and PLE together is a sensible way to look for states that PL alone does not show.

## 3. Main problems

### 3.1 Critical

#### I-1: Thermal escape suppression is not tested (D-07)

The argument is that fitted spacings of 120 and 60 meV equal 1400 and 700 K. No intensity, lifetime or threshold was measured against temperature; all emission data are at 5 K. An optical transition spacing is the sum of electron and hole parts, and in related InAs/InAlGaAs/InP dots hole escape to the barrier was found to be a primary quenching route [C-003]. A spacing of 4.6 kT at 300 K does not by itself fix the escape rate. The Conclusion says only that the spacing "should allow" lower losses; the Abstract states suppression as a result. Temperature-dependent PL and time-resolved PL with activation energies would resolve this.

#### I-2: Better carrier capture is not measured (E-01)

The abstract and conclusion name better carrier capture or collection as the aim of the barrier change, and the last abstract sentence implies it was achieved. No rise time, quantum efficiency or comparison at equal absorbed power is given, and the PL is in arbitrary units. The deeper confinement of C stands (E-03) but does not show better capture. Time-resolved rise times or quantum efficiencies of A, B and C would settle it.

### 3.2 Major

#### I-3: The excited-state spacing is tentative (D-06, D-03, D-05)

- **PLE.** The paper says the two higher PR transitions agree well with PLE maxima. In Fig 8 the maxima are near 1.10 and 1.12 eV; there is none at 1.06 eV. No single energy shift of the PLE can match both fitted energies well, because the maxima are 26 meV apart and the energies 60 meV.
- **Fit.** With the paper's own model (three oscillators, n = 3), least squares on the data digitized from Fig 9 gives 0.954, 1.093, 1.096 eV, as good as the published 0.94, 1.06, 1.12 eV. Trimming the upper end of the fit range gives 1.01 eV for the middle energy. This is a refit of a rendered figure, not of raw data.
- **Assignment.** Wetting-layer, barrier-tail or second-size-family states are not excluded [C-002]. A large excited-state spacing is not implausible: about 150 meV has been reported for InAs/InGaAlAs/InP quantum dashes [C-001]. It is not established for this sample.

Low-temperature PLE or single-dot spectroscopy resolving the excited-state resonance, plus released PR data with fit uncertainties, would resolve it.

## 4. Minor and cosmetic points

- B-07: B's taller barrier is not shown to deepen confinement over A: the low-power barrier-to-dot spacing is about 162 against 167 meV (±10). C, with the same barrier, does show a deeper spacing.
- B-10: C's weaker power shift does not measure level spacing. C has ten dot layers and A one; comparing C at power P with A at P/10 removes much of the difference (23 against 36 meV at 10 mW; 15 against 12 meV at 1 mW), under a crude equal-capture, equal-density assumption.
- B-11: the text says C's weaker shift may indicate lower level separation; the paper's own logic gives the opposite (Contradicted, Minor).
- A-02: 0.4-0.5 nm of GaAs is about 1.4-1.8 monolayers, not a submonolayer.
- A-03: no evidence shown that the GaAs layer improves uniformity.
- A-04: "sapphire-doped" InP is presumably sulfur-doped.
- A-05: the higher modal gain on InP rests on a source that was not read (Cannot Evaluate).
- B-03: a power blueshift is not unexpected for an inhomogeneous ensemble.
- B-05: the B blueshift may come from the taller barrier itself; Al incorporation is not shown.
- B-13: thickness and layer number changed together.
- C-03: barrier non-uniformity in B is one untested reading.
- D-01: a single 50 meV shift does not fit all features (InP differs by about 75-80 meV).
- E-04: a laser platform is proposed from optical spectra only.
- The keyword reads "exited state".

## 6. References

Reference [10] was confirmed only as a record and reference [14] could not be reached, so neither use was checked. The other references with identifiers match their records; [1] differs only in how the given name is written. Their content was not read. Reference [18], on GaN dots, is cited for a continuum effect in InAs dots.

## 7. Methods

PL power series are sound and informative. The design steps change two things at once (A to B, B to C), and excitation density is not given. PR fitting reports energies without uncertainties and is not stable on refit. PLE normalisation is not stated, and one rigid temperature shift is applied to all spectra. No structural characterisation or growth conditions are given. Data are available only on request.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1 and 2.

1. Temperature-dependent PL and time-resolved PL of A, B, C, with activation energies.
2. Capture rise times or quantum efficiency at equal absorbed power.
3. Low-temperature PLE or single-dot spectroscopy of C; released PR data and fit parameters.
4. A single-layer 4.5 ML control with the B/C barrier; stated excitation density.
5. AFM or TEM of the dots and a level calculation.
6. A broad-area laser with the C design: threshold against temperature.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: better carrier capture efficiency | not established |
| E-02: emission tuned to the O-band | established |
| E-03: ways of improving carrier confinement | established |
| D-06: substantial ground-excited state separation | established in part |
| D-07: thermal escape suppressed at elevated temperature | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Higher barrier and escape | 1 | Supported | none | Medium |
| A-02 | GaAs interlayer thickness | 1 | Unsupported | Minor | Medium |
| A-03 | Role of the GaAs interlayer | 1 | Unsupported | Minor | Medium |
| A-04 | Substrate dopant | 1 | Unsupported | Cosmetic | Medium |
| A-05 | Modal gain on InP | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Sample A emission | 1 | Supported | none | High |
| B-02 | A overlaps O-band at 5 K | 1 | Supported | none | High |
| B-03 | Power blueshift unexpected | 1 | Unsupported | Minor | Medium |
| B-04 | Barrier emission A to B | 1 | Supported | none | High |
| B-05 | B blueshift and Al in dots | 2 | Unsupported | Minor | Medium |
| B-06 | C emission redshift | 1 | Supported | none | High |
| B-07 | B barrier prevents escape | 2 | Partially Supported | Minor | Medium |
| B-08 | C shift weaker than A | 1 | Supported | none | High |
| B-09 | FWHM growth | 1 | Supported | none | High |
| B-10 | Shift as sign of small spacing | 2 | Unsupported | Minor | Medium |
| B-11 | Sign of the C inference | 2 | Contradicted | Minor | High |
| B-12 | Stronger QD signal in C | 1 | Supported | none | Medium |
| B-13 | Thickness restores emission energy | 1 | Partially Supported | Minor | Medium |
| C-01 | Sample A PLE edge | 1 | Supported | none | Medium |
| C-02 | Sample B PR response | 1 | Supported | none | Medium |
| C-03 | Barrier non-uniformity in B | 2 | Unsupported | Minor | Low |
| D-01 | RT shift of 5 K spectra | 1 | Partially Supported | Minor | Medium |
| D-02 | Absorption between dots and barrier | 1 | Supported | none | Medium |
| D-03 | Three fitted PR energies | 2 | Partially Supported | Major | Medium |
| D-04 | Lowest transition as ground state | 2 | Supported | none | Medium |
| D-05 | PLE agreement with fit | 2 | Contradicted | Major | High |
| D-06 | Excited-state separation | 2 | Partially Supported | Major | Medium |
| D-07 | Escape suppressed | 2 | Unsupported | Critical | High |
| D-08 | Temperature equivalents | 1 | Supported | none | High |
| E-01 | Capture efficiency optimised | 2 | Unsupported | Critical | High |
| E-02 | Tuned to O-band | 2 | Supported | none | Medium |
| E-03 | Confinement improved | 2 | Supported | none | Medium |
| E-04 | Laser platform | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rudno-Rudziński et al., Appl. Phys. Lett. 89, 031908 (2006) | abstract | confirmed |
| C-002 | Kudrawiec et al., J. Appl. Phys. 101, 013507 (2007) | abstract | confirmed |
| C-003 | Holewa et al., arXiv:2011.09198 | full_text | confirmed |
| C-004 | Joshi et al., J. Cryst. Growth 618, 127328 (2023) | metadata | unverified |
| C-005 | Misiewicz et al., Materials Science 21, No. 3 (2003) | none | unverified |

## Appendix C: Limits of this review

- No raw data; the refit and all values read from figures come from the rendered images.
- References [10] and [14] were not read; several hosts were not reachable. Other paper references were checked as records only.
- C-001 and C-002 were read as abstracts, which concern quantum dashes rather than these dots.
- The monolayer thickness in A-02 and the statement that hole spacings are normally the smaller part are textbook knowledge not checked against a source in this run.
- The paper has no supplementary material.
