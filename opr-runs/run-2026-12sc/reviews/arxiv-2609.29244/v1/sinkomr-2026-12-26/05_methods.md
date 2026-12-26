# Phase 5: Methods deep-dive

## Topic 1: Field rotation and plane calibration

**What the paper does.** Locates the sample plane from minima of G(0) under field tilt (SM III, Fig. S3).

**What standard practice requires.** A residual-angle uncertainty and its effect on the measured quantity, since perpendicular field suppresses these V films far more than in-plane field [C-001].

**Assessment.** Gap. The procedure is a good idea, but no residual is stated; 1° corresponds to 2–6 % of G(0) at 0.5 T (A-03). The caption and text give different calibration fields (0.3 T, 1 T).

**Claims affected.** A-03, D-01, C-05, E-01.

**What would close it.** Tilt series of the φ sweep; a rotated remount of the device.

## Topic 2: Conductance measurement and data processing

**What the paper does.** Current-biased four-probe I–V, numerical dI/dV, normalization by G_N at ±2.5 mV (p. 6, SM IX).

**What standard practice requires.** Differentiation parameters, the rule for G(0) (V = 0 or minimum, since the minimum sits near −0.15 mV), repeat sweeps.

**Assessment.** Mostly sound: the G_N normalization is motivated in SM IX and raw G(V) curves are shown. The differentiation and G(0) rule are not stated, and no repeat sweep shows the scatter at fixed φ. The smooth angular curves and flat G_N indicate small noise.

**Claims affected.** B-02.

**What would close it.** State the procedure; show two sweeps at one field.

## Topic 3: Model and parameter extraction

**What the paper does.** Ballistic, symmetric, zero-temperature, zero-field F/S/F scattering model; reads β/α from a linear relation (Fig. 3(f)).

**What standard practice requires.** Parameters matching the device, propagation of their uncertainties, and a fit to the angular data [C-002, C-003].

**Assessment.** Gap. Model length scale, lobe choice, Z and α are not propagated (C-03, C-05, C-07), and Fig. 3(e) and Fig. S5(a) disagree (C-04). The model itself is fully written out, and the sensitivity plots of SM V are a strength that lets a reader see the dependences.

**Claims affected.** C-03, C-04, C-05, C-07.

**What would close it.** Calculation at the physical k_F d or with disorder; joint fit with uncertainties.

## Topic 4: Controls

**What the paper does.** Above-T_C sweeps, G_N, an S/AF junction and an S/F/F junction (SM VI).

**What standard practice requires.** A control in which the effect should vanish, with comparable sensitivity to artefacts.

**Assessment.** Largely sound and informative: the temperature and G_N controls work, and the Cr junction is nearly flat. The Cr junction's sensitivity to perpendicular field is not shown, and no control keeps the F/S/F device while changing its orientation on the holder.

**Claims affected.** B-03, B-05, D-01.

**What would close it.** Rotated remount; G(0) versus perpendicular field on the control.

## Topic 5: Microscopy

**What the paper does.** Cross-sectional STEM along ⟨100⟩ and ⟨110⟩ (Fig. 4).

**What standard practice requires.** For a symmetry argument, a comparison of the two directions that a C4v interface would make equivalent.

**Assessment.** Sound for structure and defects; gap for the C2v inference.

**Claims affected.** D-04, D-05.

**What would close it.** Plan-view TEM or anisotropic strain mapping.

## Topic 6: Samples, statistics and availability

**What the paper does.** One F/S/F device in detail; a second F/S/F, one S/F/F and one S/AF as points (Fig. S7).

**What standard practice requires.** Number of devices measured, selection rule, device-to-device scatter; data availability statement.

**Assessment.** Gap. The second F/S/F value (≈ 12.5 % against 9.3 %) is not discussed or analysed, although it would change β/α by about a third. No data or code availability statement.

**Claims affected.** B-02, C-05, E-01.

**What would close it.** Report all devices and deposit the sweeps and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Full uncertainties on headline numbers | departs | C-05 |
| P-3 | Calibration residual stated | departs | A-03; Topic 1 |
| P-4 | Control without the effect | complies | B-03, B-05; Topic 4 |
| P-5 | Alternatives excluded by measurement | departs | D-01 |
| P-6 | Protection against expectation | not enough detail to tell | Topic 6 |
| P-7 | Processing described | departs | Topic 2 |
| P-8 | Number of devices adequate | departs | B-02; Topic 6 |
| P-9 | Independent lines of evidence | departs | E-01, D-04 |
| P-10 | Conclusions match results | departs | E-01, E-02, E-03 |
| P-11 | Figures and text agree | departs | C-04; A-03 |
| P-12 | Derived numbers recomputable | departs | A-06 (agrees), C-07 |
| P-13 | Angular symmetry and crystal axes | departs | C-01, D-01 |
| P-14 | Separation from perpendicular-field effect | departs | D-01 |
| P-15 | Robustness of β/α to parameters | departs | C-03, C-05, C-07 |
| P-16 | Microscopy shows matching anisotropy | departs | D-04, D-05 |

## Effect on verdicts

No verdict changed.
