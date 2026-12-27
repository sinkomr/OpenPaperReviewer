# Phase 5: Methods deep-dive

Eight topics. Topic numbers are cited in the Phase 3 files as M-1 … M-8. All recomputations use only numbers printed in the paper or read from its figures (300 dpi; Fig. 6a also at 800 dpi), except where a source is cited.

## Topic 1 (M-1): Structural characterisation (GIXRD, XRR, HRTEM/SAED)

**What the paper does.** GIXRD over 2θ = 20–90° with Co Kα (Fig. 1; incidence angle not stated); Scherrer size of the composite 48° feature, K = 0.91 (Fig. 2, p. 2); XRR total thickness from a linear fit of sin²θn vs n² (Eq. 1, Fig. 3); plan-view HRTEM and SAED of 2 and 6 nm trilayers and a 5 nm Co film on carbon grids (Fig. 4).

**What standard practice requires.** Scherrer sizes corrected for instrumental broadening and treated as bounds when reflections overlap [C-012]; XRR thicknesses of individual layers from a full reflectivity fit when layer thicknesses matter; TEM statistics with grain counts.

**Assessment.** Sound for what the paper uses it for. Reflection positions recompute from the caption's 2θ values (d = 2.216, 2.171, 1.920, 1.916 Å; separations 2.05% and 0.21%, as stated). Eq. (1) is the standard (λ/2L)² form, and the plotted slopes reproduce the tabulated L (11.2, 16.2, 17.6, 24.7 nm). L0 = √(A/K1) = 5.8 nm. The Scherrer caveats are stated. Gaps: the XRR excess of +2.1 nm (2 nm stack) and +3.1 nm (4 nm stack) is unexplained (A-05) and is not carried into the MS normalisation; Fig. 4's caption, panel labels and quoted σ disagree (A-06); the GIXRD incidence angle is missing from the Fig. 1 caption.

**Claims affected.** A-05, A-06, C-06, C-11, D-04, F-04.

**What would close it.** A full XRR fit per stack (Co, Ir, Co, oxide thicknesses and roughness); corrected Fig. 4 labels; the incidence angle.

## Topic 2 (M-2): XPS depth profile and overlayer estimate

**What the paper does.** Depth profile of the 10 nm stack only, 45 s Ar⁺ steps (≈ 2.5 nm, from the 180 s needed to remove the 10 nm top layer), Co 2p components (Fig. 5). Overlayer estimate from 70% oxidised / 30% metallic Co with IMFP ≈ 1.2 nm [46], [47]; Pilling–Bedworth ratio 1.76 → tox ≈ 1.1 nm (p. 4).

**What standard practice requires.** The overlayer relation with stated IMFPs, density ratio and take-off angle, and the resulting uncertainty [C-001, C-002]; O 1s and substrate channels in the profile; the analysis repeated on each sample whose oxide is used.

**Assessment.** Sound in method, gap in reporting and coverage. Recomputation, normal emission, d = λ ln[1 + (N_m λ_m/N_ox λ_ox)(I_ox/I_m)] with N_m/N_ox = 1.76 (equal to the PBR for one Co per formula unit) and λ_m = λ_ox:

| IMFP λ (nm) | density factor | oxide d (nm) | consumed Co d/1.76 (nm) |
|---|---|---|---|
| 1.0 | 1.76 | 1.63 | 0.93 |
| 1.2 | 1.76 | 1.96 | 1.11 |
| 1.4 | 1.76 | 2.28 | 1.30 |
| 1.2 | 1.00 | 1.44 | 0.82 |

Oxide fractions of 65% and 75% (λ = 1.2 nm) give 1.74 and 2.20 nm (0.99 and 1.25 nm Co). The paper's values are reproduced only with the density factor, which is not mentioned. A realistic range is tox ≈ 0.8–1.3 nm. This matters where tox is subtracted from a small number: the 2 nm stack's top layer 2 − 0.75 − tox runs from 0.45 to −0.05 nm. The profile has no Si channel and stops in the bottom Co, so it says nothing about the Si/Co interface (B-06). Only one stack was profiled (B-04).

**Claims affected.** B-02, B-03, B-04, B-06, C-09, C-10, E-10.

**What would close it.** The inputs and an uncertainty for d; XPS on the 2, 4 and 6 nm stacks; a profile through the Si/Co interface with Si 2p and O 1s.

## Topic 3 (M-3): MS normalisation and the dead-layer analysis

