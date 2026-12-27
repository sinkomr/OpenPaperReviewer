# Review of "Two-Dimensional Magnetic Order with Vanishing Interlayer Coherence in a Spin-1 Triangular-Lattice Antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2612.03536, v1 |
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

The paper reports that the spin-1 triangular magnet Rb2Ni(SeO3)2 orders near 6 K with a three-sublattice pattern in each layer and no coherence between layers. The transition, the static internal fields, the wave vector (1/3,1/3,0) and rod-like scattering along c are established. Conventional 3D order is ruled out and a layer-disordered 120° model describes the powder data. The stronger reading, zero interlayer coherence caused by wider layer spacing, is established only in part: short interlayer correlation is shown, a zero is not, and the causal comparison with the K compound is not supported. The most important reason is that no measurement or fit puts a tight bound on the interlayer correlation length.

**In plain language.** The material's magnetic atoms sit in stacked sheets. Each sheet settles into a regular pattern at low temperature, and neighbouring sheets appear to do so largely independently. The data do not show that the sheets are completely independent, or why.

## 2. What the paper establishes

- The crystal structure, lattice expansion relative to the K compound and low mosaic spread (A-01 to A-05).
- A hump near 7 K and a sharp anomaly at 6.2 K in heat capacity, the latter removed by 7 T (B-01, B-02, E-05), and Weiss temperatures large compared with TN (B-08).
- Static internal fields below about 6 K from zero-field and transverse-field µSR (C-01, C-04).
- A magnetic wave vector (1/3,1/3,0), a powder line shape consistent with well-correlated layers, and weak, featureless scattering along L with raw data shown (D-01, D-03, D-04, D-05).
- Failure of conventional 3D order to explain the powder data, and an adequate one-parameter layer-disordered fit, though not a unique one (D-06, D-07).
- The analytic powder profile (D-09), which this review re-derived at its key steps, and an ordered moment consistent with S = 1 (D-10).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Interlayer coherence is bounded only loosely (D-08)

The data rule out conventional 3D long-range order (D-06), and a one-parameter layer-disordered fit describes the powder pattern (D-07). Neither shows that the correlation is zero. The L scan spans ±0.3 reciprocal units (±0.098 Å⁻¹), and the paper says the length cannot be determined from it (p.6). A correlation between neighbouring layers only, peaked at L = 0, would repeat every 3 reciprocal units and vary by less than about 10% over that window (review estimate). No finite-length stacking model or tilted moment plane was compared, and no goodness of fit is given. The title, abstract and conclusion nevertheless state vanishing coherence. Resolution: long L scans with stated resolution, and fits with finite stacking correlation.

#### I-2: The explanation in terms of layer spacing is not supported (E-02, E-03, E-04)

The conclusion contrasts the compound with K2Ni(SeO3)2, said to have coherent order. The cited neutron study reports long-range order there, but its elastic map shows rods along L, which it attributes to inelastic scattering in the energy window, and it calls the system quasi-2D [C-002]. The thermodynamic study's abstract reports no stacking measurement [C-003]. This review also finds that for ABC stacking the three nearest-neighbour interlayer exchange fields of a commensurate 120° state cancel (phases 2π/3, 0, −2π/3), so weak coherence need not come from the spacing. Nothing measures interlayer coupling, so the 0.9 K between hump and transition cannot be assigned to it. Resolution: K and Rb crystals measured alike, and an estimate of further-neighbour interlayer couplings.

#### I-3: Stacking faults are excluded without a specific test (E-01)

The paper says the 2D state needs neither site mixing nor stacking faults. The ordered average-structure refinements argue against gross disorder, but no diffuse scattering or microscopy is reported, occupancies are given without errors, and the neutron and muon powder was ground from crystals. One of the papers cited in the same sentence found no site mixing by Rietveld analysis and still a partial stacking fault by electron diffraction, in NiGa2S4 [C-006]. Resolution: diffuse X-ray or electron microscopy and refined occupancies.

#### I-4: The sign of the anisotropy is disputed by the cited concurrent study (B-09)

The paper reports weak easy-plane anisotropy and uses it to motivate in-plane spins. Reference [46] reports easy-axis anisotropy on the same compound [C-001]; the paper cites it without saying so. The paper's two samples do favour easy-plane but differ from each other by as much as the anisotropy, and [46] has its own calibration uncertainty. If easy-axis is right, spin planes containing c must be tried in the powder fit, since Eq. 4 assumes in-plane spins. Resolution: ESR or torque on these crystals.

