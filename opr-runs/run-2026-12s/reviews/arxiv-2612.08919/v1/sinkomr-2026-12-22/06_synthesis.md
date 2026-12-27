# Review of "Noncollinear spin order, field-induced transitions, and short-range correlations in Cu4SO4(OH)6"

| | |
|---|---|
| Paper | arXiv:2612.08919v1 |
| Notices on the paper | none found on arXiv or in Crossref; publisher page not reachable |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps the field response of natural brochantite with specific heat, magnetization, polarized neutrons and 1H NMR. The angle-dependent transition in the ab plane is well shown, as is the absence of a field-induced transition along c. The magnetic structure and the mechanisms proposed for the high-field states are much less secure: the neutron model shows no fit statistics and its magnetic group forbids two reflections that are plotted with intensity; and the NMR line-count and spin-flop arguments are not backed by a calculation. One number needs correcting: the spin gap reads about 1.0 meV, not 1.5 meV, on the paper's own Fig. 1c. A journal version (doi:10.1103/l362-1h1r) exists and was not read [C-008]; this review concerns arXiv v1.

**In plain language.** The measurements showing that this copper mineral responds differently to magnetic fields in different directions are convincing. The explanation of how its tiny atomic magnets are arranged, and why they reorient, is still a proposal.

## 2. What the paper establishes

- A single field-induced transition in the ab plane whose field rises from about 5 T (near a) to about 14 T (b) as the field rotates (C-01, B-02, C-03), with no such transition along c (C-07, B-03).
- A zero-field transition near 6 K (B-01) and no resolved superlattice reflections (D-01).
- A spin-flip signal at (2 0 0) that, within P2'1/a, can only come from a b-axis moment component (D-03); an extension of the earlier a-only model. The polarization analysis has a sound non-spin-flip control (D-02, D-04).
- A simple uniaxial single-exchange chain model cannot account for the data (F-03).
- The smooth step along b allows the tentative spin-flop-like reading (F-01), and along c the zero-field phase persists with a field-induced magnetization (C-08).
- The 1H spectra split on cooling below about 20 K for H along a*, reasonably attributed to short-range correlations (E-01), and stay multi-component above Ha (E-04); no comparable change occurs for H along b above TN (E-02).
- Attributions to prior work that check out (A-01, A-04), and magnetization along a staying above c (C-05, shown to 30 T in [C-001]).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The magnetic structure is not yet determined (D-05, D-07, D-10)

In P2'1/a the magnetic structure factor of (0 k 0), k odd, is parallel to Q for any moments, so these reflections carry no neutron-visible magnetic intensity (derivation in D-07). Fig. 7c nevertheless plots positive difference intensity at (0 1 0) and (0 3 0), about 3% of the strongest reflection and with larger markers than seven others. Without error bars it may be noise, multiple scattering or leakage; if real, the symmetry is lower than assumed, as earlier work already suggested [C-001]. No observed-versus-calculated table or R factors are given in the text, 15 of 23 reflections appear, and only two chosen solutions of a non-unique fit are shown. A collinear P-1 model, which allows tilted chains, is reported as significantly worse, without numbers. DFT work cited by the paper finds collinear order [C-003].
Resolution: intensity table with errors and R factors for all candidates, including the collinear one.

#### I-2: NMR arguments about structure and mechanism are not calculated (E-03, E-06, F-08)

The collinear structure is rejected by counting six lines from three proton classes, although the paper lists six distinct H sites, which allow up to twelve lines, the same for collinear and noncollinear k = 0 order. The claim that a spin flop would give a much simpler spectrum has no simulation. The paper's magnetization argument (M along a stays above c up to 30 T) does argue against a simple spin flop along a, but does not identify a different mechanism; the two limits differ in field and step size.
Resolution: spectrum simulations using the proton positions, or in-field neutron diffraction.

#### I-3: The nature of the high-field state along a (F-02)

The spectrum above Ha evolves smoothly from the correlated regime above TN. Reading it as quasi-two-dimensional bc correlations rests on the weakest exchange being along a; that hierarchy is plausible but its values are not fitted (I-4), no measurement probes correlation lengths, and earlier INS shows mainly one-dimensional dispersion along c [C-001].
Resolution: diffuse or inelastic scattering in field.

#### I-4: Interchain exchange values (F-05)

Jb = 1.5 meV and Ja < 0.5 meV are not fitted here or in the cited preprint [C-001] (erratum not read [C-006]).
Resolution: a spin-wave fit with uncertainties.

