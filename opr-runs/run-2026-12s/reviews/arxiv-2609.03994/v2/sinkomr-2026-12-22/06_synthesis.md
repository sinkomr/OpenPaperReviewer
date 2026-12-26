# Review of "Evolution of electron spin resonance through a metallic quantum critical phase diagram"

| | |
|---|---|
| Paper | arXiv:2609.03994v2 |
| Notices on the paper | none found (arXiv listing and Crossref record of doi:10.1103/y227-dk8f) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ESR of one YbRh2Si2 crystal with superconducting planar resonators at 19 frequencies from 1.5 to 13.4 GHz, down to about 43 mK, spanning the antiferromagnetic, quantum-critical and Fermi-liquid regions. The measurements and the main qualitative behaviour stand: strong broadening on entering the ordered phase, a g factor and linewidth that fall on cooling near the critical field, and a temperature-independent g factor in the Fermi-liquid region. Several quantitative and theoretical readings do not stand. The closing statement that g approaches 2 at the quantum critical point, verifying a loss of quasiparticles, has no data behind it: the lowest g is 2.86, and 2 enters through an axis origin chosen with g = 2.

**In plain language.** The experiment listens to how magnetic moments in a metal respond to microwaves very close to absolute zero, in a region few had reached with this method. What it sees there is new and useful. The bigger theoretical conclusions drawn at the end go beyond the measurements.

## 2. What the paper establishes

- A working way to do ESR on this metal over a wide range of frequencies and fields at tens of millikelvin (A-01, A-02), with power tests supporting the temperature assignment (A-03).
- The temperature below which g levels off rises with field, roughly as the Fermi-liquid region does (C-02).
- Distinct behaviour in the three regimes (E-06): a much broader, distorted line in the ordered phase, visible in raw spectra (B-01, B-03); g flat at low temperature in the Fermi-liquid region (C-01), with a linewidth close to aT^2 plus a constant at high field (C-07).
- Above the ordered phase the linewidth levels off while g keeps falling (B-08); near the critical field both fall on cooling (D-01); g(T) rises similarly at all frequencies without a maximum at T* (D-03, C-11, C-03).
- At 53 mK g rises roughly logarithmically with field, and field dependence grows on cooling (D-04, D-05).
- Earlier ESR had not reached this region, so the low-temperature Fermi-liquid behaviour appears newly observed (A-04, E-05).

## 3. Main problems

### 3.1 Critical

#### I-1: g = 2 at the quantum critical point and verification of quasiparticle loss are not shown (E-02, E-01, D-11)

