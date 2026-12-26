# Review of "Large-deformation thermoviscoelastic constitutive response of an open-cell polymeric foam material"

| | |
|---|---|
| Paper | arXiv:2612.24793v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures an open-cell polyurethane foam in compression and tension from -20 to 50 °C and 0.01 to 1 /s, with DIC, DMA and cyclic tests, and fits a finite-strain viscoelastic model with a back stress to the compression data. The measurements largely stand: strong temperature and rate dependence, rate sensitivity that falls on cooling, compaction bands in compression, and falling lateral expansion. The model claims need narrowing. All twelve compression conditions were used to calibrate the model, so its agreement is a fit, not a prediction, with loading errors of about 15 to 90 % in places; and the absence of a rate effect on localization, and the mechanism drawn from it, rest on one test per condition. Smaller points: the sharp step at 0 °C in the temperature functions is not fixed by four temperatures, and the energy-dissipation statement has no numbers. Two statements in the text disagree with the paper's own figures.

**In plain language.** The tests show that this helmet foam gets much stiffer in the cold and somewhat stiffer when squeezed faster. A mathematical model was tuned until it follows those same tests reasonably well. The paper does not show that the model can predict conditions it was not tuned on, or other foams.

## 2. What the paper establishes

- Compression plateau stress varies about tenfold between -20 and 50 °C, with three closely overlapping specimens per condition (C-01, C-02).
- Rate sensitivity falls on cooling, in compression and tension (C-04, C-11). From Fig. 7 readings the plateau rate exponent goes from about 0.21 at 50 °C to 0.04 at -20 °C.
- Compression localizes into bands while tension stays nearly uniform (B-01), with heavier strain tails in the cold (B-04).
- Lateral response: compressive Poisson ratio falls from about 0.3 to 0.05; tensile values stay roughly constant (C-12, C-13).
- Cold specimens recover less during unloading and fail at smaller tensile strain (C-08, C-09); large-amplitude cycles show wide, asymmetric loops (D-02, D-03).
- DMA: storage modulus 0.07 to above 10 MPa; apparent Tg 45 to 68 °C (A-04, A-05, A-07).
- The equilibrium response is much softer than the rate-dependent part, shown by 24 h relaxation steps (E-02). Using those data as a check not used in fitting is good practice.
- The model ratio of bulk to shear modulus follows from the measured Poisson ratio (E-01), and the predecessor work is described correctly (F-01).
- A-01 and A-02 (density, temperature control) stand as routine statements.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Model agreement is in-sample and uneven (E-07, E-08, E-06, E-11)

Sec. 4.3 fits G_neq, G_back, m and G_eq at each temperature and then smooths them, and Fig. 14 compares the result with the same curves (the paper calls them fits). No condition is held out and no error measure is given. Readings from Fig. 14: the 28 °C, 1 /s plateau is about 15 % low and the peak near 0.1 strain nearly 40 % low; 50 °C densification at 0.01 /s is high by about 80 % at 0.85 strain; at 28 and 50 °C the two faster unloading curves reach zero stress 0.13 to 0.35 strain later than measured. The 0.01 /s and cold unloading curves match well. The overall shape, the ordering with temperature and rate, and the narrowing of the rate spread in the cold are reproduced, so "the calibrated model describes these curves approximately" holds. Predictive accuracy, and transfer to a "broad class" of foams from one material, are not shown. Related work validates on separate inhomogeneous experiments [C-001] [C-002]. The paper notes the missed stress peak, the gradual transition, sharp unloading transitions and non-unique parameters; the points above go beyond those.

![Model curves and data at four temperatures](figures/fig14_model_vs_data.png)

*Compare panel (a) at large strain and panel (b) in the plateau and unloading. From Fig. 14 of Sun et al., arXiv:2612.24793v1; cropped.*

#### I-2: No rate dependence of localization is not established (B-05)

One test per condition (Sec. 3.2). At -20 °C the Fig. 6d curves differ between rates, most at low strain, without a monotonic order; the high-strain tails differ less between rates than between -20 and 50 °C. The data show no consistent rate trend, which is weaker than no dependence. Replicates and a DIC noise floor are needed.

#### I-3: The polymer-state mechanism for localization is inferred (B-06)

It rests on I-2. The paper's own shift factors imply that two decades of rate act like roughly 12 °C near 0-28 °C, so a viscoelastic-state mechanism would predict a rate effect that this sampling could not resolve. Friction, buckling geometry and measurement noise are not excluded.

## 4. Minor and cosmetic points

