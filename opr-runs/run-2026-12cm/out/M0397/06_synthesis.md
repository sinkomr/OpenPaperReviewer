# Review of "Shear-Banding Driven by Dynamic Associations in Soft Particle Glasses"

| | |
|---|---|
| Paper | arXiv:2611.36270v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares jammed microgel suspensions with and without short hydrophobic "stickers". The central experimental contrast holds: the sticky glass has a thermally activated relaxation (about 49 kJ/mol), a much higher high-frequency modulus, and a flow curve with a stress plateau in which velocimetry shows wall slip and two flow regions, while the matched repulsive glass flows homogeneously. Several statements are stronger than the data. The crossover to repulsive-like behaviour below the relaxation frequency is very broad; double yielding above it is shown weakly; banding is imaged at only two rates whose band values do not sit at the plateau ends; and the model is not compared with the data, rests on a linearization used outside its range, and is plotted with the repulsive stress evaluated at the wrong shear rates. The most important reason for caution is that the mechanism and its quantitative description are supported qualitatively, not tested.

**In plain language.** Tiny soft gel beads packed together become a paste. Giving the beads sticky ends that let go after a few seconds changes how the paste flows, and at some speeds parts of it move much faster than others. The experiments show this clearly, but the mathematical explanation is rougher than the paper suggests.

## 2. What the paper establishes

- Matched microgels with and without stickers have similar size (A-01) and the sticker effect appears mainly in the jammed state (B-01, B-03).
- The sticky glass shows a two-step storage modulus and loss peak absent in the control (C-01, C-02), much higher high-frequency modulus (C-06), a fitted low-frequency modulus equal to the repulsive one (C-04), and an Arrhenius relaxation time (C-07, C-08, C-11, C-12).
- Simple yielding well below ω0 and two-step yielding near ω0 (D-01, D-02).
- The repulsive glass flows with linear, slip-free profiles (E-01); the sticky glass has a stress plateau (E-02) with slip at onset (E-07) and two flow regions at 40 and 60 s⁻¹ (E-08). The plateau moves with concentration and collapses approximately when scaled by G+ and τ0 (E-10, E-11).
- Transient bonds can produce banding (F-05), and the model's non-monotonicity survives the corrections below (F-02). Other supported points: G-01, G-04.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Below ω0 the sticky glass is not yet like the repulsive one (C-05)

At C = 15 mg/g, 4 to 40 times below ω0 ≈ 0.42 rad/s, the sticky glass has about 2 to 3 times the storage modulus and 7 to 12 times the loss modulus of the repulsive glass (Fig. 3A). Only the extrapolated plateau G− matches. The paper's yielding test is closer: at C = 8 mg/g and 0.02 rad/s the storage modulus and yield strain match, with the loss modulus still about twice as large (Figs. 4A, S3). The claim therefore holds for yielding far below ω0 but not for the linear spectrum just below it. Spectra to lower frequency, or time–temperature superposition, would show where the two converge.

#### I-2: Double yielding above ω0 is weakly shown (D-03)

The single frequency above ω0 (25 rad/s, C = 8 mg/g, Fig. 4C) shows one stress break and one G″ peak. The first step rests on G″ starting to rise, which the text puts near 0.2; in the figure the rise is smooth from about 0.03. The clear two-step response is at ω ≈ ω0 (Fig. 4B).

#### I-3: The high-rate branch and homogeneity are not established (E-03, E-04)

The stress is still about 40% above the repulsive one near 2.4×10³ s⁻¹ and 15 to 30% above between 6×10³ and 2×10⁴ s⁻¹ (Fig. 5A), falling to about 10% at 5×10⁴ s⁻¹. These data exceed the 10³ s⁻¹ maximum stated in §II.B. No velocimetry exists above 60 s⁻¹, so homogeneous flow at high rate and complete disruption of associations are inferences. Homogeneity below the onset rate is shown.

#### I-4: Classical gradient banding is not demonstrated (E-09)

