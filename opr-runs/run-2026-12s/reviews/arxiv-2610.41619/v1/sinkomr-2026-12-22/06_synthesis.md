# Review of "Counting kinks and magnons with the lattice: magnetoelastic effects in Cs2CoBr4"

| | |
|---|---|
| Paper | arXiv:2610.41619 v1 |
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

The paper reports dilatometry and ultrasound on Cs2CoBr4 in fields along b and argues that b-axis elongation follows magnetization, explained by exchange striction of the chain bond J4, with a coupling ∂ln J̃4/∂pb = 0.10(1) GPa^-1. The measurements are clear and the large b-axis response, its near-proportionality to magnetization and the hysteresis at several transitions are established. The interpretive claims are stronger than the evidence: the single-bond assumption is untested and dominates the uncertainty of the coupling; agreement with magnetization fails in the Néel plateau; the field-derivative maps cannot show the whole phase diagram; and the conversion to a volume-law comparison assumes an unmeasured a-axis response. The single most important point is that the J1 and anisotropy contributions are not bounded.

**In plain language.** The crystal stretches slightly when a magnetic field changes how its tiny magnets are arranged, and the measurements show this well. The amount of stretch roughly follows how magnetized the crystal is. Some conclusions about why, and how strong the link between magnetism and lattice is, rest on assumptions that have not been checked.

## 2. What the paper establishes

- b-axis elongation rises monotonically by 2.4e-5 with plateaus, and c-axis changes are about 17 times smaller (B-02, B-04).
- Field-driven transitions produce anomalies in both techniques, with hysteresis at Néel-SDW, UUD-spin-flop and spin-flop-fan and none at SDW-UUD (C-02, D-01, D-02, D-05).
- The zero-field ordering at TN = 1.28(5) K is clear in c33 (C-04).
- The thermodynamic relation and the correlator formulas are correct for the stated model (E-01, E-05, F-05); the striction correction to ultrasound is negligible (A-01).
- The comparison numbers for DTN and Cs2CuCl4 check against the sources (F-10, F-11).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A single bond is assumed, and the coupling inherits that assumption (E-02, F-01, F-02, F-04)

Proportionality to magnetization does not single out J4: near saturation it follows for any couplings that set Hsat. J1 is 0.45 J4 and has a component along b. A reviewer exact-diagonalization of the zigzag ladder (12-18 sites) gives a J1 term of about 0.23 r relative to J4, where r is the ratio of the strain log-derivatives, so r = ±1 moves 0.10 to 0.08 or 0.13 GPa^-1 (calculation; r is unknown). The quantum correlator alone gives 0.086-0.093. Ultrasound adds only c22 and a rough curvature, so the abstract's "simultaneous analysis" is mainly a striction result, and the Bloch-law comparison carries the same assumptions. Resolution: bound ∂J1/∂pb and ∂D/∂pb, and quote a model uncertainty.

#### I-2: Elongation against magnetization (B-03)

In Fig. 13 the Néel phase shows magnetization rising to about 0.17e-5 (scaled) at 1.4 T while the elongation stays near 0.03e-5. The overlay is otherwise close, with departures of about 0.1e-5 at the top of the UUD plateau and in the spin-flop phase. "Closely track throughout" holds only broadly. Resolution: plot ΔL against M with residuals.

#### I-3: The phase diagram (B-01, C-03)

Figs. 4, 5 and 10 are field derivatives; boundaries nearly parallel to the field axis do not appear, and the interpolation above 0.5 K follows the specific-heat boundaries. Resolution: temperature sweeps at fixed fields.

#### I-4: The magnon picture in the transverse-ordered phases (E-08, E-09)

Ref. [24] does not show gapless specific heat in the spin-flop and fan phases; its gapless-like law is for the SDW phase [C-002]. The magnon argument is otherwise restricted to near saturation and assumes a symmetry the paper says the material lacks. Resolution: specific heat or spectroscopy inside those phases.

#### I-5: The volume derivative and the Bloch comparison (F-03, F-04)

The volume derivative assumes a negligible a-axis response of J4, which was not measured; the c-axis data cited in support say nothing about a. The upper value -2.1 needs a bulk modulus near 21 GPa at 0.10 GPa^-1, which was not found in the sources opened (the Co chloride sources are unverified). The conclusion states the comparison with Bloch's law without this assumption. Resolution: a-axis dilatometry and a measured modulus.

## 4. Minor and cosmetic points

