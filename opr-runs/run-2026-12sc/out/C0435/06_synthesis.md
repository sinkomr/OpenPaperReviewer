# Review of "Domain wall motion in a polycrystalline vortex lattice"

| | |
|---|---|
| Paper | arXiv:2607.18592v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures current-driven vortex transport in a triangular array of Nb islands on Au and compares it with 1D and 2D molecular-vortex simulations. The measurements show depinning into flux flow, commensurability dips, and at f ≈ 0.20 a clear two-stage dV/dI curve against a single-stage one at f = 0.25. Two-stage depinning is observed at several non-dilute incommensurate fillings. The step from there to moving domain walls in a polycrystal is weaker: nothing measured is sensitive to domain walls or polycrystallinity, no glassy alternative is tested, and the simulations are not analysed for domains. That is the main reason. The smooth splitting from f = 1/6 is also not visible in the map, and the supplement's own tests show that transition currents depend on field history, contrary to one sentence.

**In plain language.** The experiment finds that, at some magnetic fields, the magnetic whirlpools in this device start moving in two stages rather than one. That observation is visible in the data. The explanation that they form crystal-like patches and slide along the boundaries is possible but has not been shown. The data also depend somewhat on how the field was applied, contrary to one sentence in the paper.

## 2. What the paper establishes

- Zero resistance below about 0.7 K, and current-driven depinning into a flux-flow regime with resistance linear in f at low filling (A-02, B-01, B-02).
- Commensurability dips near the expected fractions and dip-to-peak reversal at f = 1/2 (B-03, B-05).
- Two-stage depinning at incommensurate fillings, plainest as a plateau at f = 0.20 and visible in Fig. 2 at higher fillings (C-01, C-02); a single broad rise at f = 0.25 (C-03). Dilute fillings show one step, as p.5 states.
- No earlier direct evidence for interface-dominated vortex motion was found in the sources opened (E-05; low confidence, no systematic search).
- A second array with different spacing shows similar two-stage curves near f = 0.20–0.22 (supplement, Fig. S8a).
- A 1D model in which localized defects move before the lattice (D-02), and a history-dependent dissipation term from earlier work that removes the simulated peak (D-01).
- Method strengths: line cuts that show the plateau without any second derivative, and history tests shown in the supplement, including where they show a difference.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The smooth splitting from f = 1/6 is not visible (C-04)

At f = 0.20–0.21 Fig. 2 has a weak upper maximum (2.5–3 Ω/µA, ±1) at 3–4.5 µA. Toward f = 1/6 it fades into the 1.5–2 background: along a straight line from the narrow spike at f ≈ 0.175 to the marker at (0.21, 3.85 µA) the readout is 1.5–2.5 Ω/µA, and no ridge connects them. A faint bump near 2.4–3.5 µA at f = 0.186–0.195 is within the readout uncertainty. Line cuts and fitted peak positions at successive fillings would settle it.

![Low-field part of the measured d²V/dI² map](figures/fig2_low_field.png)

*What to look at: the region between the f = 1/6 spike and the red cross, where no bright branch runs from one to the other. From Fig. 2 of Durkin et al., arXiv:2607.18592v1; cropped and enlarged.*

#### I-2: The simulations do not show what is drawn from them (D-04, D-08)

No higher-disorder simulation is shown: the supplement varies lattice stiffness and describes the stiff, crowded case as quasiperiodic, not amorphous (D-04). The single snapshot pair in Fig. 4b has no domain identification, order parameter or velocity statistics (D-08). The supplement's "240 wells" does not match the roughly 190 vortices in the image at f = 0.2, which implies about 950 wells; 240 is close to the vortex number of such an array at f = 1/4, so it may be a wording slip. An order-parameter analysis, a disorder sweep and published code would settle these.

#### I-3: Domain walls in a polycrystal are compatible with the data but not identified (E-01, E-04)