#### I-5: Phase diagram boundaries (C-06)

The H||a magnetization points at 1.8-5 K have no curves or method, no criterion or uncertainty is given, the M and SH points near 5 K differ by 1 T, and one 1.6 K cross (5.8 T) differs from the Fig. 4 value (about 5.2 T). The low-temperature critical fields and the specific-heat points are unaffected.
Resolution: show the curves and criteria.

## 4. Minor and cosmetic points

- The gap is about 1.0 meV (Fig. 1c; [C-001]), not 1.5 meV; Delta/(g muB) is then 8.5-9.4 T against Hb = 13.9 T, so "agrees well" should be withdrawn (A-03).
- "One to two orders of magnitude smaller" couplings conflicts with "three to one hundred" and with DFT couplings only 3-4 times below J1 [C-003] (F-04).
- The absence of a c component rests on Pz data in a supplement not available here; state an upper limit (D-06).
- DFT statement also attributed to Refs. [25, 26] (A-02).
- Kagome description of the Cu4 compound not confirmed (A-05).
- H||c anomaly broadens although its temperature is constant (B-04); a/a* equivalence not shown (B-05).
- Smooth angle dependence does not by itself confirm noncollinearity (C-02).
- Magnetization labelled per f.u.; the size fits per Cu, a factor of about 4 [C-002] [C-001] (C-04).
- Wording: "zero-field phase with a finite magnetization" along c should say the magnetization is field induced (C-08).
- Magnetic spin-flip signal persists to about 7.5 K, above TN = 6 K, without comment (D-02).
- Moment uncertainty of 0.01 uB against a 0.45-0.9 uB degeneracy (D-08); no R factor for the P-1 model (D-09).
- Correlations above Ha not identified by spectra alone (E-05); "quasi-static" is not tested by relaxation data; gap temperature data not shown (F-06).
- One ESR direction cannot show an isotropic g, though the equal slopes in Fig. 1d support the conclusion (F-07).

## 6. References

[25] supports its parameters but gives a 1.0 meV gap, no DFT and no interchain values (in part). [17] supports the coupling ratios and also finds collinear order. [27] supports the double transition. [46] is a fair analogy. The erratum [26] and Vilminot [16] could not be read. Other references were not checked.

## 7. Methods

Calorimetry with angle rotation and polarized neutron analysis with a non-spin-flip control are strengths. Gaps: refinement reporting, NMR analysis, boundary criteria, magnetization method and units, and number consistency. Data are on request only.

## 8. What would settle the open questions

