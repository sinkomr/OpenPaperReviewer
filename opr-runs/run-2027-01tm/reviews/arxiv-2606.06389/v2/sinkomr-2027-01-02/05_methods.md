# Methods deep-dive

## Topic 1: Polarization control and photogalvanic identification

**What the paper does.** Incoherent superposition of the two fibre axes, quarter-wave plate at 45°, half-wave plate sets the ratio (S1.b–c, Fig. S1); difference R − L.

**What standard practice requires.** Dependence of the current on wave-plate angle to separate circular from linear terms, and linearity in intensity [C-008].

**Assessment.** Gap. No angle or ratio dependence, no polarization measurement at the sample, no power stated or varied for Figs. 1 and 3. The internal null at −2.5 < ν < −1.5 is a real strength: it bounds a power imbalance at roughly 8 %.

**Claims affected.** A-02, C-03, D-03, D-04, F-05.

**What would close it.** Angle sweep and power sweep; polarimetry at the sample position.

## Topic 2: Photocurrent imaging and thermoelectric background

**What the paper does.** Raster maps of unpolarized and difference signals with Shockley–Ramo simulations (Fig. 3a–d); filling sweeps at a fixed spot.

**What standard practice requires.** A spatial map separating contact/thermal from bulk signals, which is done.

**Assessment.** Sound for separating dichroic heating from the helicity signal (C-02, F-04). The simulation in Fig. 3d assumes the current direction it illustrates and uses an idealized Hall bar, so it is a consistency check only. Map 3c is shown at one filling; its temperature is not stated.

**Claims affected.** C-02, B-09, F-04.

**What would close it.** Difference maps at a second filling (for example on the electron side) and the second current direction.

## Topic 3: Photovoltage and Seebeck analysis

**What the paper does.** Photovoltage on a second contact pair at 0.3 K; current-loading correction bounded in S2.a.

**What standard practice requires.** Open-circuit measurement or an explicit correction, temperature series.

**Assessment.** Gap. Only one temperature; the 10 % bound does not hold at ν = −2; offsets exceed the bounded term.

**Claims affected.** B-04 to B-08.

**What would close it.** Open-circuit Vph at three temperatures.

## Topic 4: Gating, sample and statistics

**What the paper does.** One device, back gate only (S1.c).

**What standard practice requires.** Stated displacement field, device count, repeat sweeps or uncertainties [JCGM practice, card C-UNCERTAINTY].

**Assessment.** Gap. Sec. III and S1.c disagree on displacement field; no error bars or sweep counts; the claim of Fermi-surface fine structure (C-08) depends on them.

**Claims affected.** A-03, C-08, C-11.

**What would close it.** State the gate configuration; show repeat sweeps.

## Topic 5: Symmetry analysis

**What the paper does.** Eq. (2) and point-group arguments (Sec. IV).

**What standard practice requires.** All groups permitting the measured components, with axes oriented to the sample [C-008].

**Assessment.** The list of groups is right for a stack with inequivalent top and bottom, though that premise is not stated in the normal-incidence step. Gap: one current direction measured.

**Claims affected.** D-01, D-04.

**What would close it.** Both current components against crystal axes.

## Topic 6: BCD modelling and comparison

**What the paper does.** Continuum plus Hartree model (S4), equilibrium dipole compared by shape with CPGE (Fig. 1), pumped mechanism (S3).

**What standard practice requires.** A dc response derived from the stated fields, with units and magnitude at the experimental frequency [C-009].

**Assessment.** Gap: E-06 and E-07 (the standard intraband dipole term, which the paper discounts, would be the route; see E-09); no units on Fig. 1b; strain, hBN mass and angle γ not determined from the device; no WSe2 in the model. The Hartree band model follows published practice [C-003].

**Claims affected.** E-01 to E-09, E-14.

**What would close it.** Full-band CPGE calculation at 0.8 eV in nA, with parameters fixed independently.

## Topic 7: Text, figures and availability

**What the paper does.** Data on request; no code statement.

**What standard practice requires.** Deposited data and a description precise enough to recompute.

**Assessment.** Gap in availability. Text and figure disagreements: sign changes (C-04), Fig. 1b description (E-03), main text against S4.b (E-14), thermalization time (E-12). Labelling slips: Sec. III cites Fig. 3f and 3g where 3e–g and 3h are meant and "Fig 3e" for the 10 K panel (3g); the Fig. 2c caption says "as in (a)" for panel (b); the SM S4.b identities have a misprinted index (E-15).

**Claims affected.** C-04, E-03, E-12, E-14, E-15.

**What would close it.** Correction of text and labels; data deposit with model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 7 (data on request; supplement included) |
| P-2 | Analysis and model code | departs | Topic 7 |
| P-3 | Uncertainties on quantities | departs | Topic 4; C-08 |
| P-4 | Optical calibration | departs | Topic 1; A-01, A-02 |
| P-5 | Condition with no effect | complies | C-05 plateau acts as an internal null |
| P-6 | Alternatives measured | departs | C-02, C-03, E-05 |
| P-7 | Processing steps described | complies | F-04 |
| P-8 | Independent lines of evidence | departs | C-07, D-04, E-09 |
| P-9 | Abstract matched by results | departs | E-09, F-05 |
| P-10 | Internal consistency | departs | C-04, E-03, E-14, A-03, B-07 |
| P-11 | Panels are separate data | complies | Fig. 1a repeats the 4.2 K trace of Fig. 3h without saying so; temperatures differ in fine structure |
| P-12 | Device and sweep numbers | departs | Topic 4 |
| P-13 | Wave-plate dependence | departs | Topic 1; C-03 |
| P-14 | Intensity linearity | departs | Topic 1 |
| P-15 | All point groups | complies | Topic 5; D-01 (right for the asymmetric stack) |
| P-16 | dc current and magnitude | departs | E-06, E-07 |
| P-17 | Agreement at fixed parameters | departs | E-01 to E-04 |

## Effect on verdicts

No verdict changed.
