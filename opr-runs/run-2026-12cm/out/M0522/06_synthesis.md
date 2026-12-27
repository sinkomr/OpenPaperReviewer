# Review of "A Cantilever-Based Method for Probing Adhesion Force and Kinetic Detachment Energy in Cohesive Granular Materials"

| | |
|---|---|
| Paper | arXiv:2611.18021v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a glass-beam cantilever that measures the pull-off force between two grains, and uses a stiffer beam as a catapult to find how fast a stuck pair must be stopped before one grain flies off. It applies both to polymer-coated silica, wet beads and soft PEHA particles. The force measurements largely hold, as does the main empirical result: in the coated beads the force levels off near 65 nm of coating while the launch energy keeps rising, and across materials the two quantities do not rank alike. The main weaknesses are these. The reported "minimum" detachment energy is a mean energy loss, with about a third of detachments below the corresponding velocity. "Fundamental" decoupling and "equally critical" go further than the measurements. The energy ratio of two orders of magnitude leans on one poorly resolved point. Smaller problems affect the work-of-adhesion estimate, the appendix model and two calibration curves.

**In plain language.** The instrument works and shows that how hard you must pull two sticky grains apart does not tell you how hard you must jolt them apart. The paper's number for the jolt is a typical value, not the smallest one. Why the two differ, and which matters more for a powder, is not yet shown.

## 2. What the paper establishes

- Pull-off force distributions for coated beads, with a zero-force population at 15 nm and a plateau from 65 nm (C-01, C-03), from 50 pairs per batch (A-06); the two bead sizes follow one curve to about 12 % (C-04).
- At 65 nm coating, pull-off force is insensitive to repeats and contact time, and roughly to speed and load, over the tested ranges (B-01, B-04; narrower forms of B-02, B-03).
- Replicate soft beams agree (A-03) and the instrument operates from 75 µm to 3 mm grains (A-05).
- Launch energy rises well beyond the coating thickness at which force saturates (D-08); the three materials separate clearly in launch velocity (F-03) and rank differently in force (F-01).
- The relative force width falls with coating (C-08), the zero-force population and Gaussian-like shapes are visible (C-01), and post-impact velocity rises from a finite impact velocity (D-05).
- The method with both modes works (F-07). The model's threshold rises with coating thickness for every cutoff tried (E-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The detachment energy is a mean loss, not the minimum (D-01, D-02)

§4 defines E_detach as the minimum kinetic energy for detachment and obtains v0 from v_f = √(v_i² − v0²). In Fig. 5b, 12 of 35 detachments at 34 nm, 10 of 29 at 65 nm and 11 of 30 at 110 nm occur below v0, the lowest at 40 % of it. At 65 and 110 nm some shots above v0 stay attached. The fitted values equal the root mean of v_i² − v_f², so they measure a typical energy loss. §4.2 notes the wide dispersion, but the definition is kept. The error bars do not match the stated velocity uncertainties, particle masses are not given, and release helped by fibre rebound is not tested. What stands: a characteristic dynamic detachment energy that separates coatings and materials. Detach probability against v_i, a stated quantile and the masses would resolve it.

![Fig. 5b: detachments to the left of each dashed threshold](figures/fig5b.png)

*Filled symbols are detachments; many lie left of the dashed curve of the same colour. From Fig. 5b of Lajeunesse et al., arXiv:2611.18021v1; CC BY-NC-ND 4.0; cropped.*

#### I-2: "Fundamental decoupling" and "equally critical" go beyond the data (F-05, F-06)

The data show that E is not a single function of F in these samples. Force is measured at 20 µm/s, energy at 0.1 to 4 m/s, and the interaction range is unmeasured, so rate and range can produce the difference. No flow or bulk property is measured, so the relative importance of the two quantities is untested. What stands: quasi-static pull-off force does not predict the launch energy, and both may be worth measuring.

#### I-3: "Over two orders of magnitude" rests on one poorly resolved point (F-04)

With every point of Fig. 6c, force spans a factor of 5.5 and energy about 130, as the conclusion says. The energy ratio above 100 needs the 15 nm coated point (0.08 nJ), whose error bar exceeds its value and whose shots are not shown. From the 34 nm coating up, energy spans a factor of about 70. For the three materials compared in Fig. 6a,b (coated at 34 nm), force spans 2.5 and energy 70. What stands: a wide range, securely of nearly two orders.