On a plateau from about 3 to 700 s⁻¹, the measured band rates are about 10 and 130–230 s⁻¹, both inside the plateau. The lever rule of the classical scenario places them at its ends [C-001]; the same review notes that wall slip can cause departures, and slip is present here near the onset. Banding at 40 and 60 s⁻¹ is observed; that it is a permanent gradient-banding instability along the whole plateau (§IV) is not shown. Time-resolved velocimetry at several rates would decide.

#### I-5: The onset scaling with 1/τ0 is tested over a narrow range (E-12)

τ0 varies only from 2 to 3 s across the concentrations, and imaging was done at one concentration and temperature. The collapse in Fig. 5E at γ̇τ0 ≈ 1 is consistent with the claim but cannot separate it from another rate that varies little with concentration. The paper's own temperature series changes τ0 by about 25 times; flow measurements at those temperatures would test the claim directly.

#### I-6: The model is qualitative and its approximation is uncontrolled (F-01, F-04)

The linearization of Eq. 9 is applied where f/f0 approaches 1. The paper calls the solution approximate and Fig. 6B schematic, but then matches its peak to the measured 0.7 G+ and calls the description universal. Solving Eq. 9 without linearizing, with the other assumptions unchanged and α = 0.05, raises the maximum stress from 0.67 G+ at γ̇τ ≈ 5 to 1.6 G+ at γ̇τ ≈ 35. The curve is still non-monotonic, so the mechanism survives, but the agreement depends on the approximation and on a hand-set α (about 0.3 would be needed with the unapproximated law). No model curve is laid over data; at 10⁻³ to 10⁻² s⁻¹ the model is about 2 to 3 times below the measured stress.

![Recomputed model curves](figures/model_recomputed.png)

*Recomputed by this review from the paper's Eqs. 9–13 and its repulsive-stress formula (not a reproduction of a figure). Black reproduces Fig. 6B; blue uses the formula at the stated rate; red solves Eq. 9 without linearizing.*

## 4. Minor and cosmetic points

- **Creep data (E-05):** both stress-controlled sets skip most of the plateau, but Fig. S5 (195–230 Pa giving 550–900 s⁻¹) disagrees with the stars of Fig. 5A (250–300 Pa at 3.5–4 s⁻¹), and the S5 high states fall inside regime II, about 20% below the rate-controlled stress. State which runs are plotted, with repeats.
- **Model figures (F-03):** the stated peak holds, but Figs. 6B and S6 evaluate σe at γ̇ = γ̇τ·τ instead of γ̇τ/τ. Corrected, σmax is unchanged (0.67 G+), σmin falls from 0.37 to 0.21 G+, and the upturn moves toward the measured one.
- Local and macroscopic stresses in regime I differ by about 20 to 30% although the text says they coincide (E-06).
- Eq. 2 has a sign error (as printed G* does not reduce to G−); η0 and η∞ are swapped in the sentence before Eq. 1; the α = 1 and α = 10 legend colours in Fig. S6 appear swapped; "22 methylene units" with a methyl end is written -C22H45-.
- Jamming concentration is given as about 3–4, 5.3 and "close to" 6 mg/g (B-02, C-03).
- SAXS overlap covers only the common q range and does not locate the stickers (A-02, A-03, A-04).
- Energy per methylene from one chain length (C-09); other concentrations' activation energies not shown (C-10).
- First-yield mechanism (D-04), slip as dissipation route (E-13), the general statement on attractive yield stress fluids (G-02).
- Chemistry tuning rests on a thesis not examined (G-03, Cannot Evaluate).
- References: [39] lacks title and identifier; [66] year (1993 given, record 1996); [10] page range; [23] first-author spelling; "[3030]".

## 6. References

[30], [50], [39] support their use; [32], [55] and [61] support it in part; [48] could not be assessed for the per-methylene value from its abstract. [39] appears to be arXiv:2611.26150 (Yao, Mari, Martens), which itself draws on the present authors' group data, so it is not an independent experimental confirmation.

## 7. Methods

Sound: matched repulsive control; velocimetry showing its homogeneity; sandblasted or roughened surfaces; Arrhenius series. Gaps: flow-curve protocol and repeats; rate range; limited velocimetry; single-frequency LAOS per regime; model approximation and comparison; no measured sticker content or location; data only on request.

## 8. What would settle the open questions

