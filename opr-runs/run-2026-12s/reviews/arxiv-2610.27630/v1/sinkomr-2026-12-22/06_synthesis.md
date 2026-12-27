# Review of "Persistent Photo-Enhancement of Molecular Orbital Excitations in the Kondo Insulator FeSb2"

| | |
|---|---|
| Paper | arXiv:2610.27630, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports time-resolved X-ray absorption (XAS) and resonant inelastic X-ray scattering (RIXS) on FeSb2 after a 1.24 eV pump. The measured changes are clear: pre-edge absorption rises and main-peak absorption falls, RIXS intensity below about 1.3 eV rises by about 30% with an energy-gain signal, and about a third of the increase remains at 50 ps. The interpretation is less secure. The claim that a many-body excitation picture is required is not established: no calculation or control shows that heating, absorption into photo-created holes, or an altered yield at the incident energy fail. The paper gives no estimate of the sample temperature, although a rough one indicates a rise of about 200 K or more, and its own cited equilibrium study shows that heating can raise these intensities. The same study's softening of one mode with temperature is not seen, so heating is neither shown nor excluded.

**In plain language.** A laser flash changes how this material absorbs and scatters X rays, and part of the change lasts at least 50 trillionths of a second. The data show this. They do not show that the cause is an unusual many-particle effect; more ordinary causes, such as the laser simply heating the surface, have not been ruled out.

## 2. What the paper establishes

- Pre-edge XAS gain and main-peak loss, with a fast component (τ1 ≈ 0.6 ps at the pre-edge) and a plateau to at least 30 ps (B-01, B-03, B-06, B-08).
- A RIXS increase of about 30% at 11 mJ/cm2 and an early energy-gain signal that largely decays by about 2 ps (C-01, C-02, C-03).
- About 30% of the RIXS increase at the M1 and M2 energies persists to 50 ps; the high-loss and gain-side changes mostly recover (C-04, C-06, C-07).
- The 90° π geometry suppresses the elastic line, and the window-area analysis is a stable way to follow weak signals (A-04).
- Background statements from earlier work are reported as those sources state them (A-02, A-03, A-06, D-10), and the static fit is qualitatively consistent with [17] (C-09).

## 3. Main problems

### 3.1 Critical

#### I-1: A many-body picture is not shown to be required (D-04, D-03, D-11)

The paper's last abstract sentence says the observations require a many-body picture. The support is three general expressions (Eqs. 1–3) and a qualitative argument; no matrix element or spectrum is computed, and the text itself calls the framework "possible" and says further work is needed. The simpler alternatives (filling of states by photo-carriers, heating, yield changes) are dismissed on general grounds (D-03) or left open, and not modelled. The paper's premise that correlated systems always reconfigure when excited (p. 4) may be right, but it is not shown by these observations. The strongest point for the paper is that RIXS first moments do not move and that a thermal M2 softening of the size seen at equilibrium is absent; this disfavours the simplest heating model but does not exclude the others, and the moment is a weak probe (I-3). Falsification test: a population-plus-temperature model that reproduces the pumped XAS and RIXS over a fluence series would refute the necessity claim.

### 3.2 Major

#### I-2: Heating and the reference behaviour are not addressed (B-07, D-01, D-02)

No temperature estimate, fluence dependence or static heated spectrum is given. A rough estimate from published optics gives a rise of about 200 K or more [C-004] (Methods, Topic 1; assumptions on fluence definition, depth and reflectivity). The paper says heating reduces or broadens these excitations and cites [17]; that preprint shows M1 broadening but also a higher low-energy resonance at 300 K and M2 softening [C-001]. So "persistent metastable state" and "anomalous" are not established. Resolution: fluence series and static spectra of the same crystal at elevated temperature in the same geometry.

#### I-3: The bound on an energy shift is loose (C-05)

The evidence is the first moment in two fixed windows, which moves by only about 0.1–0.2 meV per meV of peak shift. A stability of about 5 meV in the moment therefore bounds peak shifts only to a few tens of meV. The paper's wording ("no discernible", not changing "significantly") is cautious, and a softening of the size [17] sees on heating to 300 K would show; smaller shifts would not. Resolution: peak fits of the long-delay average with uncertainties.