**What the paper does.** MS from the 6 kOe magnetisation after substrate subtraction (Fig. 6), normalisation volume not stated; Eq. (2), MS = M0(1 − 2δ/tCo), fitted as MS·tCo vs tCo at each temperature (Fig. 7c); δ vs T in Fig. 7b "with tox = 1.1 nm"; tin = 2δ + tox = 2.6 nm (p. 7).

**What standard practice requires.** A stated normalisation volume and moment calibration; fitted parameters with standard errors; a model in which each inactive contribution is counted once [C-013 for uncertainty of fitted parameters].

**Assessment.** Gap. Unweighted least-squares refits of the Fig. 7a values (read ±5 emu cm⁻³):

| T (K) | MS 2 / 4 / 6 / 10 nm (emu cm⁻³) | M0 (emu cm⁻³) | 2δ (nm) | δ (nm) | residuals in MS·tCo (10⁻⁷ emu cm⁻²) |
|---|---|---|---|---|---|
| 175 | 558 / 814 / 955 / 1252 | 1440 ± 112 | 1.57 ± 0.38 | 0.79 ± 0.19 | +502, −239, −646, +383 |
| 250 | 528 / 811 / 952 / 1245 | 1438 ± 106 | 1.59 ± 0.36 | 0.80 ± 0.18 | +472, −215, −622, +365 |
| 300 | 504 / 808 / 948 / 1233 | 1427 ± 100 | 1.60 ± 0.34 | 0.80 ± 0.17 | +439, −192, −590, +343 |
| 380 | 496 / 801 / 946 / 1224 | 1418 ± 96 | 1.60 ± 0.33 | 0.80 ± 0.17 | +428, −197, −561, +330 |
| 175 (Table 1 MS) | 558 / 863 / 961 / 1253 | 1434 ± 104 | 1.51 ± 0.36 | 0.76 ± 0.18 | +418, −113, −667, +362 |

(Standard errors at 1σ with 2 degrees of freedom; a 95% interval would be about 4.3 times wider.) Findings: (a) M0 reproduces and agrees with bulk Co (C-04). (b) δ's reported change of 0.010 nm is about one twentieth of its standard error (C-05). (c) The residuals are systematic (2 and 10 nm above, 4 and 6 nm below), so a constant dead layer does not describe the four stacks (C-11). (d) The fitted M0 equals bulk only if MS is per total Co volume 2tCo. With that normalisation each stack lacks 4δ ≈ 3.0–3.2 nm in Eq. (2). That figure contains the oxide-consumed Co, so tin = 2δ + tox = 2.6 nm counts tox in place of half of the fitted inactive thickness (C-06). Per stack, 2tCo(1 − MS/M0) = 2.43, 3.14, 3.89, 2.38 nm (Table 1, M0 = 1422); 2.58, 3.45, 4.00, 2.66 nm (Fig. 7a, 300 K). With M0 = 1400–1450 the 4 and 6 nm values stay at 3.1–4.2 nm. (e) The model with tin = 2.6 nm predicts MS = 498, 960, 1114, 1237 emu cm⁻³ for 2–10 nm, against 558, 863 (or 814), 961, 1253 measured. (f) Table 1 gives MS(175 K) = 863 for the 4 nm stack, Fig. 7a ≈ 814 ± 5.

**Claims affected.** C-04 (sound), C-05, C-06, C-07 (sound), C-08, C-09, C-11, B-04.

**What would close it.** The normalisation volume, sample areas and moment uncertainty; the fit model actually used for Fig. 7b and its standard errors; per-stack inactive thicknesses with uncertainties; more thicknesses.

## Topic 4 (M-4): M–H loops and the extraction of HC and ΔHEB

**What the paper does.** In-plane loops to ±6 kOe at 175, 250, 300 and 380 K after ZFC from 300 K, substrate background subtracted (Fig. 6). HC and ΔHEB from the M = 0 crossings (pp. 7, 9). Offsets ≤ 20 Oe attributed to the magnet's remanent field.

**What standard practice requires.** Field step and sweep rate stated; field calibration against a reference sample for offsets of tens of oersted; loops at enough temperatures to locate transitions; field-cooled loops in both cooling-field signs for exchange bias, and training [C-009, not read; C-007].

