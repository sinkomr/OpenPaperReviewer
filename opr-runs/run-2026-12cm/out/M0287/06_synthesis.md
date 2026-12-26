# Review of "From Fracture to Flow: Crossover Dynamics of Interfacial Carbon Black Films in Sumi-wari"

| | |
|---|---|
| Paper | arXiv:2612.09429v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies how a floating carbon-black ink film breaks when a surfactant-coated toothpick touches it, and reports a change from spiked, star-shaped openings to smooth circles as glycerol is added to the water or the film is given less time to set. That change is well shown. The quantitative case for reading it as a crossover from elastic fracture to viscous flow is much weaker. In the one high-glycerol run, the data grow as about t^0.39 over 0.2-5 s (0.33 only if the first second is left out), and the guide line captioned as 1/3 itself has a slope of 0.39. Three of the four drawn crack-tip fits do not cross zero where the marked offset says they do. The scaling argument for 1/3 uses a viscous length larger than the 3 mm liquid depth; the standard results for a fixed surfactant amount are 1/4 or 3/8.

**In plain language.** Adding glycerol, or breaking the ink film sooner, turns star-shaped tears into round holes, and the pictures show this clearly. The paper's numbers for how fast the hole grows and how the crack tips are shaped do not yet hold up as stated. So why the change happens remains open.

## 2. What the paper establishes

- Spikes disappear at glycerol of about 80 % and above (T = 15 min) and at setting times below about a minute (B-01, B-02, B-03). The amplitude falls from about 60 mm to under about 1 mm, far beyond any reading error.
- At c = 0 four spikes form at once and lengthen (B-05); spikes are much wider at 40 % glycerol than at 0 % (B-06).
- Macro imaging at 0.002 mm/pixel resolves narrow tips that video cannot (A-06), and the c = 0 outline is close to a parabola over about 10 mm (C-03), the long-setting-time one over about 6 mm (C-04).
- The short-setting-time run grows close to t^1/3 (D-02), and the alum-free sumi-nagashi runs grow at exponents of 0.29-0.34 (D-05). Running an alum-free control is a useful design choice.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The one-third law at high glycerol is not in the data (D-01)

What stands is rough power-law growth; the exponent 1/3 does not. Fig. 7(b), the only high-glycerol run (90 %), gives an exponent of 0.387 ± 0.005 over 0.2-5 s (statistical error of one run), 0.33 from 1 to 20 s and about 0.28 over the last four points, so the value depends on the window, which is not stated. Measured against the panel's own axis labels, the line captioned "exponent of 1/3" has a slope of 0.39. The corresponding lines in Figs. 12(a) and 16 do measure 0.33. A replotted line, free-exponent fits and repeat runs would settle it.

![Fig. 7(b) with a true one-third line added](figures/fig7b_slope.png)

*The red line is the paper's; the blue line, added here, has slope 1/3 on the calibration from the tick labels and passes near the 1 s point. From Fig. 7(b) of Shimokawa et al., arXiv:2612.09429v1, CC BY-NC-ND 4.0; cropped, with the blue line added for comment.*

#### I-2: Fit lines, marked offsets and fit windows do not agree (C-01, C-02)

In Figs. 9(b), 13(a) and 13(b) the drawn lines cross y² = 0 at 0.71, 0.99 and 0.68 mm; the marked δ values are 0.05, 0.77 and 0.21 mm (Fig. 9(c) agrees: 1.11 against 1.10). The points are roughly straight in (x, y²) over long stretches and several marked values can be recovered from them, but δ depends on the fit window, which is not stated: for Fig. 13(b) it is 0.21 mm using 0-6 mm and about 2.3 mm using points beyond 4 mm. Fitted over 0-3 mm, closest to the tip, the plotted profiles show no rise of δ with c. δ is also a length that scales with spike size; it is flat from 20 to 40 % glycerol (Fig. 9(d)). Refits with one stated window, a scale-free shape measure and the raw points would settle it.

