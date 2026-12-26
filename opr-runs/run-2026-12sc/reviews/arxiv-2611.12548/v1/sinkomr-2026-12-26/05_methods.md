# Phase 5: Methods deep-dive

## Topic 1: Scanning SQUID imaging and field-cooling protocol

**What the paper does.** Field-cools at each field and images at 0.2 K with a 0.75/1.6 µm pickup loop about 1 µm above the array (Sec. S1, S4).

**What standard practice requires.** A protocol that reaches low-energy states and a check that the probe does not move vortices; SSM imaging of arrays is established [C-007].

**Assessment.** Sound: the comparison of sweep, current-anneal and field-cool protocols (Fig. S4) is informative, and single plaquettes are resolved. Gap: no repeated scan of one configuration at 0.2 K to show tip-induced changes are absent, and the number of cool-downs is not given.

**Claims affected.** A-05, B-08.

**What would close it.** Back-to-back scans and a count of cool-downs per filling.

## Topic 2: Field and filling calibration

**What the paper does.** Quotes f and δf to three decimals (Fig. 4); Fig. 3(g) plots fopt against Ba²/Φ0.

**What standard practice requires.** A stated zero-field determination and uncertainty [C-014].

**Assessment.** Gap: the zero-field offset and coil calibration procedure are not described, although Fig. S3(b) shows zero at several µT. A δf of 0.004 corresponds to about 0.4 µT. Fig. 3(g) omits three imaged fillings. The periodicity check of B0 against Φ0/a² is sound.

**Claims affected.** B-06, D-01, D-05.

**What would close it.** State the zero-field procedure and the uncertainty on δf.

## Topic 3: From flux images to occupancy, S(q) and template matching

**What the paper does.** Binary maps on a 19×23 window, S(q) (Eq. S1), η (Eqs. S2-S3), 4×4-window correlation (Eq. S4).

**What standard practice requires.** The binarisation rule and robustness to thresholds (reviewer's judgement).

**Assessment.** Sound: definitions are explicit and the fixed window makes fillings comparable; re-reading the published images reproduces the principal peaks. Gap: the binarisation threshold is not given; the robustness statement for the 1/4 fractions holds by arithmetic above 0.86 (C-03); η evaluated at the ideal Q also falls when a peak shifts, as in Fig. 4(d), so it measures order at the commensurate wavevector rather than coherence length.

**Claims affected.** C-02, C-03, D-05.

**What would close it.** Release the occupancy maps and the threshold rule; quote peak widths as well as η.

## Topic 4: Sample and image accounting

**What the paper does.** Assigns images to devices in captions (Figs. 2, 3, S6).

**What standard practice requires.** Panels offered as separate measurements do not duplicate one another [C-016], and each is traceable to a device (reviewer's judgement).

**Assessment.** Gap: Fig. 2(d) and Fig. S6(b) are one scan with two device labels (A-07), and it enters the S8 average. The Fig. S7 2/5 image also appears to be the Fig. S6(h) image, in a section titled as additional states; Fig. S7 names no device. I compared the image panels of Figs. 2, 3, S6 and S7 pairwise by their per-plaquette values and by eye for the close pairs; no other cross-device repeat was found.

**Claims affected.** A-07, C-02.

**What would close it.** A panel-by-panel list of device, cool-down and field.

## Topic 5: Theory comparison

**What the paper does.** Monte Carlo and relaxation of the XY model for 1/2, 1/3, 2/5 and 1/4 (Sec. S9); ideal lattices for the other five fillings are used without a stated calculation.

**What standard practice requires.** Ground states shown or cited for each assigned filling [C-002], [C-004].

**Assessment.** Sound for the four computed fillings: I reproduce the energies, the 1/4 degeneracy and the anisotropy splitting. For 1/8, 1/5, 3/10, 3/8, 3/7 my relaxations support the drawn cells as lowest found, and show a second degenerate 1/8 lattice the paper does not mention. The simulated field maps of Fig. S5 are labelled mT where the size (mean about 40 for f = 1/2, against 0.5 Φ0/a² = 41 µT) indicates µT.

**Claims affected.** B-04, B-05, A-08.

**What would close it.** Add the five fillings to Sec. S9 and correct the units.

## Topic 6: Transport comparison

**What the paper does.** dV/dI of S2 at 2 K (line cuts) and of S1 at 4 K (map); imaging at 0.2 K, mostly S1 for the fragile states.

**What standard practice requires.** Comparison of like with like.

**Assessment.** Gap: no line cuts for S1 and none near the imaging temperature, so the explanation offered for absent signatures is untested.

**Claims affected.** B-07, B-10.

**What would close it.** S1 dV/dI line cuts at the lowest temperature.

## Topic 7: Availability

**What the paper does.** Data on request; no code statement.

**What standard practice requires.** Deposited data and analysis code [C-017].

**Assessment.** Gap: images, occupancy maps and analysis code are not deposited.

**Claims affected.** C-02, C-03.

**What would close it.** A repository with raw scans, field log and code.

## How the review's own numbers were obtained

Occupancy was read from the images embedded in the PDF: grid lines were located, the colour at each plaquette centre was mapped to the figure's colour bar, and a threshold (Otsu or the filling's quantile) was applied. Registration is approximate, so these numbers carry perhaps ±0.05 on area fractions. XY energies: stream-function initial bond phases, then damped gradient descent in the site phases and two global twists on periodic cells; vorticity was checked to be unchanged. The annealing search used 24 Metropolis runs of 30,000 sweeps per filling.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties and field calibration | departs | B-06, D-05; Topic 2 |
| P-3 | Protocol and control images | complies | A-05; Topic 1 |
| P-4 | Processing described and robust | departs | C-03; Topic 3 |
| P-5 | Image and cycle counts | departs | A-05, B-08 |
| P-6 | Distinct data, consistent labels | departs | A-07; Topic 4 |
| P-7 | Abstract matched to results | complies | B-01, E-02 |
| P-8 | Ground states and degeneracies | departs | B-04, B-05; Topic 5 |
| P-9 | Domain walls typed | departs | D-04 |
| P-10 | Transport absence comparable | not enough detail to tell | B-07, B-10; Topic 6 |
| P-11 | Novelty against earlier imaging | departs | A-01 (Runge and Pannetier not cited) |
| P-12 | SQUID disturbance tested | not enough detail to tell | Topic 1 |

## Effect on verdicts

No verdict changed.