- C-03 (Contradicted): the -20 °C plateaus at 1 and 0.1 /s are called nearly identical; Figs. 7a,b and 14d show about 430 against 370 kPa. The nearly identical pair is 0.1 and 0.01 /s.
- D-01 (Contradicted): "negligible strain-rate effects" at low frequency; Fig. 10 peak stresses at 28 and 40 °C fall two- to threefold from 1 to 0.01 Hz. It holds at -10 °C.
- E-04, E-05: the step at 0 °C is not determined by the data. Stress rises strongly between 28 and 0 °C, but nothing lies in between; recomputing Eqs. 4.5 and 4.22 with widths of 6 °C instead of 2.03 and 0.08 °C gives the same values at all four temperatures. The "glassy" and "rubbery" equilibrium moduli differ by only 1.6 times. The forms are interpolation through four points; the fitted G_neq and G_back curves miss their points by up to about 40 %.

![Per-temperature parameters and fitted functions](figures/figA16_temperature_fits.png)

*Note the steps in (a) and (d), with no data between 0 and 28 °C, and the misses in (b) and (c). From Fig. A.16 of Sun et al., arXiv:2612.24793v1; cropped.*

- E-09: the statement that total energy dissipation is little affected comes with no loop areas; integrating the measured and modelled loops would settle it.
- E-03: the equilibrium prediction is about three times too high near 0.83 strain (Fig. 13b), described as a slightly early densification.
- E-10: modelled Poisson ratio is wavy and 2-4 times high in places; the paper states the waviness.
- B-02: localization is not shown to cause the tension-compression asymmetry.
- B-03: "over one order of magnitude" rests on a barely visible tail with no noise floor.
- B-07: a transition temperature is bracketed, not resolved.
- C-05, C-06: membrane collapse and the heterogeneity origin of plateau stiffening are not tested.
- C-07: no recovery measurement supports "no permanent set".
- C-10 (Cannot Evaluate): images said to show cracks are not included.
- A-03: curves reach 0.83-0.87 strain against a stated 0.80.
- A-06 (Cosmetic): loss-modulus maximum nearer 1 Hz than 100 Hz.
- F-02: "most published studies" is not testable.
- Data are available only on request after publication; no code.

## 6. References

All records with identifiers match. Tao et al. 2026 was read in full and supports its use; it validates on held-out inhomogeneous experiments and states that it is isothermal [C-001]. Landauer 2019, Tao 2024, Srivastava 2010 and Morrison 2024 were read as abstracts only [C-002] [C-003] [C-004] [C-005]; the equations taken from the first and third were not checked against them. Koumlis and Lamberson 2019, the source for foam details, and Koohbor 2018 were not read [C-006] [C-007].

## 7. Methods

Sound: replicated compression tests with shown repeats, thermal control, lubricated platens, DMA over a wide window, incremental DIC suited to large strain, a relaxation test as a near-equilibrium check. Gaps: DIC statistics from one specimen per condition with no noise floor; no held-out validation or error metrics; temperature functions with more parameters than the data fix; no uncertainties on derived quantities; data on request.

## 8. What would settle the open questions