![Fig. 9(b) with the zero crossing of the drawn line marked](figures/fig9b_intercept.png)

*The red fit line reaches zero at about 0.71 mm (blue tick, added), not at the marked 0.05 mm. From Fig. 9(b) of Shimokawa et al., arXiv:2612.09429v1, CC BY-NC-ND 4.0; cropped, with the tick added for comment.*

#### I-3: The growth law does not separate the two regimes (D-03, D-04)

A change of growth law at about 80 % glycerol rests on runs at 0 and 90 % only. In the 40 % comparison, the spiked and circular runs have the same exponent after 1 s (0.315 and 0.317), and over 0.2-2 s the spiked c = 0 run and the circular 90 % run give 0.39 and 0.40. What differs is how much the curves bend at early or late times. Free fits over a common window, at several c with repeats, are needed.

#### I-4: The scaling argument does not give one third in this geometry (E-01)

The argument takes the velocity gradient as U/R. The liquid is about 3 mm deep and R is about 3-20 mm in the circular runs, so the gradient length cannot be R over most of the data. With the depth H as the length, the same balance gives R ~ t^1/4; with a viscous boundary layer thinner than H it gives t^3/8. These match the established results [C-002, C-003]. The cited Ref. 20 finds 1/3 only while the drop is smaller than the film thickness and 1/4 afterwards [C-001]. The paper says these assumptions are unverified, but the geometry one conflicts with its own stated depth. Soluble surfactant, continued supply from the toothpick or film drag could change the exponent, but none is measured. These outside sources were read as abstracts only.

#### I-5: The elastic-fracture-to-flow reading is not yet tested (C-05, E-05)

A roughly parabolic outline of a wide, saturated opening does not by itself show elastic fracture, and no modulus, stress or flow field was measured. Glycerol changes subphase viscosity together with, probably, surface tension and the speed of film formation, and a short setting time limits film formation. The paper says the microscopic origin is unclear and proposes rheology; the abstract's "from elastic fracture to liquid film flow" should be worded as a hypothesis. Interfacial rheology at the same c and T would test it.

## 4. Minor and cosmetic points

- A-03: 6.8e-2 g in 150 mL is 0.45 g/L, not 0.46.
- A-05: the earlier stiffness result covers c up to 15 % on films aged over 15 h with twice the alum [C-004].
- B-04: at c = 40 % there are no data between 1.5 and 15 min, so 1.5 min is a lower bound for the crossover time.
- D-06: the nagashi radius does not fall monotonically between 40 and 60 %.
- E-02: the paper's caveat that the earlier theory's exponent depends on the layer geometry is right, but it does not say that its own radii are mostly in the 1/4 regime [C-001].
- E-03: a shared exponent is weak evidence for colloid transport in the circular sumi-wari case; the paper words it as "may".
- E-04: the model runs with and without viscoelasticity differ also in time, and the surface force is not in Eq. (1).
- The preprint of Ref. 16 used a different surfactant and alum recipe [C-004]; this is not mentioned although c = 0-35 % results are compared.
- Fig. 13's caption mentions open circles; all circles are filled. Error bars in Figs. 5, 9, 11 and 13 are not defined, and repeat numbers are given only for Fig. 13(c).

## 5. Concerns raised at intake

None (standard review; the run was not interactive).

## 6. References

Ref. 16 supports the earlier spike-number trend; its stiffness result is narrower than the citation suggests. Ref. 20 supports the 1/3 law only in a regime these experiments are mostly outside. Terada's 1934 papers were not opened. Records with identifiers checked matched.

## 7. Methods

The amplitude measurement is sound and the effect is large; macro imaging is a strength; the alum-free control is useful. Gaps: no stated fit windows or free exponents, one run per kinetic condition shown, c changes several properties at once, liquid depth not varied, and data only on request.

## 8. What would settle the open questions

No Critical findings. Most decisive first:

1. Free-exponent fits of all R(t) data with a common window, repeat runs at several c ≥ 40 %, and a corrected Fig. 7(b).
2. Release the (x, y) profile points; refit all with one window; correct the lines or the δ values in Figs. 9 and 13.
3. Vary the liquid depth, and remove the toothpick after a set time, to test the spreading argument.
4. Interfacial shear rheology of the film across (c, T).
5. Tracer particles to show what moves during circular growth.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: spikes vanish at high glycerol | established |
| B-02: spikes vanish at short setting time | established |
| C-02: tip deviation grows with c and shorter T | established in part |
| C-03: parabolic profile at low c | established |
| C-04: parabolic profile at long T | established (near the tip, one profile) |
| D-01: t^1/3 at high glycerol | established in part (a rough power law; 1/3 only after about 1 s) |
| D-02: t^1/3 at short setting time | established |
| E-05: crossover from elastic fracture to film flow | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | surface tension 42.1 mN/m | 1 | Supported | none | High |
| A-02 | 0.01 wt% below CMC | 1 | Supported | none | Medium |
| A-03 | alum 0.46 g/L | 1 | Partially Supported | Cosmetic | High |
| A-04 | earlier spike-number trends | 1 | Supported | none | Medium |
| A-05 | stiffness decreases | 1 | Partially Supported | Minor | Medium |
| A-06 | video cannot resolve narrow tips | 1 | Supported | none | High |
| B-01 | spikes vanish at high c | 2 | Supported | none | High |
| B-02 | spikes vanish at short T | 2 | Supported | none | High |
| B-03 | crossover near 80 % | 2 | Supported | none | High |
| B-04 | crossover times | 2 | Partially Supported | Minor | High |
| B-05 | four spikes, growing | 1 | Supported | none | High |
| B-06 | width grows with c | 1 | Supported | none | High |
| B-07 | crossover is new | 2 | Supported | none | Low |
| C-01 | fit lines and δ | 2 | Partially Supported | Major | High |
| C-02 | deviation grows with c, shorter T | 2 | Partially Supported | Major | Medium |
| C-03 | parabolic at low c | 2 | Supported | none | Medium |
| C-04 | parabolic at long T | 2 | Supported | none | Medium |
| C-05 | elastic fracture dominates | 2 | Unsupported | Major | Medium |
| D-01 | t^1/3 at high c | 2 | Partially Supported | Major | Medium |
| D-02 | t^1/3 at short T | 2 | Supported | none | Medium |
| D-03 | power law only above crossover | 2 | Partially Supported | Major | High |
| D-04 | spiked patterns not t^1/3 | 2 | Partially Supported | Major | Medium |
| D-05 | nagashi t^1/3 | 1 | Supported | none | Medium |
| D-06 | nagashi radius falls with c | 1 | Partially Supported | Minor | High |
| E-01 | scaling argument | 2 | Unsupported | Major | Medium |
| E-02 | earlier theory agrees | 1 | Partially Supported | Minor | Medium |
| E-03 | colloid transport in circles | 2 | Partially Supported | Minor | Medium |
| E-04 | lattice model | 2 | Partially Supported | Minor | Medium |
| E-05 | fracture-to-flow crossover | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lu et al., AIP Advances 2022 | abstract | confirmed |
| C-002 | Jensen & Grotberg, JFM 1992 | abstract | confirmed |
| C-003 | Jensen, JFM 1995 | abstract | confirmed |
| C-004 | Shimokawa et al., Soft Matter 2026 (preprint read) | full_text | confirmed |
| C-005 | Terada et al. 1934 | none | unverified |

## Appendix C: Limits of this review

- C-001 to C-003 were read as abstracts; the publisher copy of C-001 refused automated access. C-004 was read as arXiv:2512.24830v1, not the published version. Terada's papers, Lawn's book and the other references' contents were not read.
- Exponents and intercepts come from the plotted vector coordinates, not the authors' raw data; uncertainties quoted are fit statistics of single runs.
- Videos and raw data are not public. No wider novelty search was made.