#### I-4: Transfer of weight between delocalized and localized states is inferred (B-02, B-04)

A gain below about 708 eV and a loss above 709 eV are shown (B-04 is worded as a suggestion). Source and destination are not identified, no integral over the edge is tested, and the loss channel peaks later than the gain. Resolution: full-edge spectra with a decomposition of the difference into shift, broadening and new weight.

#### I-5: The stated typical behaviour is not shown (A-01)

The abstract says orbital excitations typically weaken and recover in a few ps. No source is given for the recovery time. The cited NiO study reports dd softening lasting beyond 50 ps, though its energy-gain peak recovers within 5 ps and the slow part may be thermal [C-002]; the CuGeO3 comparison, not an orbital excitation of this kind, is also not recovered after 100 ps [C-003]. One case does not disprove a generalization, but the contrast that makes the result "anomalous" needs support. Resolution: cite work showing few-ps recovery, or restate the expectation.

#### I-6: The proposed mechanism and the excited configuration (D-05, D-07)

The matrix-element argument leans on a supplement that was not supplied. The energy gain of about 0.5 eV indicates a transient electronic excitation, but carriers excited by 1.24 eV photons can return that energy without a molecular-orbital configuration. Resolution: the supplement, and the incident-energy dependence of the gain compared with model predictions.

## 4. Minor and cosmetic points

- The M trace reaches its extremum later than P, and no time resolution is given (B-05).
- The persisting RIXS intensity is not divided between M1, M2 and background by fitting (C-04).
- "High momenta" is about 0.2 Å⁻¹ in plane (A-05).
- The quasielastic fit is about 0.9 eV wide; additional components are present, but phonons cannot explain that width (C-08).
- Comparing with [17] needs an unstated incident-energy offset of about 1.5–2 eV (C-09).
- The M-resonance null result and its explanation cannot be checked (C-10, C-11).
- The spectator-excitation argument, the radiative-recombination assignment and the outlook are unshown (D-06, D-08, D-12); the CuGeO3 comparison omits its thermal reading (D-09).
- Error bars in Fig. 3(c)–(f) are Riemann-sum differences, not counting errors.
- Fig. 2 caption states the subtraction in the opposite order to the plotted sign; "feaure" in the Fig. 1 caption.
- Reference [5] is printed as volume 42; the record says 2, and it carries a publisher correction. Reference [26] is a placeholder.

## 6. References

[17] supports the assignments, and supports the temperature statement only in part [C-001]. [27] and [29] support narrower statements than the text draws from them [C-002] [C-003]. [25] (by its figures) and [30] (arXiv version) support their use [C-004] [C-005]. [5] is printed with the wrong volume [C-006]. [26] could not be read.

## 7. Methods

Sound: difference measurements with negative-delay references, window areas, two-exponential delay fits. Gaps: no thermal estimate or fluence dependence (Topic 1); no stated RIXS normalization (Topic 2); weak shift estimator and non-statistical error bars (Topic 3); no time resolution (Topic 4); XAS and RIXS at different fluence and angle (Topic 5); no supplement, data statement or repeat counts (Topic 6).

## 8. What would settle the open questions