The plateau is compatible with some vortices moving before the rest. It is equally compatible with isolated interstitial or vacancy hopping, channel flow, or edge-versus-bulk depinning, none of which is tested. In 1D the moving "walls" are point defects. The abstract's "demonstrate … interface physics over homogeneous glassy dynamics" holds only as a suggestion of defect-mediated motion, and the statement on p.7 of evidence for a polycrystalline structure rests on the unanalysed snapshot. Imaging under bias (the method of ref. [20]) would test it.

#### I-4: No glassy alternative is tested (E-02)

No glass model or diagnostic appears. Creep scaling, relaxation or noise measurements against a stated glass prediction are needed before the data can be said to favour walls over glassy motion.

## 4. Minor and cosmetic points

- 8.5 mT cannot be f = 0.525 for a 750 nm lattice; it is f = 1.0 (A-04, Contradicted). The f axis looks right from its dips, so the field value or the device description needs correcting.
- The critical currents attributed to [29] are not in its preprint, whose devices differ (A-03).
- History (B-07, Contradicted): Fig. S8(c) shows the f = 0.25 curve, on a different 550 nm device, changing by up to about −0.3 (values of order 0.3–0.5) with sweep direction, with a shifted depinning current, and S5 reports a shape change at f = 0.22 with field cooling. The sentence that the peaks and dips are independent of history needs rewording; the one-step and two-step behaviour persists. The Fig. 2 map repeated under several histories would show how much moves.
- The 2D map agrees only qualitatively with the data (D-05): a feature at 1/8 that the data lack, no 1/12 (stated), and a ratio of the two currents near f = 0.2 of about 2.5 against about 6.4 measured.
- The abstract's "at incommensurate fillings" omits the dilute exception that p.5 states, and the second stage at f = 0.20 is weak and unsaturated at 8 µA (C-01, Supported).
- "Direct evidence was lacking" (E-05, Supported) should not be read as saying this paper supplies direct evidence: transport and simulation are indirect about interfaces.
- The d²V/dI² ridge does not peak at f = 1/4, though the onset current does (B-04).
- Splitting below 1/6 is not apparent (C-05); the novelty of filling-dependent splitting conflicts with cited simulations (C-06); "interstitial" motion is not identified by transport (C-07).
- The cited source for history independence concerns field reversal (B-08).
- Two-step behaviour and defect width are correlated at only two stiffnesses (D-03, D-06); the missing 1/12 explanation is untested (D-07).
- Field detuning controls frustration, not quenched disorder (E-03); broader implications are asserted (E-06).
- Ref. [16], cited for peak reversals, is titled as a melting-thermodynamics study; it could not be opened (B-06).
- Supplement S4 cites Fig. S5 where S6 is meant; ref. [41] is a placeholder; S8 labels dV/dI "differential conductance".

## 6. References

[29], [28], [30], [31], [27], [25], [6], [26] and [20] were read as arXiv preprints. [28] and [30] support the theory they are cited for; [31] supports static domain walls, not their transport; [27] concerns thermally activated wall hopping in a linear-response regime. [40] (abstract only) concerns field reversal, not history. [16] and [42] could not be opened, and [24] only as an abstract.

## 7. Methods

