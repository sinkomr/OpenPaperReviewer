# Phase 5: Methods deep-dive

## Topic 1: Absolute scale of the pulsed magnetization

**What the paper does.** Compensated-coil M(H) on a 14.1 mg crystal (Fig. 2a), called absolute; SQUID χ on a 24.6 mg crystal (Fig. 3a). No calibration is described.

**What standard practice requires.** Pulsed induction signals are calibrated against a static measurement, and the low-field slope is compared [C-008].

**Assessment.** Gap. At 20 T, M is 0.19 µB/U (0°) and 0.25 (41.5°); χH from Fig. 3a is 0.30 and 0.40. The ratio is 0.62–0.63 at both angles. [C-008] shows about 0.25 µB at 20 T for H ∥ b. χ below Hm is not expected to fall with field (the curves of Fig. 2a are straight or slightly convex), so the gap is not physics. A linear background would leave the jumps intact; a scale error would rescale ΔM and ∂Hm/∂pb. The angle ratio 0.25/0.19 = 1.32 matches the tensor mix (1.32), which shows M is the component along H.

**Claims affected.** B-01, C-02, C-04.

**What would close it.** Calibration procedure and an overlay of M(H) with SQUID data on the same crystal.

## Topic 2: Magnetostriction

**What the paper does.** Fibre Bragg grating along b, same fibre mounting at all angles, ≃5.2 kHz spectra; step taken between extrapolated plateaus (Fig. S2).

**What standard practice requires.** Plateaus on both sides and agreement between sweeps [C-009].

**Assessment.** Sound for the step height: eight angles, up and down sweeps, plateaus clear. The step is crossed in one to three samples, so its width and shape are not resolved. Not detaching the fibre between angles is good practice for relative values.

**Claims affected.** B-02, C-03.

**What would close it.** Stated strain noise; angle calibration.

## Topic 3: Susceptibility against angle

**What the paper does.** χ(T) at 1 T at twenty angles; amplitude Δ(∂χ/∂T) between the peak and the 50–60 K value.

**What standard practice requires.** In linear response the component along H in the b–c plane is χb cos²θ + χc sin²θ (derivation: M = χ·H with χ diagonal by orthorhombic symmetry, projected on H).

**Assessment.** Gap. The tensor form was not used, and it reproduces Δ(∂χ/∂T)(θ) from the 0° and 90° curves to within 0.19×10⁻⁴. The digitized χ(33°) curve sits 0.35–0.5×10⁻³ above the tensor mix at all temperatures, and its maximum lies above both principal-axis maxima, which linear response forbids; the 41° curve is 0.2–1×10⁻³ high. This points to run-to-run offsets of a few per cent (holder background, mass or angle), not reported. The offset is nearly constant at high T, so it largely cancels in ∂χ/∂T.

**Claims affected.** D-02, D-03, D-07, E-06.

**What would close it.** Plot χ(θ) minus the tensor mix; state the background subtraction.

## Topic 4: Angles and alignment

**What the paper does.** φ = 0±5° in figure insets; θ without uncertainty; separate crystals and mounts.

**What standard practice requires.** Stated θ and φ calibration; tilts towards a change Hm and ΔM strongly [C-001].

**Assessment.** Gap. Hm from magnetization exceeds Hm from magnetostriction by up to about 3 T.

**Claims affected.** B-04, C-06.

**What would close it.** Orientation of each mount after mounting, or simultaneous measurement.

## Topic 5: Extrapolation to the endpoint

**What the paper does.** "Linear extrapolations" with ±10° and ±10 T; a dashed guide for ΔM in Fig. 4; no strain fit shown.

**What standard practice requires.** A fit with stated range and form; near a critical endpoint the jump closes nonlinearly [C-014].

**Assessment.** Gap. Results range from about 50° to no zero below 90° with the choice of data and form (claim E-01). The measured range stops well short of the claimed endpoint.

**Claims affected.** E-01 to E-05, F-01.

**What would close it.** Jump measurements above 60 T at 45–65° and a stated fit.

## Topic 6: Uncertainty, replication and availability

**What the paper does.** One crystal per technique; errors on ΔM and the strain step without stated origin; none on Δ(∂χ/∂T) or ∂Hm/∂pb; no data statement.

**What standard practice requires.** Stated uncertainty components and data access.

**Assessment.** Gap, minor for the measured trends.

**Claims affected.** C-02, C-04, E-01, E-02.

**What would close it.** Error budget; deposit of M(H), ΔL/L(H) and χ(T).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainty stated and propagated | departs | Topic 6; E-01, C-04 |
| P-3 | Calibration described | departs | Topic 1 |
| P-4 | Null case and alternatives | departs | E-06, C-05 |
| P-5 | Jump constructions and backgrounds | complies | Figs. S1–S3; Topic 2 |
| P-6 | Evidence proportionate to conclusion | departs | E-03, E-04, E-05 |
| P-7 | Consistent, recomputable values | departs | C-04, A-06, D-01 |
| P-8 | Samples and scatter | not enough detail to tell | Topic 6 |
| P-9 | Two magnetometries agree | departs | Topic 1 |
| P-10 | Projection separated from physics | departs | C-05, C-06 |
| P-11 | Step resolution and Clapeyron check | complies | Topic 2; C-04 |
| P-12 | Tensor form of χ | departs | Topic 3 |
| P-13 | Justified extrapolation form | departs | Topic 5 |
| P-14 | Endpoint consistent with Hm(θ) | departs | E-02 |

## Effect on verdicts

No verdict changed.
