# Phase 5: Methods deep-dive

## Topic 1: Transport geometry and sheet resistance of unpatterned films

**What the paper does.** Measures unpatterned 10 × 10 mm² films with collinear rows of wire-bonded contacts (Sec. II); converts R to R□ with a point-contact model and one image at the nearest edge (S1, Eq. S1); checks with a second, diagonal row, which gives sheet resistances 18% and 30% lower (S1, Table II).

**What standard practice requires.** A stated geometric factor whose assumptions the sample meets, and independence of the result from the contact pair (P-28, P-29; T-TRANSPORT items 2 and 5).

**Assessment.** Gap, disclosed. The method is described well enough to repeat, and the second row is a good check; but the two rows disagree by up to 30%, so absolute R□ (and quantities from it: ρ, ε0d, d*, λ, Λ) carries roughly that uncertainty, while Table II quotes R□ to three figures without one. Ratios between the films (2.8–3.2) are robust, and the paper's arguments mostly use ratios.

**Claims affected.** B-02; less so D-06, D-09, F-11, F-12.

**What would close it.** Van der Pauw measurements, or a patterned bar on a piece of each film.

## Topic 2: Measuring current and current-driven dissipation

**What the paper does.** All field scans at 1 mA (Sec. II). Zero-field R(T) at 0.01, 0.1 and 1 mA and V(I) power laws for the 90 Å film (Fig. 5, S5): a ≈ 2 at 2.125 K (from two currents), linear above about 2.2 K; midpoint shifts 10–12 mK per decade of current. Estimates of the work per hop, 8–23 K (S5). Contacts ohmic at 4 K.

**What standard practice requires.** Showing that the quantities a claim rests on do not depend on excitation (P-30), and, for an activated-flux-flow analysis, working in the small-drive limit (P-55).

**Assessment.** Gap, partly disclosed. The paper says the U0 are apparent energies at 1 mA and that the low-current behaviour in field is not established. What it does not draw out is that the work per vortex spacing is comparable to the effective barrier U0(1 − t) near Tc (D-04), and that a field-dependent critical current at fixed drive is an alternative to activated motion for the extra tail broadening. The tail analysis, the headline interpretation and the electrode conclusion (G-03) all depend on this.

**Claims affected.** D-03, D-04, G-03.

**What would close it.** Field scans and Arrhenius fits at 0.01–0.1 mA; V(I) curves in field.

## Topic 3: Design of the common-shift test

**What the paper does.** Defines T* = T + µ0H/S with S from an independent linear fit of H50 (Sec. III B, Eq. 3); measures widths of the lower and upper halves; states the resolution for each film (10 mT ↔ 50 mK in T* for the 122 Å film, 5 mT ↔ 16 mK for the 90 Å film); repeats with two interpolations (S4); derives a bound on a slope–Tc correlation (S4).

**What standard practice requires.** For a scaling collapse, a stated range, independently fixed parameters and a sensitivity analysis (P-39); robustness to processing (P-16).

**Assessment.** Sound. The test is simple, its built-in coincidence at Rn/2 is not over-read, its resolution is stated, and its limits (the slope–Tc correlation in the 90 Å film) are stated. The 122 Å film acts as a control for the 90 Å film.

**Claims affected.** C-01 to C-08 (supporting them).

**What would close it.** Nothing needed; a finer field grid for the 122 Å film would sharpen C-01.

## Topic 4: Arrhenius fitting and the shift-only baseline

**What the paper does.** Fits ln R vs 1/T in a stated window, 3–6 points per field (Sec. III C); tests window dependence (≤ 3%, S5); builds shift-only curves from measured data at four reference fields and fits them identically (Eq. 5, Fig. 4(b), S5); fits U0(H) with a log form and notes a power law fits equally well.

**What standard practice requires.** Model form justified and parameter count matched to data, residuals, comparison of models, sensitivity to fixed choices (P-41, P-43, P-44, P-45).

**Assessment.** Sound as a comparison, with limits. The shift-only baseline is a well-designed control that removes the trivial T² effect on Arrhenius slopes, and the reference-field dependence is shown. Residuals are not shown, and the baseline assumes a single slope S, which the paper itself says cannot be guaranteed for this film (C-07). Approximate Arrhenius form is shared by the shift-only curves, so it is not by itself mechanistic evidence (D-01).

**Claims affected.** D-01, D-02, D-03, D-04.

**What would close it.** Residual plots; a model of the tail with a slope–Tc correlation fitted to the same data, compared with the activated form.

