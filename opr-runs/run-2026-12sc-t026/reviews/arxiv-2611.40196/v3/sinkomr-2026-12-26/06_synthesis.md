# Review of "Decoupled symmetries of phase coherence and pairing in Eu-doped infinite-layer nickelates"

| | |
|---|---|
| Paper | arXiv:2611.40196v3 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Version note: v3 has no Methods, Extended Data or Supplementary Information, although it cites them. Methods and Extended Data are taken here from v1 of the same preprint, whose main text and main figures match v3, and are marked "v1". Supplementary Figures S1–S8 were not available.

## 1. Summary

The paper reports angle-resolved transport on an eight-terminal Sm–Ca–Eu nickelate disc. It finds twofold patterns in the normal-state slope A1, in the zero-resistance temperature and in the α = 3 "BKT" temperature, and a mainly fourfold switching current, and concludes that phase coherence and pairing have different in-plane symmetries, the former imprinted by the strange metal. The measured angular patterns are clear and mutually consistent for the low-current data. The decoupling conclusion is not established. The single most important reason: the two orthogonal currents enter through separate narrow lead pairs, and a current limit where either pair meets the disc would give a fourfold switching current with maxima near 47°, close to much of the measured pattern with only its two axis values as input. So the fourfold result need not be depairing or pairing. Separately, the α = 3 temperature lies where the resistance is still finite and cannot be a direction-dependent BKT stiffness.

**In plain language.** The authors pushed current through a small disc of superconductor in different directions. They argue that two properties of the superconductor have different shapes depending on direction. One of those shapes may come from how the wires are attached to the disc, not from the material. The other is real as a measurement, but it may not mean what it is said to mean.

## 2. What the paper establishes

- Low-current transport is clearly twofold: α(φ) (B-01), the α = 3 temperature (B-02), Tc,0 (D-02), with a common axis (D-03); the onset temperature changes very little (D-01).
- R(T) is close to linear from 110 to 300 K (E-01), and A1 is a clean twofold function, stable against the fit window (E-02), sharing the axis of the low-current quantities with opposite sign (E-03).
- The switching current has a dominant fourfold component (C-01, C-07), with a sharp step to a flat branch (C-04).
- Low-duty-cycle pulsing limits heat build-up between pulses (A-03).
- The geometric-mean rule for an anisotropic 2D condensate is correct (F-07), and the general caution that transport anisotropy need not reflect pairing symmetry is sound (F-02).
- The cited tunnelling comparison is reported correctly (F-09); no earlier direction-resolved stiffness-and-gap comparison was found in a limited search (F-10).

The method of fitting many directions on one device, showing raw dV/dI for every angle (v1) and testing the A1 fit window are done well.

## 3. Main problems

### 3.1 Critical

#### I-1: The fourfold "depairing" response is not separated from the lead geometry (C-03, F-01, E-05)

*Established from the paper (v1 ED Fig. 1):* Ix = I0 sin φ and Iy = I0 cos φ flow through separate 10 µm leads into a 20 µm disc.

*Derivation.* At 650 µA a 10 µm × 10 nm lead carries 6.5×10⁹ A/m²; the disc is twice as wide, so the combined current there is less dense. The voltage contacts are separate from the current leads, so a lead that turns normal by itself would not be seen; the limit has to act where each lead meets the disc, or spread from the lead into it. Then switching occurs at I0 = min(Iy,c/|cos φ|, Ix,c/|sin φ|). This has four maxima, at arctan(Ix,c/Iy,c) ≈ 47° and mirrors.

*Calculation.* With Iy,c and Ix,c set to the measured 0° and 90° values, the model matches the digitised 2 K data within 17 µA rms for directions within 30° of a lead axis, against 45 µA for an isotropic Ic (23–28 µA at 4–8 K). The two lead pairs differ by about 9 %, which gives the twofold part of Ic.

*Limit of the model.* It overshoots at 45° (about 920 µA against 820 µA), so it is not the whole account. It is a hypothesis, not a proof. The paper's replies (a normal-state-like branch after switching, the temperature law, a fourfold sample 2) do not exclude it: switching that spreads from a mouth gives the same branch, the law cannot be tested on the data shown, and a second device of the same design shares its geometry. Independently of the model, no current map or magnitude comparison supports the depairing reading. It would be falsified if a device patterned at 45° to the crystal axes, or current through the diagonal pairs, gave a pattern that stays with the crystal rather than the leads.

![Digitised critical current against the two-lead-pair limit](figures/ic_lead_limit.png)

*Compare positions of the four maxima and the values near 0° and 90°. Points digitised from v1 Extended Data Fig. 7i-l of Xu et al., arXiv:2611.40196v1; lines are this review's model. Redrawn.*

*Further problem.* GL depairing current depends on the stiffness [C-001, C-002]. A stiffness ratio of 1.32 should give about a 1.15 ratio in Ic with its maximum on the stiff axis (C-08); the observed twofold part has the opposite sign.