No finding is Critical. In order of weight:
1. Time-resolved velocimetry at five or more plateau rates, with band rates, fractions and slip, on repeated loadings.
2. Flow curves and velocimetry at three temperatures spanning a decade or more in τ0.
3. The geometry and protocol above 10³ s⁻¹, and velocimetry or a gap test there.
4. Numerical solution of Eq. 9, corrected Figs. 6B and S6, and an overlay on the data.
5. SAOS to lower frequency and LAOS at several frequencies above ω0.
6. Reconciliation of Fig. S5 with Fig. 5A on one loading.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: two plateaus, high elasticity | established |
| C-05: repulsive-like below ω0 | established in part |
| C-06: associations dominate high frequency | established |
| C-11: activated sticker relaxation | established |
| D-03: double yielding above ω0 | established in part |
| E-02: stress plateau | established |
| E-03: high-rate stress coincides, associations disrupted | established in part |
| E-04: homogeneous outside intermediate rates | established in part |
| E-09: plateau is shear banding | established in part |
| E-12: onset set by 1/τ0 | established in part |
| F-04: universal model description | established in part |
| F-05: finite lifetime allows banding | established |
| G-04: associations strongly alter rheology | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Swollen sizes comparable | 1 | Supported | none | Medium |
| A-02 | Same microstructure from SAXS | 1 | Partially Supported | Minor | Medium |
| A-03 | Stickers are at the surface | 2 | Unsupported | Minor | Medium |
| A-04 | Loops very unlikely | 2 | Partially Supported | Minor | Medium |
| B-01 | Liquid–solid transition | 1 | Supported | none | High |
| B-02 | Viscosity divergence concentration | 1 | Partially Supported | Minor | High |
| B-03 | Short-ranged interactions below jamming | 1 | Supported | none | Medium |
| C-01 | Two plateaus and a loss maximum | 1 | Supported | none | High |
| C-02 | Havriliak–Negami description | 1 | Supported | none | High |
| C-03 | No intermediate relaxation below 6 mg/g | 1 | Partially Supported | Minor | Medium |
| C-04 | G− equals repulsive modulus | 1 | Supported | none | Medium |
| C-05 | Repulsive-like below ω0 | 2 | Partially Supported | Major | Medium |
| C-06 | Associations raise high-frequency modulus | 1 | Supported | none | High |
| C-07 | τ0 rises weakly with concentration | 1 | Supported | none | High |
| C-08 | Arrhenius relaxation time | 1 | Supported | none | High |
| C-09 | 1 kBT per methylene | 1 | Partially Supported | Minor | Medium |
| C-10 | Same activation energy at other concentrations | 1 | Unsupported | Minor | High |
| C-11 | Associations set the thermally activated relaxation | 2 | Supported | none | Medium |
| C-12 | Micromechanical theory of LVE | 1 | Supported | none | Medium |
| D-01 | Simple yielding below ω0 | 1 | Supported | none | High |
| D-02 | Two-step yielding near ω0 | 1 | Supported | none | High |
| D-03 | Double yielding above ω0 | 2 | Partially Supported | Major | High |
| D-04 | Origin of first yield point | 2 | Partially Supported | Minor | Medium |
| E-01 | Repulsive glass flows homogeneously | 1 | Supported | none | High |
| E-02 | Three regimes with a plateau | 2 | Supported | none | High |
| E-03 | High-rate stress coincides with repulsive | 2 | Partially Supported | Major | Medium |
| E-04 | Homogeneous at low and high rates | 2 | Partially Supported | Major | High |
| E-05 | Creep cannot reach the plateau | 2 | Partially Supported | Minor | High |
| E-06 | Local and macroscopic data coincide in regime I | 1 | Contradicted | Minor | High |
| E-07 | Slip at the onset, negligible later | 2 | Supported | none | High |
| E-08 | Two bands on the plateau | 2 | Supported | none | Medium |
| E-09 | Plateau is gradient banding | 2 | Partially Supported | Major | Medium |
| E-10 | Trend with concentration | 1 | Supported | none | High |
| E-11 | Master curve and 0.7 G+ | 2 | Supported | none | Medium |
| E-12 | Onset set by the association time | 2 | Partially Supported | Major | Medium |
| E-13 | Wall slip as alternative dissipation | 2 | Unsupported | Minor | Medium |
| F-01 | Analytic solution by linearization | 2 | Unsupported | Major | High |
| F-02 | Non-monotonic S-shaped flow curve | 1 | Supported | none | High |
| F-03 | Model curve at C = 15 | 1 | Partially Supported | Minor | High |
| F-04 | Universal description | 2 | Partially Supported | Major | High |
| F-05 | Finite lifetime allows banding | 2 | Supported | none | Medium |
| G-01 | Static attraction flows homogeneously | 1 | Supported | none | Medium |
| G-02 | Yield stress fluids need a critical rate | 1 | Partially Supported | Minor | Medium |
| G-03 | Other stickers tune the frequency | 2 | Cannot Evaluate | Minor | Low |
| G-04 | New routes to tune rheology | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Divoux, Fardin, Manneville, Lerouge, Shear Banding of Complex Fluids, Annu. Rev. Fluid Mech. 48, 81-103 (2016) | full_text | confirmed |
| C-002 | Yao, Mari, Martens, Attraction kinetics controls permanent shear banding in particulate dispersions, arXiv (2026) | full_text | confirmed |
| C-003 | Chaudhuri, Berthier, Bocquet, Inhomogeneous shear flows in soft jammed materials with tunable attractive forces, Phys. Rev. E 85, 021503 (2012) | full_text | confirmed |
| C-004 | Irani, Chaudhuri, Heussinger, Athermal rheology of weakly attractive soft particles, Phys. Rev. E 94, 052608 (2016) | full_text | corrected |
| C-005 | Annable, Buscall, Ettelaie, Whittlestone, The rheology of solutions of associating polymers, J. Rheol. 37, 695-726 (1993) | abstract | confirmed |
| C-006 | Shahmohammadi, Bonnecaze, Linear viscoelastic properties of adhesive soft particle glasses, J. Rheol. 65, 463-475 (2021) | abstract | confirmed |
| C-007 | Yankah, Alrashdan, Cloitre, Khabaz, Microstructure, microscopic dynamics, and rheology of jammed soft particles with attractive interactions, Soft Matter 22, 5876-5889 (2026) | abstract | confirmed |
| C-008 | Ovarlez, Rodts, Chateau, Coussot, Phenomenology and physical origin of shear localization and shear banding in complex fluids, Rheol. Acta 48, 831-844 (2009) | full_text | confirmed |
| C-009 | Michel, Appell, Molino, Kieffer, Porte, Unstable flow and nonmonotonic flow curves of transient networks, J. Rheol. 45, 1465-1477 (2001) | full_text | confirmed |
| C-010 | Spenley, Cates, McLeish, Nonlinear rheology of wormlike micelles, Phys. Rev. Lett. 71, 939-942 (1993) | abstract | confirmed |
| C-011 | Pham, Petekidis, Vlassopoulos, Egelhaaf, Poon, Pusey, Yielding behavior of repulsion- and attraction-dominated colloidal glasses, J. Rheol. 52, 649-676 (2008) | abstract | confirmed |
| C-012 | Koumakis, Petekidis, Two step yielding in attractive colloids: transition from gels to attractive glasses, Soft Matter 7, 2456 (2011) | abstract | confirmed |
| C-013 | Irani, Chaudhuri, Heussinger, Impact of attractive interactions on the rheology of dense athermal particles, Phys. Rev. Lett. 112, 188303 (2014) | full_text | confirmed |

## Appendix C: Limits of this review

- Abstract only: [33], [48], [50], [52], [53], [56]. Repository copies on hal.science and repositories.lib.utexas.edu were blocked by the network policy. [4], [10], [54] were not opened and no finding rests on them.
- Open preprints were read in place of published versions for [30], [32], [55], [61], [65], [31].
- References [41], [43], [44] and the thesis [38] were not opened.
- Values read from figures carry about ±10% (stress) and ±0.1 decade (rates).
- "All" refers to the sources in Appendix B. The reference-form points (record mismatches and the [10] page range) rest on registry records, not on opened sources.
- Raw data were not available.