## 4. Minor and cosmetic points

- **Work of adhesion and dissipation (E-01, E-02).** F_c × b ≈ 10⁻¹² J takes the coating thickness as the interaction range, but a liquid bridge holds well beyond it [C-001]. The paper's capillary law (D.11), integrated to 25 µm (this review's choice), gives 1.5 to 3.6 × 10⁻¹¹ J, and a rupture estimate [C-002] about 10⁻¹⁰ J at 65 nm, against a measured 6 × 10⁻¹⁰ J. The "1000 times" should read roughly 2 to 40 times. Most of the energy at 65 nm and above is still beyond static capillarity, so §4.3's suggestion survives in weaker form; the mechanism is not identified.

- **Bridge model (E-04, E-05).** In Eqs. (D.13) the capillary force falls as 1/L, so without a rupture criterion every trajectory eventually turns back, and the threshold depends on run length: for 110 nm, 0.34 m/s at 1 ms, 0.50 at 10 ms, 0.61 at 50 ms. A 15–20 ms window reproduces Fig. D.11d to about 10 %, but none is stated. Panels D.11a–c put the separatrix at V0 = 7 (0.16 m/s at 110 nm), unlike panel d (0.55 m/s). The claimed order-of-magnitude agreement holds for any of these cutoffs. These integrations are this review's own, with 199 µm grains of 2500 kg/m³.

- **Calibration (A-02).** Slopes of 14.25, 1.85, 0.76 and 0.10 N/m are shown where Eq. (1), with the modulus fixed by the soft beam, gives 4.7, 2.0, 0.23 and 0.095. The red line reads 780 µN at zero deflection. The soft beam used for most forces is consistent, so no reported result changes. Which labels are wrong cannot be told.

![Fig. 1c: calibration lines](figures/fig1c.png)

*Compare the red and blue slopes (ratio about 140; the labelled geometries give 50). From Fig. 1c of Lajeunesse et al., arXiv:2611.18021v1; CC BY-NC-ND 4.0; cropped.*

- Fig. 2c spans 0.005–0.5 mm/s, not 0.01–1 (B-03); load independence holds only to about ±25 % (B-02).
- B is 28 nm in the text and 80 nm in the Fig. 3 caption (C-05); 100/110 nm and 196/199 µm differ between text and figures.
- Error bars and stated Δv disagree (D-07); a continuous increase of E is not resolved above 110 nm (D-09).
- The fibre rebounds after impact (D-03); the example free-fall acceleration is 8.9 m/s² (D-04); plotted shots number 36–46 per coating, not over 50 (D-06).
- γ = 16 mN/m against 24 reported for [29] by a review (C-06); roughness and asperity explanations are untested (C-07, C-09); heterogeneity as the source of the width is asserted (C-02).
- The force range is demonstrated as about 0.5–200 µN with changing zoom (A-04); no indentation data for PEHA (A-01).
- Surface tension explains the wet shift only in part (F-02); the bridge mechanism is unresolved (E-03); related critical energies for wet impacts exist (F-08).
- Cosmetic: "50100 g" in App. A; [22] appears to be a misnumbered citation (not checked).

## 6. References

[29], [28] and [10] match their records but their text could not be opened; what is said about [29] here comes from a review [C-001]. No opened source contradicts the paper's main results. Wet-impact critical-energy work [C-002] is relevant and uncited.

## 7. Methods

Sound: two-grain pull-off with protocol tests and 50 pairs; direct high-speed imaging of launches; synthesis and coating described. Gaps: calibration labelling, threshold definition and uncertainty, masses, preload and dwell before launch, rate matching, model cutoff, data availability.

## 8. What would settle the open questions

No finding is Critical. In order of value:

1. Detach probability against v_i with attached shots, masses and raw data for all materials and coatings, including 15 nm (I-1, I-3).
2. Force–separation curves from 20 µm/s upward, integrated to rupture (I-2, E-02).
3. A flow test on materials matched in force but not in energy (I-2).
4. A corrected calibration table, and the model code with its rupture criterion and parameters per panel.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: particle sizes 100 µm to a few mm | established |
| A-06: many pairs for statistics | established |
| C-03: force saturates with coating | established |
| C-04: two sizes collapse | established |
| D-01: force and detachment energy both obtained | established in part |
| D-08: energy grows beyond saturation | established |
| F-03: ordering of launch energies | established |
| F-04: factor 5 and two orders | established in part |
| F-05: fundamental decoupling | established in part |
| F-06: both equally critical | established in part |
| F-07: cantilever with catapult mode | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | PEHA modulus | 1 | Cannot Evaluate | Minor | High |
| A-02 | Calibration against beam theory | 1 | Contradicted | Minor | High |
| A-03 | Beam-to-beam reproducibility | 1 | Supported | none | Medium |
| A-04 | Force range 0.2–200 µN | 1 | Partially Supported | Minor | High |
| A-05 | Particle-size range | 1 | Supported | none | Medium |
| A-06 | Many particle pairs | 1 | Supported | none | High |
| B-01 | Repeated contacts | 1 | Supported | none | High |
| B-02 | Independence of normal load | 1 | Partially Supported | Minor | Medium |
| B-03 | Pulling-speed range | 1 | Partially Supported | Minor | High |
| B-04 | Contact time | 1 | Supported | none | High |
| C-01 | Force distributions | 1 | Supported | none | High |
| C-02 | Meaning of the width | 2 | Unsupported | Minor | High |
| C-03 | Force saturation | 1 | Supported | none | High |
| C-04 | Collapse of two sizes | 1 | Supported | none | Medium |
| C-05 | Fitted γ and B | 1 | Partially Supported | Minor | High |
| C-06 | Agreement of γ with PDMS and [29] | 1 | Partially Supported | Minor | Medium |
| C-07 | Roughness explains B | 2 | Unsupported | Minor | Medium |
| C-08 | Relative width | 1 | Supported | none | High |
| C-09 | Asperity filling | 2 | Partially Supported | Minor | Medium |
| D-01 | Force and detachment energy from one instrument | 2 | Partially Supported | Major | High |
| D-02 | v0 as minimum velocity | 2 | Contradicted | Major | High |
| D-03 | Abrupt stop | 1 | Partially Supported | Minor | Medium |
| D-04 | Free fall after release | 1 | Partially Supported | Minor | Medium |
| D-05 | Onset and rise of v_f | 1 | Supported | none | High |
| D-06 | Number of shots | 1 | Partially Supported | Minor | Medium |
| D-07 | Velocity uncertainty | 1 | Contradicted | Minor | High |
| D-08 | Energy rises beyond force saturation | 2 | Supported | none | Medium |
| D-09 | Continuous increase at every b | 2 | Partially Supported | Minor | High |
| E-01 | Work of adhesion estimate | 2 | Contradicted | Minor | Medium |
| E-02 | Dissipation dominates | 2 | Partially Supported | Minor | Medium |
| E-03 | Film stretching and breaking | 2 | Unsupported | Minor | High |
| E-04 | Indefinite escape in the model | 1 | Contradicted | Minor | High |
| E-05 | Model reproduces the threshold | 2 | Partially Supported | Minor | High |
| E-06 | Trend with thickness | 1 | Supported | none | Medium |
| F-01 | Ordering of forces | 1 | Supported | none | High |
| F-02 | Surface tension and wet force | 1 | Partially Supported | Minor | Medium |
| F-03 | Ordering of launch velocities | 1 | Supported | none | High |
| F-04 | Spread of force and energy | 2 | Partially Supported | Major | High |
| F-05 | Force–energy decoupling | 2 | Partially Supported | Major | Medium |
| F-06 | Both equally critical | 2 | Partially Supported | Major | High |
| F-07 | Method with a catapult mode | 2 | Supported | none | Low |
| F-08 | Energy not yet documented | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sharma and Sauret, review of cohesive granular models | full_text | confirmed |
| C-002 | Gollwitzer et al., restitution of wet particles | full_text | confirmed |
| C-003 | Gans et al. 2020 [29] | metadata | unverified |
| C-004 | LaMarche et al. 2021 [28] | metadata | unverified |
| C-005 | Pitois et al. 2000 [10] | metadata | unverified |

## Appendix C: Limits of this review

- [29], [28] and [10] were not read: the repository hosts were refused by the session's network settings. Other references were not checked.
- The journal version listed on arXiv (Powder Technology) was not opened.
- No raw data or code were provided; values were read from the PDF's vector graphics or from rendered figures.
- The model integrations are this review's own implementation, not the authors' code.
- One web search for prior catapult-type methods failed, so novelty was checked only partly.
- The statements attributed to [29] rest on a secondary source.