**Assessment.** Sound extraction, gaps in sampling and calibration. Pixel reading of Fig. 6a reproduces HC and ΔHEB for 4 nm (crossings −1.08, +1.18 kOe) and 6 nm (−0.41, +0.42 kOe) within ±0.03 kOe. Loop shape at 175 K (descending branch, M in emu cm⁻³ vs H in kOe): 4 nm: ≈ 800 at 0, 700 at −0.4, 560 at −0.8, ≈ −650 at −1.4 and ≈ −730 at −1.5 (Phase 7 re-reading at 600 dpi; the earlier reading gave ≈ −830 at −1.4); 6 nm: ≈ 900 at 0, 770 at −0.3, ≈ −910 at −0.6. About 80% (4 nm, at fields beyond 0.8 kOe) and 85% (6 nm, at ≈ 0.4 kOe) of the moment reverses in one step, which bears directly on D-10 and E-05. Only one temperature lies below 250 K, so HC(T) between 175 and 250 K is unknown and the 200 Oe crossings are interpolations (D-09: 242/234/214/187 K with ln HC, 245/245/226/193 K with HC linear). No calibration of the field offset is shown (E-03); shifts at 250–380 K range from −4 to +18 Oe. No field-cooled loops, no training, no loops below 175 K although M(T) goes to 3 K.

**Claims affected.** D-02, D-09, D-10, E-01, E-03, E-04, E-05.

**What would close it.** Loops every 5–10 K from 175 to 250 K and down to 10 K; field-cooled loops (±); a reference sample for the field offset; the field step.

## Topic 5 (M-5): ZFC/FCW protocol and the switching temperature

**What the paper does.** ZFC: cool 380 → 3 K in zero field; FCW: cool in 200 Oe; both measured warming in 200 Oe (Fig. 9). Tsw = argmax d(MZFC − MFCW)/dT (Eq. 3), a method developed for nanoparticle blocking-temperature distributions [C-006].

**What standard practice requires.** A defined initial state before ZFC (demagnetised or saturated in a stated direction), the residual field during "zero-field" cooling, sweep rate, and the M scale [C-006].

**Assessment.** Mostly sound. The derivative is used only to locate steps, which is legitimate. The remanent state before ZFC is not described, and M is in arbitrary units with no zero, so step heights cannot be compared with MS or with the layer model except as ratios (4 nm: ≈ 48:52). The ZFC rises begin below the temperature at which the loop HC reaches 200 Oe (6 nm rise from ≈ 150 K, HC(175 K) = 410 Oe). That is consistent with thermally activated reversal at a sub-coercive field. It means "Tsw is where HC(Tsw) ≈ Hm" holds only roughly.

**Claims affected.** D-05, D-08, D-09, D-10.

**What would close it.** A stated initial state (e.g. saturate at −6 kOe at 380 K, then set zero field); the residual field; M on an absolute scale.

## Topic 6 (M-6): Controls, references and replication

**What the paper does.** One film per thickness; no capped stack; no single-layer Si/Co or Ir/Co references; TEM samples on carbon rather than Si; XPS on one stack. The Conclusion recommends capped references to others.

**What standard practice requires.** For a causal claim about the oxide: a comparison without it (capped series) and references isolating each layer (C-CONTROLS 1, 3); replicate films for the stack that carries the headline effect.

**Assessment.** Gap, and the most consequential one. The central claims are causal ("the oxide makes ... inequivalent", "produces ... exchange bias"), but there is no measurement in which the oxide is absent, and none that isolates either layer. Every alternative raised in Phase 3 — a Si/Co dead or hard layer, template-driven differences, sample-to-sample variation of the 4 nm stack — would be tested by one of these references.

**Claims affected.** B-04, B-06, C-08, C-09, D-04, D-10, E-04, E-05, F-01, F-02, F-03, F-05.

**What would close it.** A capped series (same stacks with a 2–3 nm protective cap) measured identically, single-layer references, and a second 4 nm stack.

## Topic 7 (M-7): Consistency of values across the paper

**What the paper does.** Reports the same quantities in text, Table 1, figures and the abstract.

**What standard practice requires.** One value per quantity and one list of samples throughout (C-CONSISTENCY 1–3).

