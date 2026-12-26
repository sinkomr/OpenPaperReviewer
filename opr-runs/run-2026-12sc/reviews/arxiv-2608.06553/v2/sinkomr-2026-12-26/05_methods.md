# Phase 5: Methods deep-dive

## Topic 1: Kinetic-inductance measurement and field compensation

**What the paper does.** Three lumped-element resonators on one line; circle fits; at every in-plane field a B⊥ sweep with a heat pulse at each point, taking the highest frequency (SI III, Fig. S3).

**What standard practice requires.** Control of out-of-plane field and vortices; Al/InAs vortex response is strong and anisotropic [C-008].

**Assessment.** Sound in design. Field cooling at each point and narrow wires are strong safeguards. Gaps: no α, bath temperature, microwave power, number of cool-downs or uncertainty on the compensation.

**Claims affected.** A-01, A-03, A-04, A-05, D-09.

**What would close it.** State α, temperature and power; show a repeat sweep and a power sweep.

## Topic 2: Controls

**What the paper does.** Al/GaAs resonators of the same geometry, field and angle sweeps (SI IV).

**What standard practice requires.** A reference without the 2DEG, as here; hybrid-resonator work separates Al and InAs contributions [C-001].

**Assessment.** Sound for excluding Al depairing, circuit and vortex effects. The control film is given as 8 nm and as 10 nm, against 5 nm Al in the heterostructure. It does not test effects within the proximitized 2DEG.

**Claims affected.** A-06, A-07, A-08, A-09, C-07.

**What would close it.** State the thickness; optionally a hybrid with a different interface transparency.

## Topic 3: Device-to-device consistency

**What the paper does.** One resonator per orientation, with different width (45°: 400 nm), frequency (4.9, 5.7, 9.7 GHz) and, for 90°, a lithography mistake (SI II, V).

**What standard practice requires.** Separating crystal orientation from device variation needs replicates.

**Assessment.** Gap. The 90° device responds three to five times less than the others at the same field-current angle (Fig. S6g), is dropped from the model comparison without comment, and the SI calls the orientation effect little.

**Claims affected.** B-06, D-01, D-08.

**What would close it.** Several wires per orientation at matched frequency; report the 90° fit.

## Topic 4: Modelling and fitting

**What the paper does.** Clean two-layer BdG model; T = Teff; curves rescaled to data; γ⊥ = 4γ∥ (SI VIII); three scenarios (Fig. 4).

**What standard practice requires.** Disorder in the 2DEG for quantitative superfluid density [C-002]; residuals and parameter uncertainties for model comparison.

**Assessment.** Gap. ħ/τ estimated from the mobility of [C-003] is about 1.8 meV against Δ0 = 0.08 meV. Scales are fitted per direction, so the anisotropy size is not predicted; the three scenarios coincide within the data's spread; no residuals or errors; Δ0 is unsourced.

**Claims affected.** C-05, C-06, D-01, D-02, D-04, D-05, D-07, D-08, D-09.

**What would close it.** A disordered-model fit with one common scale, stated residuals, and a measured Δ0 and mobility.

## Topic 5: Consistency between measurements

**What the paper does.** Field sweeps (Fig. 2a–f), angle sweeps (Fig. 2i,j), temperature sweeps (Fig. S7), converted ΔD/D (Fig. 4).

**What standard practice requires.** The same state should give the same number in each.

**Assessment.** Mostly consistent (Fig. 2 and Fig. 4 agree through α ≈ 0.8 and 0.64; Fig. S7 at 60 mT agrees with Fig. 2a). Gaps: Fig. 2(j) at 75 mT is smaller than Eq. 3 allows from Fig. 2(a); the 45°/135° data of the 0° device step near 0.11 T.

**Claims affected.** B-04, D-03.

**What would close it.** Overlay plots and a repeat of the 45° sweep.

## Topic 6: Availability

**What the paper does.** Supplementary Information is included; no data or code statement.

**What standard practice requires.** Data and fitting code for a model-comparison claim.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit the resonance fits and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | claims D-05, C-06; Topic 4 |
| P-3 | Controls and nulls | complies | claims A-06, A-08; Topic 2 |
| P-4 | Processing stated | not enough detail to tell | claim A-03; Topic 4 |
| P-5 | Evidence proportional to wording | departs | claims E-02, E-03, D-08 |
| P-6 | Internal consistency | departs | claims A-07, B-04, B-06, D-03; Topic 5 |
| P-7 | Replication | departs | claim B-06; Topic 3 |
| P-8 | Vortex exclusion | complies | claims A-04, A-05; Topic 1 |
| P-9 | 2DEG separated from Al | complies | claim A-09; Topic 2 |
| P-10 | Disorder in theory | departs | claims C-05, D-07; Topic 4 |
| P-11 | Fit discriminates mechanisms | departs | claims D-01, D-02; Topic 4 |

## Effect on verdicts

No verdict changed.