- B-05: along c the lowest transition is at 1.79 T, along b at 1.52 T (Figs. 3, 6); the difference is not mentioned.
- B-06: the transverse ratio is about 16-20, not "one and a half orders"; only c was measured.
- C-01: the c22 rise begins near 1.75 T, above the 1.5 T arrow. Methods give c22 at 0.1-1.5 K; Fig. 7 says 60 mK.
- C-05: the broad attenuation peak is assigned to chain correlations without test.
- C-06: anomaly size is not a measure of coupling strength; the paper's own numbers give a moderately larger coupling than in Cs2CuCl4 (about 1.25-2 times).
- D-03, D-04: spin-flop-fan is broad; lattice reinforcement is not estimated.
- E-03: δ ≈ 0.6 is not "very strong" anisotropy.
- E-04: a domain wall carries Sz = 1/2, a spin flip 1.
- E-06, E-10: the model gives several times the measured elongation in the Néel phase (0.14e-5 against 0.03e-5 at 1.4 T), so "particularly good" there is wrong; it also climbs more than the data in upper UUD.
- E-07: the near-saturation argument gives proportionality, not localization on one bond.
- F-06: the curvature of order 100 assumes all of Δv22 is one term.
- F-07: a 1% J4 admixture along c cannot be excluded.
- F-08: the c33 softening is assigned to the first-derivative term without computing it for the bonds involved (Eq. 16 is for J4). A reviewer small-cluster estimate for J1 gives the opposite sign between zero field and saturation, and the curvature needed for the other term is about 2-3 times that along b, not ten times Bloch.
- F-09: the doublet-admixture explanation is not computed.
- Fig. 5 extends to 1.5 K while Fig. 3 shows curves to 1.1 K.

## 6. References

[14], [25], [26], [28], [52], [54] support their use. [38] supports the small anomaly, not the coupling inference. [24] does not support the gapless statement for the transverse phases. [49], [50], [51] could not be opened.

## 7. Methods

Dilatometry and ultrasound are adequately resolved and hysteresis checks are a strength. Gaps: no cell-background or alignment statement, boundary-aligned interpolation, no model uncertainty on the coupling, no a-axis data, no data statement.

## 8. What would settle the open questions