#### I-5: µSR does not resolve a separate 7 K scale (C-03)

The magnetic fraction is one step centred at 6.07 K, with about 20% at 6.25 K, 6% at 6.5 K and baseline at 7 K; zero-field relaxation is also enhanced at 6.25-6.5 K. That supports some magnetism just above 6.2 K, which a small spread of TN would also give. Resolution: dynamic relaxation analysis and points between 6.3 and 7.5 K.

#### I-6: "Model platform" inherits these limits (E-06)

A frustrated spin-1 magnet with short interlayer correlation is established. A clean model of decoupled layers awaits I-1, I-3 and I-4.

## 4. Minor and cosmetic points

- B-03: the entropy rests on a lattice fit that assumes no magnetic heat capacity at 70-170 K.
- B-04: single-ion anisotropy large enough for a 28 K maximum (|D| ≈ 60-75 K) conflicts with the Weiss-temperature difference, which gives |D| of about 31 K if exchange is isotropic (review derivation).
- B-06, B-07: χ0 is not reported; implied values are about −2.6e-4 (ab) and −8.7e-4 (c) emu/mol, and measured χ at 300 K differs by about 30% despite "nearly isotropic".
- B-10, B-11: susceptibility maxima are mostly 8.5-10 K, not 7-8 K; the 6 K derivative peak is clear only for H‖c.
- C-02: Vmag is at baseline at 7 K.
- D-02: the FWHM of 0.077 is in units of a*, not of the plotted H (0.044); no resolution is given.
- D-11: the 1.52 Å⁻¹ feature is too weak to test the line shape.
- E-07, E-08 (cosmetic): refs [39, 40] concern spin liquids; refs [44, 45] give one NiGa2S4 instance of a stacking fault, thin support for "commonly discussed".

## 6. References

[46] confirms the two heat-capacity features and similar Weiss temperatures, with TN = 6.6 K, but reports the opposite anisotropy. [34] supports long-range order, quasi-2D correlations and in-plane 120° order in the K compound, not demonstrated coherent stacking. [33], [35], [36], [39], [40], [44], [45] were read as abstracts only; [36] supports its use; [33], [35], [39], [40], [45] support it in part; [44] could not be judged on stacking faults. Other records match except [31], not confirmed.

## 7. Methods

Sound: raw neutron scans shown with a 20 K reference, combined wTF and ZF µSR, an analytic powder profile, agreement of TN across probes to a few tenths of a kelvin. Gaps: no χ0, no resolution, no goodness of fit for magnetic models, narrow model set, no disorder test, undefined Samples A and B, data only on request.

## 8. What would settle the open questions