1. Intensity table with errors and R factors for all candidate models (settles I-1); the supplement.
2. NMR simulations and shift-susceptibility analysis (I-2).
3. In-field neutron diffraction along a and b (I-2, I-3).
4. A spin-wave fit for interchain couplings and gap (I-3, I-4).
5. Magnetization curves and criteria behind Fig. 5 (I-5).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: One transition evolving with field angle | established |
| C-06: H-T phase diagram | established in part |
| D-05: Noncollinear ground state from polarized neutrons | established in part |
| D-06: Moments confined to the ab plane | cannot be judged without the supplement |
| E-01: Short-range order below 20 K from NMR | established |
| F-01: Spin-flop-like transition for H along b | established as a tentative reading |
| F-02: High-field a state inherited from quasi-2D bc correlations | established in part |
| F-03: Single-J XXZ is not enough | established |
| F-08: A different mechanism for H along a | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XXZ chain parameters from prior INS | 1 | Supported | none | High |
| A-02 | DFT ratio of J1 to other couplings | 1 | Partially Supported | Minor | High |
| A-03 | Zeeman energy at Hb against the observed gap | 2 | Contradicted | Minor | Medium |
| A-04 | Double transition in synthetic crystals | 1 | Supported | none | High |
| A-05 | Brochantite as a kagome spin-liquid candidate | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Zero-field transition at 6 K | 1 | Supported | none | High |
| B-02 | Anomaly moves to lower T for H along a or b | 1 | Supported | none | High |
| B-03 | No anomaly for H along a above 5 T | 1 | Supported | none | Medium |
| B-04 | No change of the anomaly for H along c | 1 | Partially Supported | Minor | Medium |
| B-05 | a* data used as a data | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | One transition evolving with field angle | 2 | Supported | none | High |
| C-02 | Smooth angle dependence as proof of one noncollinear system | 2 | Partially Supported | Minor | Medium |
| C-03 | Magnetization doubles across the a transition | 1 | Supported | none | High |
| C-04 | Absolute magnetization of the angle series | 1 | Partially Supported | Minor | High |
| C-05 | Magnetization along a stays above c to high field | 1 | Supported | none | Medium |
| C-06 | H-T phase diagram | 2 | Partially Supported | Major | Medium |
| C-07 | No field-induced anomaly for H along c | 1 | Supported | none | High |
| C-08 | Zero-field phase persists for H along c with finite magnetization | 2 | Supported | none | Medium |
| D-01 | No superlattice reflections | 1 | Supported | none | Medium |
| D-02 | SF intensities tied to TN | 1 | Partially Supported | Minor | High |
| D-03 | (200) shows a b-axis component | 2 | Supported | none | Medium |
| D-04 | Flipping ratio about 20 | 1 | Supported | none | Medium |
| D-05 | Noncollinear ground state from polarized neutrons | 2 | Partially Supported | Major | Medium |
| D-06 | Moments confined to the ab plane | 2 | Cannot Evaluate | Minor | Medium |
| D-07 | Irrep Γ4 and magnetic group P2'1/a | 2 | Cannot Evaluate | Major | Medium |
| D-08 | Refined moment sizes | 2 | Partially Supported | Minor | High |
| D-09 | Collinear P-1 model rejected | 2 | Cannot Evaluate | Minor | Medium |
| D-10 | Roughly 90 degrees within the chains | 2 | Cannot Evaluate | Major | Medium |
| E-01 | Short-range order below 20 K from NMR | 2 | Supported | none | Medium |
| E-02 | No comparable evolution for H along b | 1 | Supported | none | Medium |
| E-03 | Collinear order inconsistent with NMR | 2 | Unsupported | Major | High |
| E-04 | Low-temperature evolution persists above Ha | 1 | Supported | none | High |
| E-05 | Correlations persist where long-range order is suppressed | 2 | Partially Supported | Minor | Medium |
| E-06 | Spin flop disfavoured for H along a | 2 | Unsupported | Major | Medium |
| F-01 | Spin-flop-like transition for H along b | 2 | Supported | none | Medium |
| F-02 | High-field a state inherited from quasi-2D bc correlations | 2 | Partially Supported | Major | Medium |
| F-03 | Single-J XXZ is not enough | 2 | Supported | none | High |
| F-04 | One to two orders of magnitude weaker couplings | 2 | Partially Supported | Minor | High |
| F-05 | Interchain exchange values | 2 | Unsupported | Major | Medium |
| F-06 | Gap closes toward TN | 2 | Cannot Evaluate | Minor | High |
| F-07 | Isotropic g factor from one ESR direction | 1 | Unsupported | Minor | High |
| F-08 | A different mechanism for H along a | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nikitin et al., Helical Spin Dynamics in Commensurate Magnets: a Study on Brochantite, Cu4SO4(OH)6, arXiv:2407.12767 (2024) | full_text | confirmed |
| C-002 | Chakkingal et al., Stacking disorder in novel ABAC-stacked brochantite, Cu4SO4(OH)6, arXiv:2501.09654 (2025) | full_text | confirmed |
| C-003 | Ginga et al., Pressure-tuned spin chains in brochantite, Cu4SO4(OH)6, arXiv:2504.12057 (2025) | full_text | confirmed |
| C-004 | Prokhnenko et al., High-field spin-flop state in green dioptase, arXiv:2101.08555 (2021) | abstract | confirmed |
| C-005 | Gitgeatpong et al., Nonreciprocal magnons and symmetry-breaking in the noncentrosymmetric antiferromagnet, arXiv:1702.04889 (2017) | abstract | confirmed |
| C-006 | Nikitin et al., Erratum: Helical spin dynamics in commensurate magnets, Phys. Rev. Research 6, 039001 (2024) | none | unverified |
| C-007 | Vilminot et al., Nuclear and magnetic structures and magnetic properties of synthetic brochantite, Cu4(OH)6SO4, Dalton Trans., 1455 (2006) | none | unverified |
| C-008 | Prokhnenko et al., Noncollinear spin order, field-induced transitions, and short-range correlations in Cu4SO4(OH)6, Phys. Rev. B 114, 014414 (2026) | metadata | unverified |

## Appendix C: Limits of this review

The paper's supplement and the journal version were not available. The erratum [26] and Ref. [16] were not read. Prior work was read in arXiv versions. Values from figures carry reading uncertainties (NMR line separations ±0.004 T). The NMR counting and scaling arguments are the reviewer's judgement, not benchmarked against a source. No raw data were available.