Sound: four-point transport with a visible plateau in line cuts; a commensurate comparison; a second device and history tests shown; equations of the model written out. Gaps: derivative and smoothing procedure not given; no uncertainties; no field calibration; history not measured on the main device; simulation temperature and time step missing, non-Gaussian noise unexplained; no data or code.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Imaging of vortex motion under bias at f ≈ 0.2, or an equivalent spatially resolved probe.
2. Order-parameter and velocity-map analysis of the 2D simulation, with a quenched-disorder sweep and a comparison with a glass prediction.
3. Line cuts and fitted d²V/dI² peak positions against f, with raw I–V data.
4. The Fig. 2 map after field cooling and reversed sweeps on the same device.
5. A statement of device geometry and field calibration.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: two-step depinning at incommensurate fillings | established |
| C-03: commensurate fillings depin in one step | established |
| E-01: consistent with domain wall motion in a polycrystalline lattice | established in part |
| E-04: interface physics favoured over glassy dynamics | established in part |
| E-05: direct experimental evidence was lacking | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ti adhesion layer is not superconducting | 1 | Supported |  | Medium |
| A-02 | Array transition depends on spacing | 1 | Supported |  | Medium |
| A-03 | Currents stay below the critical currents | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Field to filling conversion | 1 | Contradicted | Minor | High |
| A-05 | Prior imaging by Φ0-MFM | 1 | Supported |  | High |
| B-01 | Current-driven pinned to flux-flow transition | 1 | Supported |  | High |
| B-02 | Flux-flow resistance linear in f | 1 | Supported |  | High |
| B-03 | Commensurate dips | 1 | Supported |  | Medium |
| B-04 | Higher depinning current at commensurate fillings | 1 | Partially Supported | Minor | Medium |
| B-05 | Peak reversal at f = 0.5 | 1 | Supported |  | High |
| B-06 | Prior reports of peak reversal | 1 | Supported |  | Medium |
| B-07 | Independence from field history | 2 | Contradicted | Minor | High |
| B-08 | Vortices reach energy minima at each field | 2 | Unsupported | Minor | Medium |
| C-01 | Two-step depinning at incommensurate fillings | 2 | Supported |  | Medium |
| C-02 | Plateau at f = 0.20 | 2 | Supported |  | High |
| C-03 | Commensurate fillings depin in one step | 1 | Supported |  | Medium |
| C-04 | Smooth splitting from f = 1/6 | 2 | Unsupported | Major | Medium |
| C-05 | Splittings from 1/4 and below 1/6 | 2 | Partially Supported | Minor | Medium |
| C-06 | Splitting not previously discussed | 2 | Contradicted | Minor | Medium |
| C-07 | Motion begins with interstitials | 2 | Unsupported | Minor | Medium |
| D-01 | History-dependent term removes the peak | 1 | Supported |  | High |
| D-02 | 1D model shows two steps | 1 | Supported |  | Medium |
| D-03 | Two steps go with well-defined defects | 2 | Partially Supported | Minor | Medium |
| D-04 | Higher disorder gives an amorphous single step | 2 | Unsupported | Major | Medium |
| D-05 | 2D simulation reproduces the data | 2 | Partially Supported | Minor | Medium |
| D-06 | Two-step clear above 1/6 | 2 | Partially Supported | Minor | Medium |
| D-07 | Missing 1/12 attributed to long-range interactions | 1 | Unsupported | Minor | Medium |
| D-08 | Motion along cracks between crystalline structures | 2 | Unsupported | Major | Medium |
| E-01 | Consistent with domain wall motion | 2 | Partially Supported | Major | Medium |
| E-02 | Rather than glassy dynamics | 2 | Unsupported | Major | Medium |
| E-03 | Disorder introduced controllably by field | 1 | Partially Supported | Minor | Medium |
| E-04 | Interface physics over glassy dynamics | 3 | Partially Supported | Major | Medium |
| E-05 | Direct experimental evidence was lacking | 2 | Supported |  | Low |
| E-06 | Broader implications | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Durkin, I. Mondragon-Shem, S. Eley, T. L. Hughes, N. Mason, History-dependent dissipative vortex dynamics in superconducting arrays, Phys. Rev. B 94, 024510 (2016) | full_text | confirmed |
| C-002 | C. Reichhardt, C. J. Olson, F. Nori, Dynamic Phases of Vortices in Superconductors with Periodic Pinning, Phys. Rev. Lett. 78, 2648 (1997) | full_text | confirmed |
| C-003 | A.-G. Penner, K. Flensberg, L. I. Glazman, F. von Oppen, Resistivity Tensor of Vortex-Lattice States in Josephson Junction Arrays, Phys. Rev. Lett. 131, 206001 (2023) | full_text | confirmed |
| C-004 | D. McDermott, J. Amelang, C. J. Olson Reichhardt, C. Reichhardt, Dynamic regimes for driven colloidal particles on a periodic substrate at commensurate and incommensurate fillings, Phys. Rev. E 88, 062301 (2013) | full_text | confirmed |
| C-005 | D. McDermott, J. Amelang, L. M. Lopatina, C. J. Olson Reichhardt, C. Reichhardt, Domain and stripe formation between hexagonal and square ordered fillings of colloidal particles on periodic pinning substrates, Soft Matter 9, 4607 (2013) | full_text | confirmed |
| C-006 | M. Lankhorst, N. Poccia, Symmetric dynamic behaviour of a superconducting proximity array with respect to field reversal, J. Phys.: Condens. Matter 29, 024003 (2016) | abstract | confirmed |
| C-007 | T. R. Naibert et al., Imaging and controlling vortex dynamics in mesoscopic superconductor-normal-metal-superconductor arrays, Phys. Rev. B 103, 224526 (2021) | full_text | confirmed |
| C-008 | N. Poccia et al., Critical behavior at a dynamic vortex insulator-to-metal transition, Science 349, 1202 (2015) | full_text | confirmed |
| C-010 | C. G. L. Bøttcher et al., Dynamical vortex transitions in a gate-tunable two-dimensional Josephson junction array, Phys. Rev. B 108, 134517 (2023) | full_text | confirmed |
| C-011 | M. Lankhorst et al., Scaling universality at the dynamic vortex Mott transition, Phys. Rev. B 97, 020504 (2018) | full_text | confirmed |
| C-012 | S. Eley, S. Gopalakrishnan, P. M. Goldbart, N. Mason, Dependence of global superconductivity on inter-island coupling in arrays of long SNS junctions, J. Phys.: Condens. Matter 25, 445701 (2013) | abstract | confirmed |
| C-013 | E. Zeldov et al., Thermodynamic observation of first-order vortex-lattice melting transition in Bi2Sr2CaCu2O8, Nature 375, 373 (1995) | metadata | unverified |
| C-014 | Y. Paltiel et al., Dynamic instabilities and memory effects in vortex matter, Nature 403, 398 (2000) | full_text | confirmed |
| C-015 | I. K. Dimitrov et al., Peak Effect in Polycrystalline Vortex Matter, Phys. Rev. Lett. 99, 047001 (2007) | abstract | corrected |
| C-016 | T. Bohlein, J. Mikhael, C. Bechinger, Observation of kinks and antikinks in colloidal monolayers driven across ordered surfaces, Nature Materials 11, 126 (2012) | metadata | unverified |
| C-017 | K. Harada et al., Direct Observation of Vortex Dynamics in Superconducting Films with Regular Arrays of Defects, Science 274, 1167 (1996) | abstract | confirmed |
| C-018 | C. D. Chen, P. Delsing, D. B. Haviland, Y. Harada, T. Claeson, Flux flow and vortex tunneling in two-dimensional arrays of small Josephson junctions, Phys. Rev. B 54, 9449 (1996) | abstract | confirmed |
| C-019 | K. Nagayoshi et al., Lateral Inverse Proximity Effect in Ti/Au Transition Edge Sensors, J. Low Temp. Phys. 209, 540 (2022) | metadata | unverified |
| C-020 | Correction for Reguzzoni et al. (notice on ref. [7]), Proc. Natl. Acad. Sci. 107, 5693 (2010) | metadata | unverified |

## Appendix C: Limits of this review

- References [16], [42], Bohlein et al. and the correction notice on ref. [7] were not opened beyond the record. Most other sources were read as preprints; published versions were not opened, including [29], on which A-03 rests.
- Fig. 2 values were inverted from the colour bar of the embedded image (about ±1 Ω/µA); no raw data were available.
- The vortex count in Fig. 4b comes from colour segmentation of the image.
- Simulations were not rerun.
- The earlier arXiv record named in the comments field (1708.03082) was not opened.