With the fourfold side unestablished, the decoupling (F-01) and the selective imprint on stiffness rather than pairing (E-05) do not stand. E-05 also lacks a test of causation: an earlier study of related films found the superconducting and normal-state axes different [C-003].

### 3.2 Major

#### I-2: The twofold quantity is a transport threshold, not a directional phase stiffness (B-03, B-05, B-06)

Fig. 3d shows the resistance still above 1 % of normal at the reported TBKT: Tc,0 is about 10.6 and 7.4 K, TBKT about 14.2 and 10.8 K, at 0° and 90°. In v1 ED Fig. 6e these TBKT values sit at about the 15 % (0°) and 5 % (90°) criteria. In a homogeneous 2D film an anisotropic stiffness gives one BKT temperature set by (JxJy)^1/2 (derivation in B-03), which the paper's own p. 7 states. Js = 2kTBKT/π per direction therefore is not a stiffness tensor component. Inhomogeneity can give nonlinear I–V without BKT physics [C-004]. No measurement separates the claimed stiffness anisotropy from the resistive anisotropy (B-06). What survives: low-current transport and vortex activation energies are twofold. An inductive or microwave two-axis measurement would settle it.

#### I-3: The resistive criteria do not locate the anisotropy in coherence rather than pairing (D-04)

Growth of anisotropy toward zero resistance is what an anisotropically connected conductor does (v1 ED Fig. 3b shows ΔR/R0 rising toward 1). A resistive onset is not a probe of pairing symmetry.

#### I-4: Depairing is neither shown by the temperature law nor by the other arguments (C-05, C-06, C-08)

Data at 2–8 K cannot test the law: the paper's form with Tc = 33 K, or the full interpolation with Tc = 25 K, both give the measured ratio of about 0.91. The fits are in an unavailable figure. The Fig. 4d values (schematic) fall from about 720 µA at 4 K to 510 µA at 19 K, far more slowly than the law. The measured current density, 0.65 MA/cm², lies between estimates of 0.4 and 5 MA/cm² from the paper's two stiffness values with an assumed ξ = 4 nm, so magnitude does not decide.

#### I-5: "No correspondence with depairing" (E-04)

No linear anticorrelation exists, as the paper says. But Fig. 4f shows a clear arch, and Ic correlates with the shape of A1 at r ≈ +0.5. A fourfold function cannot correlate linearly with a twofold one, so the absence of a linear anticorrelation is automatic for that part. The selectivity drawn from it therefore needs narrowing.

#### I-6: Energy-scale conclusions (F-03, F-04, F-05)

No zero-temperature stiffness is reported that yields Tc/TF = 0.049–0.098; the needed Js(0) is 16–32 K, against 7–9 K (BKT) and 100–150 K (TAFF). The BCS–BEC inference and the two-energy-scale conclusion rest on this and on I-1.

#### I-7: The two-source method does not establish a uniform J(φ) (A-02)

The sum of two source currents rotates; in nonlinear and switching regimes the device responds to two separate lead currents.

## 4. Minor and cosmetic points

- The 0.1° is a source-programming resolution (A-01).
- Film composition is unmeasured; v1 gives Eu 0.34 for the precursor against 0.20 in the text (A-04).
- TAFF and BKT stiffness differ by 11–22 times; only normalised plots are compared (B-04).
- Ic minima are deepest at 0°/180°, not 90° (C-02).
- "Routinely taken as evidence of gap structure alone" cites one study that does consider mass anisotropy (F-12).
- Stripe texture, low-Tc explanation and "brand-new paradigm" go beyond the data (F-06, F-08, F-11).
- Tc,onset is 25 K in v1 ED Figs. 2 and 6a,b and about 20 K in Fig. 3d. v1 ED Fig. 8f and ED Fig. 7i disagree on the angle dependence of Ic at 2 K.
- The text cites Fig. 1i, which does not exist (panel g is meant); ref. 3 prints "TI2Ba2CuO6+δ".
- Fig. 4e plots more points than the 12 directions v1 says are common to A1 and TBKT.
- No uncertainties on TBKT, Tc or Ic.

## 6. References

Cho et al. supports its use. Kunchur supports depairing as a concept and pulsed methods, not this identification. Zhang et al. (preprint read) supports in part and in fact argues that critical current depends on stiffness. The earlier Xu et al. study (preprint read) reports misaligned normal and superconducting axes, which the paper does not mention. Venditti et al., not cited, shows that nonlinear I–V can come from inhomogeneity. Refs. 27, 34–36, 38, 41 and 43–45 were not opened.

## 7. Methods

Sound: linear-response tensor measurement, A1 fits and their window test, low-duty-cycle pulsing, full angle coverage. Gaps: current distribution in the nonlinear regime, BKT tests, depairing tests, correlation analysis, and a posted version without its Methods.

## 8. What would settle the open questions

The first two form the smallest set for the Critical issue.

