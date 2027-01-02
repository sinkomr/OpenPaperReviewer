# Phase 5: Methods deep-dive

## Topic 1: Thermal second harmonic

**What the paper does.** Compares the sign of R2ω with the Hall sign (p. 4, ED Fig. 4) and states that currents were chosen to minimize heating.

**What standard practice requires.** Show R2ω ∝ I and test for Joule-heating gradients, since Seebeck and Nernst voltages appear at 2ω [C-001]. TaAs has a large Nernst coefficient [C-014].

**Assessment.** Gap. The Hall-sign test does not address a Nernst voltage, and ED Fig. 3 shows R2ω is not proportional to I; Fig. 2a coincides with its 0.5 mA curves. The relevant Nernst geometry is a gradient along c with B normal to the substrate; substrate cooling alone does not provide it. Separately (reviewer's reasoning), in a bar uniform along its length no local mechanism can give the two faces different longitudinal voltages, so the probe and current geometry needs to be examined.

**Claims affected.** B-03, B-04, B-05, E-01.

**What would close it.** Currents on every figure; R2ω/I against I at several fields; frequency dependence; heat-sinking one sidewall; a heater-driven Nernst measurement.

*Order-of-magnitude note (speculation, not a finding):* the review cannot estimate the gradient, because thermal conductivity at the device scale, contact resistances and currents per figure are not given.

## Topic 2: Controls

**What the paper does.** Side surfaces with current along c (ED Fig. 5).

**What standard practice requires.** A control that differs only in the presence of the effect.

**Assessment.** Gap. Current axis, and probably resistance and heating, differ; side signals are about a fifth of the main ones against the left face and under a tenth against the right face at high field [C-003 for symmetry-allowed polar responses].

**Claims affected.** B-08, B-09, E-01.

**What would close it.** Identical current axis and density on a non-topological polar semimetal with the same FIB recipe.

## Topic 3: Surface condition

**What the paper does.** FIB milling at 30 kV; amorphous layer acknowledged [C-008].

**What standard practice requires.** Characterize the faces that carry the signal.

**Assessment.** Gap. No TEM of TaAs sidewalls; the TEM cited is on NbGe2 [C-009].

**Claims affected.** B-01, C-02, C-06, E-01.

**What would close it.** Cross-section TEM and composition of a measured device; milling-energy series.

## Topic 4: Angular-harmonic analysis

**What the paper does.** Fits θ scans with sin θ, sin 3θ and sin 5θ (Fig. 4, ED Figs. 7–10).

**What standard practice requires.** State the fit procedure and residuals, and test each harmonic's B dependence.

**Assessment.** Gap. Procedure and uncertainties absent; amplitudes do not follow the stated order.

**Claims affected.** D-02 to D-05, D-12.

**What would close it.** Table of harmonic amplitudes and phases against B and I for every device.

## Topic 5: Normalization across devices

**What the paper does.** R_s2ω/JB and 2D/3D γ′ against thickness (Fig. 3, ED Fig. 6).

**What standard practice requires.** One formula, per-point uncertainties, device dimensions.

**Assessment.** Gap. ED Fig. 6b is half what its caption formula gives from Fig. 3; ED Fig. 6a has a 5.8 µm point and a 1.8 µm value that do not match 6b; no uncertainties or dimensions.

**Claims affected.** C-03, C-04, C-05.

**What would close it.** A table of R, ρ, width, thickness, length, current and R2ω per device.

## Topic 6: Data, statistics, uncertainty

**What the paper does.** Names datadryad.org without an identifier; no error bars; nine devices.

**What standard practice requires.** A citable dataset and stated uncertainties.

**Assessment.** Gap.

**Claims affected.** all quantitative claims (caveat only).

**What would close it.** Deposit with a DOI; uncertainties.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 6; D-06, D-11 |
| P-2 | Values and labels agree | departs | A-02, D-10 |
| P-3 | Derived numbers recomputable | departs | C-04; Topic 5 |
| P-4 | Figures match text | departs | B-08, C-03, D-03, D-04 |
| P-5 | Control with effect absent | departs | Topic 2 |
| P-6 | Alternatives tested | departs | Topic 1; B-03 |
| P-7 | Evidence for tier-3 claims | departs | E-01, E-02 |
| P-8 | Conclusions matched to results | departs | D-13, E-02, E-03 |
| P-9 | Processing described | departs | Topic 4 |
| P-10 | Device count consistent | departs | D-07 |
| P-11 | Uncertainties | departs | Topic 6 |
| P-12 | R2ω ∝ I and frequency | departs | B-05 |
| P-13 | Thermal origin excluded | departs | Topic 1 |
| P-14 | Other surface mechanisms | departs | E-01, D-10 |
| P-15 | Damaged surface characterized | departs | Topic 3 |
| P-16 | Harmonics scale with B | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