**Assessment.** Mostly consistent; the following disagree: MS(175 K) of 4 nm, 863 (Table 1, Fig. 6a) vs ≈ 814 (Fig. 7a); a "3 nm stack" (pp. 9–10, Fig. 12) not in the sample list, with ratios computed for it (E-09); "1–2 nm remain" (Abstract) vs 2.2 nm (Table 1) vs "only 2 nm" (Conclusion); Fig. 4 caption vs panel labels, and σ = 0.2 vs w = 0.29, 2.5 vs 2.6 nm (A-06); Fig. 7b caption says the fits used tox, Eq. (2) has none; text refers to "Fig. 3(ii)" for panel (b); δ denotes both the XRR refraction correction (Eq. 1) and the dead layer (Eq. 2); references [36], [37] have empty years. Values that agree: Tsw (text, Table 1, Fig. 10), HC (text, Table 1, Fig. 8, Fig. 6a), ΔHEB (text, Table 1, Fig. 11), D (text, Fig. 2, Table 1), XRR thicknesses. No duplicated panels were found: the four loops of each panel in Fig. 6 and the ZFC traces in Fig. 9 have different noise.

**Claims affected.** A-06, C-06, E-05, E-09.

**What would close it.** Corrections to the listed items.

## Topic 8 (M-8): Availability

**What the paper does.** "available from the corresponding author upon reasonable request" (p. 11); no code; no supplementary material.

**What standard practice requires.** Data for the main results in a repository with an identifier (C-AVAILABILITY 1).

**Assessment.** Gap. The loops and M(T) curves are the evidence for every magnetic claim, and several findings above (loop shapes, MS normalisation) would be settled from the raw data.

**Claims affected.** none directly.

**What would close it.** Deposit the M–H, M(T), XRR and XPS data with the sample areas.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis reproducible from description | departs | Topics 2, 3 |
| P-3 | Uncertainties on headline quantities | departs | B-03, C-05, E-01; Topics 2–4 |
| P-4 | Uncertainty propagated to derived values | departs | C-09, C-10; Topic 2 |
| P-5 | Calibration of VSM, field, etch rate | not enough detail to tell | E-03; Topics 2, 4 |
| P-6 | Control without the oxide | departs | F-01, F-05; Topic 6 |
| P-7 | Randomization and blinding reported | not applicable | not stated; materials study |
| P-8 | Alternatives tested by measurement | departs | B-06, D-10, E-05, F-01 |
| P-9 | Processing steps described | departs | Topics 2, 3 (XPS fit model, MS normalisation) |
| P-10 | Unprocessed data available | departs | Topic 8 |
| P-11 | Robustness to processing choices | departs | D-09 (interpolation form) |
| P-12 | Evidence proportional to tier | departs | tier-2 headline claims D-10, E-05, F-01 |
| P-13 | Independent lines of evidence | departs | B-04, C-09, D-10 |
| P-14 | Conclusions match results | departs | F-05 ("produces" vs "can create"); E-05 ("1–2 nm") |
| P-15 | Values beyond established limits | complies | C-04 (M0 ≈ bulk) |
| P-16 | Same samples and values throughout | departs | Topic 7 |
| P-17 | Derived numbers recompute | departs | E-09; C-06; most others recompute (Topics 1–3) |
| P-18 | Figures show what text says | departs | D-10, E-05 (loop shapes); C-06 (Fig. 7b caption) |
| P-19 | Separate panels show different data | complies | Topic 7 |
| P-20 | Independent samples stated | departs | one film per thickness; D-04; Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | C-05, E-01 |
| P-22 | Analysis choices disclosed | departs | C-07/B-04 (test on 2 of 4 stacks) |
| P-23 | Scatter consistent with measurement | departs | C-05, C-11; Topic 3 (systematic residuals) |
| P-24 | Overlayer inputs and uncertainty | departs | B-03; Topic 2 |
| P-25 | Oxide established on every stack | departs | B-04 |
| P-26 | Exchange bias properly demonstrated | departs | E-04; Topic 4 |
| P-27 | 1/t scaling tested quantitatively | departs | E-08, E-09 |
| P-28 | Blocking temperature located | departs | E-07 (bracketed by two points only) |
| P-29 | ZFC/FC method and initial state | departs | D-08; Topic 5 (initial state undescribed) |
| P-30 | Layer-resolved switching shown | departs | D-10 |
| P-31 | MS normalisation and fit uncertainty | departs | C-05, C-06; Topic 3 |
| P-32 | Interface partition measured | departs | B-06, C-08 |
| P-33 | Scherrer corrections and bounds | complies | A-03 (stated as lower bound; instrumental correction not stated) |

## Effect on verdicts

No verdict changed: the recomputations in this phase were the ones the Phase 3 verdicts already rest on.
