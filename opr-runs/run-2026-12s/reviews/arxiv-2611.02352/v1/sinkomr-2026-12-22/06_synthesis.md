# Review of "Imaging the Current Distribution in Superconducting Transition-Edge Sensors with Scanning SQUID Microscopy"

| | |
|---|---|
| Paper | arXiv:2611.02352v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images two MoAu transition-edge sensors under voltage bias with a scanning SQUID, mapping both the local diamagnetic response and, by inverting the magnetic field, the current. The six headline claims stand at the qualitative level at which they are written: superconducting regions retreat with bias, current paths move with them, and contact position with magnetic self-screening sends the zero-resistance current down one edge. No Critical or Major problem was found. The main cautions are that the current maps are less reliable than they look where the signal is weak, that the stated AC drive does not match the plotted bands, and that a few statements (an hourglass current path, uniform spreading, the cause of an inward shift) are stronger than the images settle.

**In plain language.** These sensors detect tiny amounts of heat using a superconductor held partway to losing superconductivity. The researchers took pictures of where current flows inside two of them and saw that the route changes as the operating point changes. The broad picture is well shown; some fine details are not.

## 2. What the paper establishes

- Imaging of susceptibility and current in two biased designs (E-01, E-10, A-01). The reconstructed line currents are of the size the measured TES current requires, and the operating points quoted in %Rn follow from the I-V curves (A-04, A-05).
- Square device: a right-edge current path at zero resistance that spreads into the bilayer in the transition (B-01, B-03, B-06, B-08), with a London model reproducing the edge concentration qualitatively (B-07, E-07). The temperature series, with no narrow edge line above the bilayer transition and a clear one below it, is a useful control.
- Meander device: current follows the serpentine low in the transition and leaves it higher up (C-02, C-03, C-04, C-05, C-06), and 10 µm gold fingers superconduct at 20 mK (D-01). The finger result has an internal control: the same places show no response at higher temperature and bias.
- Current paths track superconducting regions, and both depend on proximity and screening (B-04, B-10, C-08, E-02, E-08), which with earlier transport work supports their relevance to device design (E-03, E-05, E-06, E-09).
- The puzzle of finite resistance beside an apparently continuous superconducting path is reported with suitably open wording (B-11, B-12, C-09).

## 3. Main problems

No claim was judged Critical or Major.

## 4. Minor and cosmetic points

- **Current where there is no conductor (A-08).** Figs. 2k–l show current in the top-right corner, where the device photo shows no metal, at 0.3–0.4 of the panel maximum. No zero-current DC image is shown, so background cannot be told apart from an inversion artefact, although the background is said to be much smaller than the signal.
- **Splitting ratio (B-05).** |j| maxima (about 290, 95, 65, 54 A/m) follow I_TES (1.1, 0.41, 0.28, 0.22 mA), not I_TES/I_bias (1.0, 0.29, 0.14, 0.044).
- **AC amplitude (A-11, Contradicted).** The shaded bands in Figs. 3b and 1b are exactly 0.50 and 0.10 mA wide, twice the stated 250 µA and 50 µA peak-to-peak.
- **Hourglass current (B-09).** The 13 %Rn AC reconstruction places as much current outside the hourglass as inside, and noise alone yields organised loops (Fig. S5h).
- **"Relatively uniformly" at 68 %Rn (C-07).** A diffuse sheet crosses the middle, but the map is dominated by the lead strips.
- **Meander self-screening and inward shift (D-02, D-03).** Fig. 5 has no model of the meander. At the height of the shift the central finger reaches the edge (no Mo there) and the leads are separated, which the text does not consider beside the Au bank.
- **Tc (A-02, Cannot Evaluate; A-06).** No R(T) data; the meander's lower Tc is attributed without separating size and bank width.
- **Models "largely neglect" spatial variation (E-04).** The cited weak-link work treats position dependence, Usadel modelling of metal features exists and is not cited, and ref. 21 is about films for a different detector.
- **Fig. S7 caption (A-10, Contradicted).** It says 10 and 7 %Rn for the 45 and 13 %Rn rows.
- Refs. 1 and 2 list the same chapter; "Figs. and show" in S5 lacks numbers; Λ in Fig. S11 has no unit.

## 6. References

Ref. 26 supports the proximity interpretation and was measured at zero bias; ref. 25 supports the read-out method; ref. 17 supports its use and also reports a meander-to-uniform current crossover by 40 % Rn that parallels Fig. 4 and could be compared directly. Ref. 15 supports its use only in part, and ref. 21 does not support it.

## 7. Methods

Susceptibility imaging is adequate for locating superconducting regions, at a resolution set by the field coil. The inversion is credible for strong line currents, but its regularisation strength and scan height are not given and weak-signal maps show artefacts. The AC drive needs its amplitude corrected. %Rn values reproduce; Tc is undocumented. The London calculation is illustrative. One device per design was measured. Data are available on request only.

## 8. What would settle the open questions

No Critical finding needs resolving. In order of value:

1. Give σ and the scan height, show the maps at several σ, and invert a zero-current image.
2. State whether the AC values are amplitude or peak-to-peak and redraw or relabel the bands.
3. Forward-model flux for hourglass and uniform current against the 13 %Rn data.
4. Solve the London equation on the meander outline with a Λ estimated from δM.
5. Provide R(T) curves, correct the S7 caption and ref. 21, and deposit data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: direct imaging of response and current in two designs | established |
| E-02: current reconfigurations track superconducting regions | established |
| E-03: mesoscale variation matters for physics and design | established |
| E-07: lead geometry and screening concentrate current at an edge | established |
| E-08: screening and proximity-shaped regions influence current | established |
| E-10: DR reveals where current suppresses superconductivity | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Images map current and response | 1 | Supported | none | High |
| A-02 | Square Tc | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Hysteresis origin | 1 | Supported | none | Medium |
| A-04 | Square bias points | 1 | Supported | none | High |
| A-05 | Meander bias points | 1 | Supported | none | High |
| A-06 | Meander Tc reduction | 2 | Partially Supported | Minor | Medium |
| A-07 | Meander critical current | 1 | Supported | none | High |
| A-08 | DC background small | 1 | Partially Supported | Minor | Medium |
| A-09 | AC signal follows splitting ratio | 1 | Supported | none | Medium |
| A-10 | S7 bias labels | 1 | Contradicted | Cosmetic | High |
| A-11 | Meander AC amplitude | 1 | Contradicted | Minor | High |
| B-01 | Square superconducting at 0 %Rn | 1 | Supported | none | High |
| B-02 | Mo leads superconducting | 1 | Supported | none | High |
| B-03 | Bias-dependent DR pattern | 2 | Supported | none | High |
| B-04 | Proximity origin of pattern | 2 | Supported | none | Medium |
| B-05 | Flux and j track splitting ratio | 1 | Partially Supported | Minor | High |
| B-06 | Zero-resistance path | 2 | Supported | none | High |
| B-07 | London model reproduces distribution | 2 | Supported | none | Medium |
| B-08 | Spreading with resistance | 2 | Supported | none | Medium |
| B-09 | Hourglass current | 2 | Partially Supported | Minor | Medium |
| B-10 | Proximity shortens normal region | 2 | Supported | none | Medium |
| B-11 | Continuous path with resistance | 2 | Supported | none | Medium |
| B-12 | Origin of dissipation | 2 | Supported | none | Medium |
| C-01 | Meander DR at 0 %Rn | 1 | Supported | none | High |
| C-02 | Meander DR weakening | 2 | Supported | none | Medium |
| C-03 | Meander current confined | 2 | Supported | none | High |
| C-04 | Diagonal path across finger | 2 | Supported | none | Medium |
| C-05 | Current at 11 %Rn | 2 | Supported | none | High |
| C-06 | Split at 40 %Rn | 2 | Supported | none | Medium |
| C-07 | Uniform spread at 68 %Rn | 2 | Partially Supported | Minor | Medium |
| C-08 | Bilayer by leads stays superconducting | 2 | Supported | none | High |
| C-09 | Meander dissipation | 2 | Supported | none | Medium |
| D-01 | Au fingers superconduct | 2 | Supported | none | High |
| D-02 | Self-screening shapes current | 2 | Partially Supported | Minor | Medium |
| D-03 | Inward shift from Au bank | 2 | Partially Supported | Minor | Medium |
| D-04 | Invisible to transport | 2 | Supported | none | Medium |
| E-01 | Direct imaging of two designs | 2 | Supported | none | High |
| E-02 | Current tracks superconducting regions | 2 | Supported | none | Medium |
| E-03 | Importance of mesoscale variation | 2 | Supported | none | Medium |
| E-04 | Models neglect spatial variation | 2 | Partially Supported | Minor | Medium |
| E-05 | Possible effect on alpha and beta | 2 | Supported | none | Medium |
| E-06 | Lead configuration matters | 2 | Supported | none | Medium |
| E-07 | Lead geometry plus screening | 2 | Supported | none | Medium |
| E-08 | Screening and proximity influence current | 2 | Supported | none | Medium |
| E-09 | Wider fingers | 2 | Supported | none | Medium |
| E-10 | DR reveals suppression | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Swetz, Bennett, Irwin, Schmidt, Ullom, Current distribution and transition width in superconducting transition-edge sensors, Applied Physics Letters 101, 242603 (2012) | full_text | confirmed |
| C-002 | Sadleir et al., Longitudinal proximity effects in superconducting transition-edge sensors, Phys. Rev. Lett. 104, 047003 (2010) | full_text | confirmed |
| C-003 | Sadleir et al., Proximity effects and nonequilibrium superconductivity in transition-edge sensors, Phys. Rev. B 84, 184502 (2011) | full_text | confirmed |
| C-004 | Vissers et al., Proximity-coupled Ti/TiN multilayers for use in kinetic inductance detectors, Applied Physics Letters 102, 232603 (2013) | full_text | confirmed |
| C-005 | Kaczmarek et al., Imaging the superconducting proximity effect in S-S'-S transition edge sensors (2026) | full_text | confirmed |
| C-006 | Walker et al., Direct imaging of transition-edge sensors with scanning SQUID microscopy, IEEE Transactions on Applied Superconductivity (2025) | full_text | confirmed |
| C-007 | Harwin, Goldie, Withington, Modelling proximity effects in transition edge sensors to investigate the influence of lateral metal structures, Supercond. Sci. Technol. 30, 084001 (2017) | abstract | corrected |
| C-008 | Clement, Sethna, Nowack, Reconstruction of current densities from magnetic images by Bayesian Inference (2019) | none | removed |

## Appendix C: Limits of this review

- Values from plots and colour bars were read from rendered pages; no raw data or code were available.
- The inversion was not rerun and no London solution was computed.
- The paper's refs. 27, 30–32 and 37 were not checked; ref. 35's record lookup failed. Most background references were checked for record only or not at all. These are not sources the review relies on.
- Checklist items P-9, P-11 and P-12 rest partly on unverified judgement about standard practice.
- Every outside source the review relies on was opened; one (C-007) at abstract level only.