1. Strain dependence of J1 and D along b (spectroscopy under uniaxial stress, or ab initio). No finding is Critical; this is the most decisive.
2. Temperature sweeps at fixed fields, and both geometries re-measured with verified alignment.
3. ΔL versus M plot with residuals on matched conditions.
4. Specific heat in the spin-flop and fan phases.
5. a-axis dilatometry and a measured bulk modulus of Cs2CoBr4.
6. A field-dependent calculation of the c33 bond susceptibilities.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: whole phase diagram from lattice probes | established in part |
| B-03: elongation tracks magnetization | established in part |
| E-02: single-bond J4 explanation | established in part |
| E-09: kinks and magnons with fixed distortion | established in part |
| F-01: coupling 0.10(1) GPa^-1 | established in part |
| F-02: joint ultrasound and striction quantification | established in part |
| F-04: somewhat smaller than Bloch's law | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Striction correction | 1 | Supported | none | High |
| A-02 | Dilatometer resolution | 1 | Supported | none | Medium |
| A-03 | J4 value | 1 | Supported | none | High |
| B-01 | Phase diagram from lattice probes | 2 | Partially Supported | Major | High |
| B-02 | Monotonic b-axis elongation | 1 | Supported | none | High |
| B-03 | Elongation tracks magnetization | 2 | Partially Supported | Major | Medium |
| B-04 | Small c-axis response | 1 | Supported | none | High |
| B-05 | Anomalies in both geometries | 2 | Partially Supported | Minor | High |
| B-06 | Transverse versus chain striction | 1 | Partially Supported | Minor | High |
| C-01 | c22 kinks | 1 | Partially Supported | Minor | Medium |
| C-02 | c33 features | 1 | Supported | none | High |
| C-03 | Phase diagram from ultrasound | 2 | Partially Supported | Major | High |
| C-04 | Néel ordering anomaly | 1 | Supported | none | High |
| C-05 | Broad attenuation peak | 1 | Partially Supported | Minor | Medium |
| C-06 | Coupling versus Cs2CuCl4 | 2 | Partially Supported | Minor | Medium |
| C-07 | Attenuation by phase | 1 | Supported | none | High |
| D-01 | Hysteresis | 2 | Supported | none | Medium |
| D-02 | SDW-UUD without hysteresis | 1 | Supported | none | High |
| D-03 | Discontinuity confirmed | 2 | Partially Supported | Minor | Medium |
| D-04 | Lattice reinforcement | 2 | Unsupported | Minor | Medium |
| D-05 | Discontinuities and hysteresis | 1 | Supported | none | Medium |
| E-01 | Thermodynamic relation | 1 | Supported | none | High |
| E-02 | Single-bond J4 explanation | 2 | Partially Supported | Major | Medium |
| E-03 | Localized kinks | 2 | Unsupported | Minor | Medium |
| E-04 | Kink magnetization | 1 | Partially Supported | Minor | High |
| E-05 | Correlator formulas | 1 | Supported | none | High |
| E-06 | Model-data agreement | 2 | Partially Supported | Minor | High |
| E-07 | Fixed distortion per magnon | 2 | Partially Supported | Minor | Medium |
| E-08 | Gapless transverse phases | 2 | Unsupported | Major | High |
| E-09 | Kink and magnon interpretation | 2 | Partially Supported | Major | Medium |
| E-10 | Mean field accounts for kinks | 2 | Partially Supported | Minor | High |
| E-11 | DTN comparison | 1 | Supported | none | Medium |
| F-01 | Value of the coupling | 2 | Partially Supported | Major | Medium |
| F-02 | Joint ultrasound-striction analysis | 2 | Partially Supported | Major | Medium |
| F-03 | Volume derivative and Bloch | 2 | Partially Supported | Major | Medium |
| F-04 | Smaller than Bloch law | 2 | Partially Supported | Major | Medium |
| F-05 | Bound on susceptibility term | 1 | Supported | none | High |
| F-06 | Large curvature | 2 | Partially Supported | Minor | Medium |
| F-07 | No J4 trace along c | 2 | Unsupported | Minor | High |
| F-08 | c33 softening mechanism | 2 | Unsupported | Minor | Medium |
| F-09 | Doublet admixture | 2 | Unsupported | Minor | Medium |
| F-10 | DTN velocity comparison | 1 | Supported | none | High |
| F-11 | Cs2CuCl4 volume derivative | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Facheris et al., Magnetic field-induced phases and spin Hamiltonian in Cs2CoBr4, Phys. Rev. B 109, 104433 (2024) | full_text | confirmed |
| C-002 | Povarov et al., Magnetization plateaux cascade in the frustrated quantum antiferromagnet Cs2CoBr4, Phys. Rev. Research 2, 043384 (2020) | full_text | confirmed |
| C-003 | Halati et al., Zeeman ladders in frustrated XYZ spin chains, arXiv:2508.17834 (2025) | full_text | confirmed |
| C-004 | Zapf et al., Direct measurement of spin correlations using magnetostriction, Phys. Rev. B 77, 020404(R) (2008) | full_text | confirmed |
| C-005 | Chiatti et al., Character of magnetic excitations in a quasi-one-dimensional antiferromagnet near the quantum critical points, Phys. Rev. B 78, 094406 (2008) | full_text | confirmed |
| C-006 | Cong et al., Magneto-acoustic study near the quantum critical point of Cs2CuCl4, J. Appl. Phys. 120, 142113 (2016) | full_text | confirmed |
| C-007 | Thallapaka et al., Magneto-structural properties of Cs2CuCl4-xBrx, Phys. Status Solidi B 256, 1900044 (2019) | full_text | confirmed |
| C-008 | Xu et al., High-pressure studies of Cs2CuCl4 and Cs2CoCl4 by X-ray diffraction methods, J. Solid State Chem. 153, 212 (2000) | metadata | unverified |
| C-009 | Nataf et al., Volume and pressure dependences of the electronic, vibrational, and crystal structures of Cs2CoCl4, Phys. Rev. B 95, 014110 (2017) | metadata | unverified |
| C-010 | Facheris et al., Spin density wave versus fractional magnetization plateau in a triangular antiferromagnet, Phys. Rev. Lett. 129, 087201 (2022) | full_text | confirmed |
| C-011 | Bloch, The 10/3 law for the volume dependence of superexchange, J. Phys. Chem. Solids 27, 881 (1966) | metadata | unverified |

## Appendix C: Limits of this review

- [49], [50], [51] were not read; only records were confirmed (the Cu-chloride modulus was confirmed through [52]).
- Preprint versions were read for the journal references opened.
- Values from figures were read by eye from 300 dpi crops; no digitization or raw data.
- Exact-diagonalization numbers are reviewer estimates on small clusters without interladder coupling.
- No supplementary material exists; data were not available.
- Claims in groups A-F were judged by one model in one context; Phase 7 was done separately.