1. Fluence series of pumped XAS and RIXS, with fluence definition and spot size (smallest set, with 2).
2. Static XAS and RIXS of the same crystal at 100–600 K in the same geometry (smallest set, with 1).
3. A quantitative state-filling plus thermal model of the pumped spectra.
4. Peak fits of the long-delay RIXS average with errors.
5. Full L3 edge difference spectra with integral analysis.
6. The supplement, time resolution and normalization details.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: pre-edge gain, main-peak loss | established |
| B-02: transfer from delocalized to localized states | established in part |
| C-01: about 30% RIXS increase | established |
| C-02: energy-gain feature emerges | established |
| C-03: gain gone after 1–2 ps | established |
| C-04: increased intensity persists to 50 ps | established |
| C-05: no discernible energy shift | established in part |
| D-02: anomalous dynamics | established in part |
| D-04: many-body picture required | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Typical response of orbital excitations | 2 | Unsupported | Major | Medium |
| A-02 | Molecular orbital states in FeSb2 | 2 | Supported | none | High |
| A-03 | Assignment of M1 and M2 | 2 | Supported | none | High |
| A-04 | Elastic suppression at 90 degrees | 1 | Supported | none | High |
| A-05 | Momentum at grazing incidence | 1 | Partially Supported | Minor | Medium |
| A-06 | Pump photon energy | 1 | Supported | none | Medium |
| B-01 | Pre-edge gain and main-peak loss | 2 | Supported | none | High |
| B-02 | Transfer from delocalized to localized states | 3 | Partially Supported | Major | Medium |
| B-03 | Flat loss above 709.5 eV | 2 | Supported | none | High |
| B-04 | Spectral weight moves from fluorescence to Raman states | 3 | Partially Supported | Major | Medium |
| B-05 | Resolution-limited onset at P and M | 2 | Partially Supported | Minor | Medium |
| B-06 | Fast recovery times | 2 | Supported | none | High |
| B-07 | Persistent metastable state | 3 | Partially Supported | Major | Medium |
| B-08 | Response persists at least 30 ps | 2 | Supported | none | High |
| C-01 | About 30 percent RIXS increase | 2 | Supported | none | Medium |
| C-02 | Energy-gain feature appears | 2 | Supported | none | Medium |
| C-03 | Energy gain gone after 1 to 2 ps | 2 | Supported | none | Medium |
| C-04 | Increased intensity persists to 50 ps | 2 | Supported | none | Medium |
| C-05 | No discernible energy shift | 2 | Partially Supported | Major | Medium |
| C-06 | High-loss and gain increases recover | 2 | Supported | none | Medium |
| C-07 | 70 percent recovery, 30 percent persistent | 2 | Supported | none | High |
| C-08 | Phonons broaden the quasielastic peak | 1 | Partially Supported | Minor | Medium |
| C-09 | Consistency with higher-resolution RIXS | 2 | Supported | none | Medium |
| C-10 | No resolved RIXS signal at M | 2 | Cannot Evaluate | Minor | High |
| C-11 | Why the M signal is not resolved | 2 | Cannot Evaluate | Minor | Medium |
| D-01 | Heating and doping weaken localized excitations | 2 | Partially Supported | Major | Medium |
| D-02 | Anomalous dynamics | 3 | Partially Supported | Major | Medium |
| D-03 | Single-particle population picture is unsuitable | 3 | Unsupported | Major | Medium |
| D-04 | Many-body picture required | 3 | Unsupported | Critical | Medium |
| D-05 | Pumped states have larger matrix elements | 3 | Cannot Evaluate | Major | Medium |
| D-06 | Spectator excitations keep energies fixed | 3 | Unsupported | Minor | Medium |
| D-07 | Energy gain favours an excited many-body configuration | 3 | Partially Supported | Major | Medium |
| D-08 | Fast recovery is radiative recombination | 2 | Unsupported | Minor | Medium |
| D-09 | Zhang-Rice singlet comparison | 2 | Partially Supported | Minor | High |
| D-10 | Anti-Stokes gain in cuprates | 1 | Supported | none | High |
| D-11 | Importance of many-body interactions | 3 | Unsupported | Major | Medium |
| D-12 | Access beyond equilibrium methods | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., arXiv:2605.30293 | full_text | confirmed |
| C-002 | Merzoni et al., arXiv:2504.16653 | full_text | confirmed |
| C-003 | Paris et al., npj Quantum Mater. 6, 51 | full_text | confirmed |
| C-004 | Homes et al., arXiv:1808.04786 | full_text | confirmed |
| C-005 | Jost et al., arXiv:2511.22054 | full_text | confirmed |
| C-006 | Li et al., Nat. Rev. Phys. 2, 463 | abstract | confirmed |

## Appendix C: Limits of this review

- The supplement [26] was not available.
- No raw data; values were read or digitized from figures.
- The heating estimate rests on assumed fluence definition, optical depth, reflectivity and recalled thermodynamic constants; it is an order-of-magnitude argument, not a measurement.
- Outside sources were read in the relevant passages, not cover to cover; [17] and [27] are preprints. The optics values from [25] are read from its figure insets.
- The journal form of [30] and the record of [1] were not confirmed; no verdict rests on them.
- No person has checked this review.