No measured point comes near g = 2; the smallest is 2.86 at 43 mK. The value enters through the frequency origin in Fig. 4(d), 1.68 GHz, which is h nu = 2 muB x 60 mT (recomputed 1.679 GHz). With h nu = kB T imposed a shift of this order is needed, but with a free scale the data do not require it (D-11). Following the low-temperature logarithm down, g would reach 2 only near 0.1 mK (reviewer's estimate). The paper says lower temperatures are needed to check convergence, then treats the approach to 2 as a verification. The cited review of quasiparticle loss was not found to predict g = 2 [C-011]. The theory the paper cites for this compound has the ESR frequency staying finite at the critical point, at about 2/3 of its high-field value [C-002]. The quoted local-moment value 3.777 is a crystal-field model value above the measured 3.56 [C-007]. Resolution: ESR at the critical field far below 40 mK and a theory that predicts different limits with and without quasiparticle loss.

### 3.2 Major

#### I-2: The field-temperature matching depends on chosen parameters (D-09, D-10)

Exact marker positions from the vector figure give an rms mismatch of 0.029 in g at the paper's choice (origin 1.68 GHz, h nu = kB T), with the field data lying below on average. A free fit gives 0.013 at origin 1.1-1.2 GHz and h nu = 0.8 kB T, and even with no shift a scale of 0.65 gives 0.026. One 2.65 GHz, 53 mK spectrum is in both curves, so agreement at that end is built in. The two curves have similar saturating shapes; an intrinsic relation is not shown. Resolution: fit origin and scale with uncertainties and test them on independent cuts.

#### I-3: The relaxation-time rise is not shown to come from a(B) (D-07)

At 53 mK the aT^2 term is about 0.065 mT at 0.10 T and 0.008 mT at 0.29 T. The widths implied by Fig. 4(b) are 3.5 mT and 5-6 mT. The difference in width is some 30 times the difference in aT^2 and of the opposite sign, so the field dependence sits in the temperature-independent part of the width. A looser reading, that tau_eff and a(B) both reflect a growing mass, has the precedent that tau_eff follows the resistivity coefficient A at 1.8 K [C-008], but it is not shown here: at 53 mK tau_eff is flat below 0.14 T. Resolution: plot the temperature-independent width against field.

#### I-4: The molecular-field description holds only in part (B-07)

The curves follow g above about 125 mK and at high field. They miss the 53 mK field dependence below about 0.14 T and the low-temperature 1.5 GHz data, predict a jump at T_N where the data rise continuously (attributed to an untested mixed phase), and have no parameter uncertainties.

#### I-5: The comparison of g with thermodynamic b/B compares different quantities (E-03)

The cited theory itself separates the quasiparticle Zeeman splitting from the collective mode seen by ESR [C-002]. In a spin-conserving Fermi liquid the uniform resonance is not renormalized by the interaction [C-005], and lattice theory finds the mean-field shift largely cancels [C-003]; spin-orbit coupling weakens this but does not make g equal b/B. The numbers do differ; the difference does not test the thermodynamic analysis.

## 4. Minor and cosmetic points

- Background and line-shape model are not specified, and at this width-to-field ratio the counter-rotating drive component matters [C-006] (A-05). The size of the ordered-phase shift depends on the fit: at 59 mK the fitted 1.5 GHz field is about 2.4 mT below its 90 mK value while the raw dip stays at 37.0 mT; at 53 mK the dip moves 2.4 mT against about 4 mT fitted (B-02).
- The ordered-phase g is given as about 3.4 without conditions; Fig. 2(d) reaches 3.65 at 1.5 GHz and 3.11 at 2.07 GHz (B-05).
- The onset of g(T) moves up with field as expected, but no T_PFL values are extracted, so "fully reproduces" is not shown (C-02).
- The linewidth near the critical field is compatible with T^(3/4) within errors but does not select it (a logarithm fits better), and in the arXiv version of the cited theory that law is for transport scattering [C-002] (C-06).
- The 64 mK kink at 27 mT is about 10 mT below the plotted boundary (B-10).
- "Two orders of magnitude" of logarithmic g(T) is about 1.5 decades with a changing slope (D-02).
- tau_eff is flat from 0.14 to 0.065 T rather than rising strongly towards the critical field (D-06), and the slowing-down reading built on it is unsupported (D-08); agreement with THz slowing down compares different quantities (C-05).
- a(B) and A(B) both fall with field but their ratio changes by about two (C-08); quadratic behaviour up to T* does not by itself show Fermi-liquid physics (C-09); onset at T_Z is clear for one mode only (C-04).
- Mechanisms offered without test (B-06, B-09, B-11, C-10, E-04).
- The comparison with CeRuPO and Yb(Rh,Co)2Si2 could not be checked from abstracts (B-04).
- For the resistivity cross section the paper cites Ref. [44], which compares it with tau_eff at 1.8 K; the resistivity data themselves are those of Ref. [17].

## 6. References

[46] supports the method (A-01). [17], [43], [54] support their use at abstract level. [10], [53], [55], [44], [51], [56] support a narrower or different statement than the one they are attached to. [42], [34], [47], [48] could not be judged from abstracts.

## 7. Methods

Sound: many resonator modes on one crystal with consistent g; microwave-power tests for heating; raw spectra shown for the ordered-phase transition and overviews in the SM. Gaps: background and line-shape model unspecified; few uncertainties; offsets and fits not reported as fitted quantities; no data statement.

## 8. What would settle the open questions

The first item addresses the Critical issue.

1. ESR at the critical field well below 40 mK, with a theory that fixes the limiting g (I-1).
2. Fit origin and scale of the field-temperature overlay with uncertainties, on independent cuts (I-2).
3. Plot the temperature-independent width against field (I-3).
4. Give model-fit ranges and uncertainties (I-4).
5. Calculate the collective-mode frequency before comparing with thermodynamics (I-5).
6. Release the spectra; state background and line shape; refit the ordered-phase data with alternatives; extract T_PFL and a linewidth exponent with errors (minor points).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: broadband mK ESR approach | established |
| A-02: coverage of three regimes | established |
| B-01: strong change on entering the AF phase | established |
| D-01: g and width fall on cooling towards the QCP | established |
| D-09: field and temperature tuning match | established in part |
| E-02: verification of quasiparticle loss | not established |
| E-06: distinct behaviour in three regimes | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | New approach for broadband mK ESR | 2 | Supported | none | High |
| A-02 | Coverage of three regimes | 2 | Supported | none | High |
| A-03 | Sample temperature control | 1 | Supported | none | Medium |
| A-04 | Earlier ESR did not reach the regime | 1 | Supported | none | Medium |
| A-05 | Lorentzian fits give resonance field and linewidth | 2 | Partially Supported | Minor | Medium |
| B-01 | ESR changes strongly on entering the AF phase | 2 | Supported | none | High |
| B-02 | Resonance field drops and g rises in the AF phase | 2 | Partially Supported | Minor | Medium |
| B-03 | Line much broader in the AF phase | 1 | Supported | none | High |
| B-04 | Opposite to ordered-state modes elsewhere | 1 | Cannot Evaluate | Minor | Low |
| B-05 | Observed AF g factor about 3.4 | 2 | Partially Supported | Minor | Medium |
| B-06 | Shortfall ascribed to Kondo screening | 2 | Unsupported | Minor | Medium |
| B-07 | Molecular-field model describes the g factor | 2 | Partially Supported | Major | Medium |
| B-08 | Linewidth saturates while g keeps falling above the AF phase | 1 | Supported | none | High |
| B-09 | Linewidth shows weaker narrowing | 2 | Unsupported | Minor | Medium |
| B-10 | Kinks mark the critical AF field | 1 | Partially Supported | Minor | Medium |
| B-11 | Broadening may involve loss of FM fluctuations | 2 | Unsupported | Minor | Medium |
| C-01 | g becomes T independent in the Fermi-liquid regime | 2 | Supported | none | High |
| C-02 | ESR reproduces the T_PFL(B) line | 2 | Partially Supported | Minor | Medium |
| C-03 | s-shaped linewidth | 1 | Supported | none | High |
| C-04 | Suppression sets in at the Zeeman temperature | 2 | Partially Supported | Minor | Medium |
| C-05 | Agreement with THz critical slowing down | 2 | Unsupported | Minor | Medium |
| C-06 | Linewidth consistent with T^(3/4) | 2 | Partially Supported | Minor | Medium |
| C-07 | aT^2 + const describes the width | 1 | Supported | none | Medium |
| C-08 | a(B) resembles the resistivity coefficient A(B) | 2 | Partially Supported | Minor | Medium |
| C-09 | Fermi-liquid signatures in the width up to T* | 2 | Partially Supported | Minor | Medium |
| C-10 | Narrowing below T* from FM correlations | 2 | Unsupported | Minor | Medium |
| C-11 | No maximum in g at T* | 1 | Supported | none | High |
| D-01 | Cooling towards the QCP lowers g and width | 2 | Supported | none | High |
| D-02 | Logarithmic g(T) over two decades | 2 | Partially Supported | Minor | High |
| D-03 | Same g(T) behaviour at other frequencies | 1 | Supported | none | High |
| D-04 | Field dependence strengthens on cooling | 1 | Supported | none | High |
| D-05 | g rises logarithmically with field at 53 mK | 2 | Supported | none | Medium |
| D-06 | Relaxation time rises towards the critical field | 2 | Partially Supported | Minor | Medium |
| D-07 | Rise of tau_eff is a signature of a(B) | 2 | Unsupported | Major | Medium |
| D-08 | Consistent with fermionic critical slowing down | 3 | Unsupported | Minor | Medium |
| D-09 | Field and temperature tuning of g match | 3 | Partially Supported | Major | High |
| D-10 | Intrinsic relation between field and temperature dependence | 3 | Unsupported | Major | Medium |
| D-11 | Origin must be shifted by 1.68 GHz | 3 | Unsupported | Major | High |
| E-01 | g runs from 2 at the QCP to 3.777 | 3 | Unsupported | Major | High |
| E-02 | First verification of loss of quasiparticles | 3 | Unsupported | Critical | High |
| E-03 | Thermodynamic estimates far exceed the ESR renormalization | 2 | Partially Supported | Major | Medium |
| E-04 | Discrepancy due to dual f-electron character | 2 | Unsupported | Minor | Medium |
| E-05 | T^2 and constant g never directly observed | 2 | Supported | none | Medium |
| E-06 | Distinct behaviour in the three regimes | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Scheffler et al., Microwave spectroscopy on heavy-fermion systems: probing the dynamics of charges and magnetic moments, Phys. Status Solidi B 250, 439 (2013) | full_text | confirmed |
| C-002 | Wölfle and Abrahams, Spin-flip scattering of critical quasiparticles and the phase diagram of YbRh2Si2, Phys. Rev. B 92, 155111 (2015) | full_text | confirmed |
| C-003 | Abrahams and Wölfle, Electron spin resonance in Kondo systems, Phys. Rev. B 78, 104423 (2008) | full_text | confirmed |
| C-004 | Wölfle and Abrahams, Phenomenology of ESR in heavy-fermion systems: Fermi-liquid and non-Fermi-liquid regimes, Phys. Rev. B 80, 235112 (2009) | abstract | corrected |
| C-005 | Maiti, Imran and Maslov, Electron Spin Resonance in a Two-Dimensional Fermi Liquid with Spin-Orbit Coupling, arXiv:1510.02534 (2015) | full_text | confirmed |
| C-006 | Johnston, Dysonian Electron-Spin-Resonance Spectra of Local Magnetic Moments in Metals, arXiv:1808.05436 (2018) | full_text | confirmed |
| C-007 | Kutuzov et al., Magnetic susceptibility of YbRh2Si2 and YbIr2Si2 on the basis of a localized 4f electron approach, J. Phys.: Condens. Matter 20, 455208 (2008) | full_text | confirmed |
| C-008 | Sichelschmidt et al., Low temperature properties of the electron spin resonance in YbRh2Si2, Phys. Status Solidi B 247, 747 (2010) | full_text | confirmed |
| C-009 | Yang et al., Critical slowing down near a magnetic quantum phase transition with fermionic breakdown, Nat. Phys. 19, 1605 (2023) | abstract | confirmed |
| C-010 | Gegenwart et al., Magnetic-Field Induced Quantum Critical Point in YbRh2Si2, Phys. Rev. Lett. 89, 056402 (2002) | abstract | confirmed |
| C-011 | Hu, Chen and Si, Quantum critical metals and loss of quasiparticles, Nat. Phys. 20, 1863 (2024) | full_text | confirmed |
| C-012 | Sichelschmidt et al., Low Temperature Electron Spin Resonance of the Kondo Ion in a Heavy Fermion Metal: YbRh2Si2, Phys. Rev. Lett. 91, 156401 (2003) | abstract | confirmed |
| C-013 | Förster et al., Electron spin resonance of the ferromagnetic Kondo lattice CeRuPO, J. Phys.: Condens. Matter 22, 435603 (2010) | abstract | confirmed |
| C-014 | Fazlizhanov et al., Evolution of low-temperature electron spin resonance in Yb(Rh0.73Co0.27)2Si2 upon entering ferromagnetic order, Phys. Rev. B 114, 115117 (2026) | abstract | confirmed |
| C-015 | Ishida et al., YbRh2Si2: Spin Fluctuations in the Vicinity of a Quantum Critical Point at Low Magnetic Field, Phys. Rev. Lett. 89, 107202 (2002) | abstract | confirmed |
| C-016 | Wiemann et al., Observing electron spin resonance between 0.1 and 67 GHz at temperatures between 50 mK and 300 K using broadband metallic coplanar waveguides, Appl. Phys. Lett. 106, 193505 (2015) | abstract | confirmed |
| C-017 | Schaufuß et al., Evolution of the Kondo State of YbRh2Si2 Probed by High-Field ESR, Phys. Rev. Lett. 102, 076405 (2009) | abstract | confirmed |

## Appendix C: Limits of this review

- The arXiv v2 was reviewed; the journal version refused automated access and was not compared.
- All 17 sources in Appendix B were opened and are confirmed or corrected; nine were read only as abstracts: C-004, C-009, C-010, C-012 to C-017. [10] was read as its arXiv v1, not the journal version.
- Not opened: [12], [35], [49], the two dissertations giving background and line-shape details, and most background references.
- Values from figures were read from vector paths or 300-900 dpi renders; raw data and code are not available.
- The overlay refit, exponent fits, dip positions and extrapolation are the reviewer's own analyses of digitized points, without the authors' uncertainties.