1. Loop areas and per-regime residuals for all twelve conditions (I-1, E-09).
2. Leave-one-temperature-out prediction, or tests at about 10 and 20 °C and between -20 and 0 °C (I-1, E-04, E-05).
3. A validation experiment with inhomogeneous deformation, and a second foam (I-1).
4. Three specimens per condition for DIC, with static noise tests (I-2, I-3).
5. Correct the two statements about Figs. 7 and 10; show crack images and recovery data.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: bands in compression, uniform in tension | established |
| B-04: more heterogeneity in the cold | established |
| B-05: no rate dependence of localization | established in part |
| C-01: strong rate and temperature dependence | established |
| C-04: rate sensitivity falls on cooling | established |
| C-10: cracks at low temperature | not established |
| C-12: compressive Poisson ratio falls | established |
| C-13: tensile Poisson ratio constant | established |
| E-06: back stress captures unloading | established in part |
| E-07: good agreement across conditions | established in part |
| E-08: three regimes captured accurately | established in part |
| E-11: applicable to a broad class | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Foam description | 1 | Supported | none | Medium |
| A-02 | Temperature control | 1 | Supported | none | Medium |
| A-03 | Compression maximum strain | 1 | Partially Supported | Minor | High |
| A-04 | TTS composite curves | 1 | Supported | none | Medium |
| A-05 | Storage modulus range | 1 | Supported | none | High |
| A-06 | Loss modulus peak frequency | 1 | Partially Supported | Cosmetic | Medium |
| A-07 | Apparent Tg range | 1 | Supported | none | High |
| B-01 | Localization in compression, uniformity in tension | 2 | Supported | none | High |
| B-02 | Localization causes asymmetry | 2 | Partially Supported | Minor | High |
| B-03 | Local increments far above global | 2 | Partially Supported | Minor | Medium |
| B-04 | More heterogeneity at low temperature | 2 | Supported | none | Medium |
| B-05 | No rate dependence of localization | 2 | Partially Supported | Major | High |
| B-06 | Localization set by polymer state | 2 | Unsupported | Major | Medium |
| B-07 | Transition temperature | 2 | Partially Supported | Minor | Medium |
| C-01 | Strong rate and temperature dependence | 1 | Supported | none | High |
| C-02 | Repeatability of compression | 1 | Supported | none | High |
| C-03 | Equal plateaus at -20 °C for the two higher rates | 1 | Contradicted | Minor | High |
| C-04 | Rate sensitivity falls with temperature | 2 | Supported | none | High |
| C-05 | Onset of membrane collapse | 1 | Partially Supported | Minor | Medium |
| C-06 | Plateau stiffening at 50 °C | 2 | Unsupported | Minor | Medium |
| C-07 | Full recovery | 2 | Unsupported | Minor | High |
| C-08 | Cold specimens recover slowly | 1 | Supported | none | Medium |
| C-09 | Embrittlement in tension | 1 | Supported | none | Medium |
| C-10 | Crack damage at low temperature | 2 | Cannot Evaluate | Minor | High |
| C-11 | Reduced rate sensitivity in tension | 1 | Supported | none | High |
| C-12 | Compressive Poisson ratio falls | 2 | Supported | none | High |
| C-13 | Tensile Poisson ratio constant | 2 | Supported | none | Medium |
| D-01 | No rate effect at low frequency and small strain | 2 | Contradicted | Minor | High |
| D-02 | Loop shape reflects asymmetry | 1 | Supported | none | Medium |
| D-03 | Hysteresis at all frequencies | 1 | Supported | none | High |
| E-01 | Bulk-to-shear ratio | 1 | Supported | none | High |
| E-02 | Equilibrium branch is soft | 1 | Supported | none | High |
| E-03 | Equilibrium branch agrees with relaxation data | 2 | Partially Supported | Minor | High |
| E-04 | Choice of reference temperature | 2 | Partially Supported | Minor | High |
| E-05 | Tanh form captures a glass-like transition | 2 | Unsupported | Minor | High |
| E-06 | Back stress captures unloading | 2 | Partially Supported | Major | High |
| E-07 | Good agreement across conditions | 2 | Partially Supported | Major | High |
| E-08 | Three regimes captured accurately | 2 | Partially Supported | Major | High |
| E-09 | Energy dissipation preserved | 2 | Unsupported | Minor | High |
| E-10 | Lateral response trend | 2 | Partially Supported | Minor | High |
| E-11 | Applicability to a broad class | 2 | Partially Supported | Major | High |
| F-01 | Predecessor calibrated at room temperature | 1 | Supported | none | High |
| F-02 | Unloading neglected in the literature | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tao (arXiv:2611.33416) | full_text | confirmed |
| C-002 | Landauer (doi:10.1016/j.jmps.2019.103701) | abstract | confirmed |
| C-003 | Tao (doi:10.1111/str.12478) | abstract | confirmed |
| C-004 | Srivastava (doi:10.1016/j.ijplas.2010.01.004) | abstract | confirmed |
| C-005 | Morrison (doi:10.1007/s11340-024-01054-0) | abstract | confirmed |
| C-006 | Koumlis (doi:10.1007/s11340-019-00521-3) | metadata | unverified |
| C-007 | Koohbor (doi:10.1016/j.mechmat.2017.03.017) | metadata | unverified |
| C-008 | International Digital Image Correlation Society (doi:10.32720/idics/gpg.ed1) | none | unverified |

## Appendix C: Limits of this review

- Values from figures were read by eye from rendered pages (about ±10 kPa in Fig. 7, ±5 kPa in Fig. 10, coarser in Fig. A.16); model curves in Figs. 13 and 14 were read from the PDF's vector paths, data symbols by eye. No underlying data were available.
- The constitutive model was not re-implemented; only the temperature functions were recomputed. Equations were not re-derived from their sources.
- Publisher full texts were refused; Srivastava's repository copy was blocked by the network policy. See Appendix B.
- The DIC benchmark guide was not opened.