1. Long (1/3,1/3,L) scans with stated resolution on Rb and K crystals, giving interlayer lengths (I-1, I-2).
2. Powder and single-crystal fits with tilted moment planes and finite stacking correlation, with R factors (I-1, I-4).
3. A disorder test: diffuse X-ray or microscopy (I-3).
4. ESR or torque for the anisotropy sign (I-4).
5. µSR dynamics between 6 and 10 K (I-5).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Quasi-static order below TN | established |
| C-03: µSR support for separated scales | established in part |
| D-01: Propagation vector | established |
| D-03: In-plane order | established |
| D-04: Weak diffuse scattering along L | established |
| D-06: 3D models fail | established |
| D-07: Layer-disordered model describes data | established |
| D-08: Vanishing interlayer coherence | established in part |
| E-05: Thermodynamic scales | established |
| E-06: Model platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Space group and isostructure | 1 | Supported | none | High |
| A-02 | No structural transition to 1.5 K | 1 | Supported | none | Medium |
| A-03 | Triangular layers and Ni-Ni distances | 1 | Supported | none | High |
| A-04 | Lattice expansion relative to K | 1 | Supported | none | Medium |
| A-05 | Crystal quality | 1 | Supported | none | High |
| B-01 | Two heat-capacity anomalies | 1 | Supported | none | High |
| B-02 | Field dependence | 1 | Supported | none | High |
| B-03 | Magnetic entropy | 2 | Partially Supported | Minor | Medium |
| B-04 | Single-ion origin of the 28 K maximum | 2 | Unsupported | Minor | Medium |
| B-05 | Power law below TN | 2 | Supported | none | Medium |
| B-06 | Curie-Weiss moments and temperatures | 2 | Partially Supported | Minor | Medium |
| B-07 | Isotropy of the paramagnetic response | 2 | Partially Supported | Minor | Medium |
| B-08 | Frustration parameters | 2 | Supported | none | High |
| B-09 | Weak easy-plane anisotropy | 2 | Partially Supported | Major | Medium |
| B-10 | Broad susceptibility maximum | 1 | Partially Supported | Minor | High |
| B-11 | Derivative peaks | 1 | Partially Supported | Minor | Medium |
| B-12 | Precedents for broad anomalies | 1 | Supported | none | Medium |
| C-01 | Quasi-static order below TN | 2 | Supported | none | High |
| C-02 | Onset below 7 K in µSR | 2 | Partially Supported | Minor | Medium |
| C-03 | µSR support for separated scales | 2 | Partially Supported | Major | Medium |
| C-04 | Fitted fields and slow relaxation | 1 | Supported | none | Medium |
| D-01 | Propagation vector | 2 | Supported | none | High |
| D-02 | In-plane peak width | 1 | Partially Supported | Minor | High |
| D-03 | In-plane order | 2 | Supported | none | Medium |
| D-04 | Weak diffuse scattering along L | 2 | Supported | none | High |
| D-05 | Short interlayer correlation length | 2 | Supported | none | Medium |
| D-06 | 3D models fail | 2 | Supported | none | Medium |
| D-07 | Layer-disordered model describes data | 3 | Supported | none | Medium |
| D-08 | Vanishing interlayer coherence | 3 | Partially Supported | Major | Medium |
| D-09 | Powder profile formula | 2 | Supported | none | High |
| D-10 | Ordered moment | 2 | Supported | none | Medium |
| D-11 | Shape reproduced without tuning | 2 | Partially Supported | Minor | Medium |
| E-01 | No site mixing or stacking faults needed | 2 | Partially Supported | Major | Medium |
| E-02 | K2Ni has coherent order | 2 | Partially Supported | Major | Medium |
| E-03 | Spacing suppresses interlayer correlation | 2 | Unsupported | Major | Medium |
| E-04 | Roles of intralayer and interlayer interactions | 2 | Unsupported | Major | Medium |
| E-05 | Thermodynamic scales | 2 | Supported | none | Medium |
| E-06 | Model platform | 2 | Partially Supported | Major | Medium |
| E-07 | 120° state cited as well established | 1 | Partially Supported | Cosmetic | Medium |
| E-08 | Stacking faults in van der Waals magnets | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gui et al. (arXiv:2610.21154) | full_text | confirmed |
| C-002 | Kim et al. (arXiv:2602.24212) | full_text | confirmed |
| C-003 | Li et al. (doi:10.1021/acs.cgd.3c00386) | abstract | confirmed |
| C-004 | Takatsu et al. (doi:10.1103/PhysRevB.79.104424) | abstract | confirmed |
| C-005 | Tokiwa et al. (doi:10.1103/PhysRevB.73.134414) | abstract | confirmed |
| C-006 | Nambu et al. (doi:10.1103/PhysRevB.79.214108) | abstract | corrected |
| C-007 | Nakatsuji et al. (doi:10.1126/science.1114727) | abstract | confirmed |
| C-008 | Bieri et al. (doi:10.1103/PhysRevB.86.224409) | abstract | confirmed |
| C-009 | Zhu et al. (doi:10.1103/PhysRevLett.120.207203) | abstract | confirmed |
| C-012 | Mugiraneza and Hallas (doi:10.1038/s42005-022-00853-y) | full_text | confirmed |
| C-013 | Warren (doi:10.1103/PhysRev.59.693) | abstract | confirmed |
| C-014 | Rodriguez-Carvajal (doi:10.1016/0921-4526(93)90108-I) | metadata | unverified |
| C-015 | Suter and Wojek (doi:10.1016/j.phpro.2012.04.042) | abstract | unverified |

## Appendix C: Limits of this review

- Raw data were not available; values were read from figures.
- The Rietveld refinements and µSR fits were not repeated.
- Refs [33], [35], [36], [39], [40], [44], [45] were read as abstracts only; the journal version of [34] was not opened; [31] was not confirmed.
- Two checklist benchmarks (C-014, C-015) are unverified and are used only as judgement.
- Estimates marked as review derivations should be checked by a specialist.