1. A device rotated 45° to the crystal axes, or current through the diagonal pairs, on the same film.
2. Narrow bridges at 0°, 45° and 90° with Ic(T) to Tc and a comparison with jd from measured λ and ξ.
3. A two-axis inductive or microwave stiffness measurement.
4. Low-current R(T) below the quoted TBKT along both axes, and a Halperin–Nelson test.
5. Several devices in which the A1 axis differs, to test whether the other axes follow.
6. A complete version with Methods, Supplementary Figures, Js(0) and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: twofold phase stiffness | established in part (twofold low-current thresholds, not a stiffness) |
| C-03: near-C4 depairing response | not established |
| D-01: onset temperature nearly isotropic | established |
| D-02: Tc,0 strongly twofold | established |
| D-04: anisotropy lies in coherence, not pairing | established in part |
| E-03: A1 linearly anticorrelated with stiffness | established |
| E-04: no correspondence with depairing | established in part |
| E-05: strange metal selectively imprints on stiffness | not established |
| F-01: symmetry decoupling | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 0.1° vector-current method | 1 | Partially Supported | Minor | High |
| A-02 | current direction rotated 0–360° | 2 | Partially Supported | Major | Medium |
| A-03 | short pulses limit heating | 1 | Supported |  | Medium |
| A-04 | film composition Eu 0.20 | 1 | Unsupported | Minor | Medium |
| B-01 | α(φ) anisotropic below 20 K | 1 | Supported |  | High |
| B-02 | TBKT(φ) twofold | 2 | Supported |  | High |
| B-03 | C2 global phase-ordering boundary | 2 | Unsupported | Major | Medium |
| B-04 | TAFF agrees with BKT | 2 | Partially Supported | Minor | High |
| B-05 | twofold BKT-derived stiffness | 2 | Partially Supported | Major | Medium |
| B-06 | not a resistance anisotropy rewritten | 2 | Unsupported | Major | Medium |
| C-01 | Ic mainly fourfold | 2 | Supported |  | High |
| C-02 | Ic maxima 45°, minima 90° | 1 | Partially Supported | Minor | High |
| C-03 | near-C4 depairing boundary | 3 | Unsupported | Critical | Medium |
| C-04 | switching to normal state | 1 | Supported |  | Medium |
| C-05 | GL depairing T law | 2 | Unsupported | Major | Medium |
| C-06 | depairing-limited origin | 2 | Unsupported | Major | Medium |
| C-07 | harmonic weights | 2 | Supported |  | Medium |
| C-08 | depairing current measures pairing | 2 | Partially Supported | Major | High |
| D-01 | Tc,onset nearly isotropic | 1 | Supported |  | High |
| D-02 | Tc,0 strongly twofold | 1 | Supported |  | High |
| D-03 | TBKT follows Tc,0 | 2 | Supported |  | High |
| D-04 | anisotropy is in coherence, not pairing | 2 | Partially Supported | Major | Medium |
| E-01 | n close to 1 | 1 | Supported |  | High |
| E-02 | A1(φ) twofold | 1 | Supported |  | High |
| E-03 | A1 anticorrelated with stiffness | 2 | Supported |  | High |
| E-04 | no correspondence with depairing | 2 | Partially Supported | Major | High |
| E-05 | strange metal selectively imprints stiffness | 3 | Unsupported | Critical | Medium |
| F-01 | symmetry decoupling established | 3 | Unsupported | Critical | Medium |
| F-02 | transport anisotropy need not reflect pairing | 1 | Supported |  | High |
| F-03 | Tc/TF = 0.049–0.098 | 2 | Unsupported | Major | High |
| F-04 | BCS–BEC crossover, strong correlation | 2 | Unsupported | Major | Medium |
| F-05 | two energy scales | 2 | Unsupported | Major | Medium |
| F-06 | stripe-like texture | 3 | Unsupported | Minor | High |
| F-07 | Tc set by geometric-mean stiffness | 1 | Supported |  | High |
| F-08 | low Tc from poor coherence | 3 | Unsupported | Minor | Medium |
| F-09 | prior STM comparison | 1 | Supported |  | Medium |
| F-10 | no prior symmetry-resolved comparison | 2 | Supported |  | Low |
| F-11 | brand-new paradigm | 3 | Unsupported | Minor | Medium |
| F-12 | routinely read as gap structure | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kunchur 2019 (preprint) | full_text | confirmed |
| C-002 | Zhang et al. (preprint) | full_text | confirmed |
| C-003 | Xu et al. 2025 (preprint) | full_text | confirmed |
| C-004 | Venditti et al. 2019 (preprint) | full_text | confirmed |
| C-005 | Cho et al. 2019 (preprint) | full_text | confirmed |
| C-006 | Chen et al. 2022 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figures and Notes (S1–S8), including the Ic(T) fits and sample 2, were not available.
- Methods and Extended Data come from v1; the authors may have withdrawn or changed them in v3.
- All five sources read were preprints; published versions were not opened.
- Ref. 27 (angle-resolved method) and the BKT and depairing classics (34–36, 38, 41) were not opened.
- Values were digitised from raster figures (about ±2 µA for Extended Data Fig. 7; ±0.3 K for temperatures).
- The lead-limit model is an idealisation with no current-flow simulation.
- The novelty search was short. No raw data were available.