## Topic 5: Structural characterization and its source

**What the paper does.** Gives dV, dPd (XRR, GenX) and c (V(002) position) in Table I without uncertainties for c; does not show the scans; cites Laue oscillations, scatter in c and NRA hydrogen data from a Master's thesis [1] (Sec. IV); does not measure the in-plane parameter (S8).

**What standard practice requires.** Calibrated peak positions and an uncertainty (P-36), both lattice parameters for strain claims (P-34), more than a symmetric scan for epitaxy claims (P-37), composition measured on the reported films (P-33).

**Assessment.** Gap. The excess c of the 90 Å film is large in angle (about 0.45° in 2θ by this review's estimate), so A-03 survives; but the absence of shown data, uncertainties and in-plane measurements leaves the structural side of the paper, which the abstract and discussion rely on, documented mainly by reference to a thesis that could not be reached in this run.

**Claims affected.** A-03 (confidence), A-04, A-07, F-10.

**What would close it.** The XRD scans with an internal reference (MgO(002)) and fit uncertainties in the supplement; a reciprocal-space map; NRA on the films themselves, with detection limit.

## Topic 6: Proximity-effect modelling

**What the paper does.** Uses the Cooper-limit expression (Eq. 7) with bulk Tc0, θD, NPd/NV and a coupling factor η fitted per film; compares with an inverse-thickness law (S8); gives qualitative reasons for η < 1 (Sec. IV).

**What standard practice requires.** Parameters fixed on stated grounds with their effect shown (P-45); for a claim that a mechanism accounts for a value, an independent estimate of the free parameter (P-56).

**Assessment.** Gap in the abstract's framing, sound in the body. The calculation is correct (F-03, F-06, F-08 recomputed) and the model dependence is shown. But η is a free parameter fitted to the film it is said to account for, and no interface resistance or Usadel calculation supports its value. The body and conclusions state this; the abstract does not.

**Claims affected.** F-05, F-07, G-05.

**What would close it.** An uncapped or insulator-capped reference film, or a measured interface resistance with a Usadel calculation.

## Topic 7: Replication and sample-to-sample variation

**What the paper does.** Reports five films, one per thickness, two of them superconducting above 1.9 K (Table I); relates RRR to excess expansion across all five (A-05); notes that c scatters by up to 0.055 Å between films of similar thickness [1].

**What standard practice requires.** Number of independent samples stated; replicates; variation related to measured properties (P-17, P-47–P-49).

**Assessment.** Gap, disclosed. Every comparison between the two superconducting films is a comparison between two single samples that differ in thickness, c, resistivity and Tc at once. The paper is explicit about the scatter. The headline observations (C-01, C-04) are about these two films and are stated as such; the interpretive claims that rely on a thickness trend (F-07, G-05) inherit the limitation.

**Claims affected.** A-03, F-07, G-05 (context; no verdict changes).

**What would close it.** A second film at 90 Å and at 122 Å from separate growth runs.

## Topic 8: Thermometry and measurement protocol

**What the paper does.** States set points, grids, and that the temperature was stabilized before each field scan (Sec. II). Does not state thermometer, calibration, settling time, sweep rate or field-dependent thermometry corrections.

**What standard practice requires.** P-51–P-54.

**Assessment.** Not enough detail to tell. In a commercial PPMS at 1.9–4 K and fields up to 0.6 T these are not expected to produce the effects reported, and the 122 Å film serves as an internal control for field-dependent temperature errors; but the protocol is not described.

**Claims affected.** None in verdict.

**What would close it.** One sentence on settling time and on the thermometry in field.

## Topic 9: Availability

**What the paper does.** Data and analysis code "available from the contact author upon reasonable request"; Supplemental Material appended to the arXiv PDF; AI-use disclosure (p. 8).

**What standard practice requires.** Data and code where a reader can get them (P-1, P-2).

**Assessment.** Gap in availability, sound in description: the supplement is complete and the analysis is described in enough detail to repeat; the data are not deposited.

**Claims affected.** None in verdict.

**What would close it.** Deposit the R(T, H) grids and the analysis code in a public repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 9 |
| P-2 | Code or full analysis description | complies | Topic 9; S1–S8 |
| P-3 | Same value everywhere | complies | B-07, D-02, E-04 (all values recomputed agree) |
| P-4 | Derived numbers recomputable | complies | A-02, B-06, B-08, E-01, F-03, F-08, D-05, D-06 |
| P-5 | Figures show what text says | complies | C-02, C-04, E-03, E-04 |
| P-6 | Separate panels show different data | complies | Figs. 3(a)/(b), 6(b) inspected; different data |
| P-7 | Control comparison | complies | C-04, D-03 (122 Å film; shift-only curves) |
| P-8 | Protection against expectation | not enough detail to tell | Topic 4 (choices disclosed, not pre-fixed) |
| P-9 | Alternatives tested by measurement | departs | D-03, D-04, F-05, F-10; Topic 2 |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claims |
| P-11 | Independent lines of evidence | departs | D-10, F-05 (transport only) |
| P-12 | Conclusions match results | departs | F-05 (abstract), G-03, G-05 |
| P-13 | Values beyond limits | complies | Pauli limit 3.9–5.9 T vs fields ≤ 0.67 T (S3) |
| P-14 | Processing steps described | complies | Topics 3, 4 |
| P-15 | Unprocessed data shown | complies | Figs. 3, 4(a), 5 (non-superconducting films not shown, B-03) |
| P-16 | Robust to processing choices | complies | C-01, C-04, D-02 |
| P-17 | Number of samples stated | complies | Topic 7 |
| P-18 | Effect sizes with uncertainties | complies | Fig. 3(c), Fig. 4(b), S4 |
| P-19 | Analysis choices disclosed | complies | Topic 4 (Href, window) |
| P-20 | Scatter fits measurement | complies | Fig. 3(c), Fig. 4(b) smooth with small error bars |
| P-21 | Uncertainty stated | departs | A-03 (c), B-02 (R□) |
| P-22 | Uncertainty propagated | complies | D-06, D-09, F-12 (ranges) |
| P-23 | Calibration described | departs | Topics 5, 8 |
| P-24 | Zero resistance within resolution | complies | C-01 (3 mΩ floor) |
| P-25 | Tc and Hc2 criteria | complies | B-04, B-07 |
| P-26 | Field and current response; thermodynamic Hc2 | departs | B-07 (resistive only, stated); Topic 2 |
| P-27 | Terminal configuration, ohmic contacts | complies | B-01, S5 |
| P-28 | Geometric factor assumptions | departs | B-02, Topic 1 |
| P-29 | Independence of contact pair | departs | B-02 (18–30% difference) |
| P-30 | Excitation dependence | departs | Topic 2, D-03, D-04 |
| P-31 | Growth conditions | complies | Sec. II |
| P-32 | Thickness determination | complies | XRR on the films (Table I) |
| P-33 | Composition on reported films | departs | A-07 |
| P-34 | In-plane and out-of-plane strain | departs | A-04, Topic 5 |
| P-35 | Interface intermixing | departs | F-10 |
| P-36 | XRD angle calibration | not enough detail to tell | A-03, Topic 5 |
| P-37 | More than a symmetric scan | departs | A-04 |
| P-38 | Width intrinsic or Tc spread | complies | C-06, E-05 (argued, stated as tentative) |
| P-39 | Scaling collapse details | complies | C-01, Topic 3 |
| P-40 | Transition vs crossover, 2D | complies | E-02 |
| P-41 | Model form and parameter count | complies | D-01, Topic 4 |
| P-42 | Parameter correlations | complies | B-04 (Tc–S covariance) |
| P-43 | Residuals shown | departs | D-01 (Arrhenius residuals not shown); B-05 rms given |
| P-44 | Model comparison | complies | B-05, S5 (log vs power law) |
| P-45 | Fixed parameters and sensitivity | complies | F-03, F-07, D-03 |
| P-46 | How fit uncertainties obtained | complies | Tables I, II captions; S3 |
| P-47 | Samples made and measured | complies | Table I |
| P-48 | Independent replicates | departs | Topic 7 |
| P-49 | Variation related to properties | complies | A-05 |
| P-50 | Sample history | not enough detail to tell | Topic 7 |
| P-51 | Thermometer and calibration | not enough detail to tell | Topic 8 |
| P-52 | Sample at thermometer temperature | not enough detail to tell | Topic 8 |
| P-53 | Thermometer in field | not enough detail to tell | Topic 8; C-04 |
| P-54 | Settling time | not enough detail to tell | Topic 8 |
| P-55 | Small-drive condition for TAFF | departs | D-04, Topic 2 |
| P-56 | Coupling estimated independently | departs | F-05, Topic 6 |

## Effect on verdicts

No verdict changed.
