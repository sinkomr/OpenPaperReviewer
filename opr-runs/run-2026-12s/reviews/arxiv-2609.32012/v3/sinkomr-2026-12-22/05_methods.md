# Methods deep-dive

## Topic 1: Low-temperature structure
**What the paper does.** Room-temperature powder XRD refined in I41md (Fig. S1); infers P43 from the literature and a ρ(T) kink.
**What standard practice requires.** Diffraction below the transition on the studied crystals [C-001].
**Assessment.** Gap. The premise of the whole paper is not measured.
**Claims affected.** A-01, A-02, A-04, D-02, E-01.
**What would close it.** Single-crystal diffraction below 100 K, with Flack parameter.

## Topic 2: Extraction of the anomalous Hall conductivity
**What the paper does.** σxy = ρyx/ρxx²; line fit over 9–14 T extrapolated to H = 0, repeated to 30 K (p.6).
**What standard practice requires.** Separation with measured magnetisation, ρyx = R0H + Rs M [C-006], with care in fluctuating regimes [C-007].
**Assessment.** Gap. The intercept equals the anomalous term only if M is constant over the fit window. Fig. 2e shows it is not above a few kelvin.

Review estimate (calculation, not a fit to the authors' data). Assumptions: σA(H,T) = k M(H,T)/Ms with k independent of T; a linear ordinary term (it drops out of the intercept); a self-consistent mean-field doublet, m = M/Ms = tanh[(µs µB H/kB + θ m)/T], µs µB = 1.71 µB (the measured saturation moment), µB/kB = 0.6717 K/T. Intercept b = ȳ − s H̄ of the least-squares line over 9–14 T (501 points). θ = 5.25 K is set so that M at 10 K, 7 T is 1.45 µB, as read in Fig. 2e; it then gives 0.83 at 20 K and 0.53 at 30 K (read: 0.9, 0.6). θ = 0 (no exchange) is the second case.

| T (K) | 1.8 | 5 | 7 | 8 | 10 | 12 | 16 | 20 | 26 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|
| b/k, θ = 5.25 K | 1.00 | 0.99 | 0.95 | 0.91 | 0.80 | 0.68 | 0.44 | 0.27 | 0.14 | 0.09 |
| b/k, θ = 0 | 1.00 | 0.93 | 0.77 | 0.69 | 0.53 | 0.40 | 0.23 | 0.14 | 0.07 | 0.05 |

Fig. 4a gives about 1.0 up to 7 K and about 0.11 (55/500) at 30 K. The temperature where the fall starts depends on θ, and M in the 9–14 T window was not measured, so the estimate shows that the procedure can produce the crossover, not that it accounts for every point. At 1.8 K the value just above saturation (about 430) is also below the fitted 500.

**Claims affected.** C-04, C-06, C-08, C-09.
**What would close it.** Fit each isotherm with measured M(H,T); report Rs(T) or σA/M with fit-window variation.

## Topic 3: Transport uncertainties and sigma_xx
**What the paper does.** Four-probe, symmetrised data; no uncertainties, no sample count; the field at which σxx is taken is not stated.
**Standard practice.** Geometric-factor uncertainty (enters σxy squared through ρxx) and field of σxx.
**Assessment.** Gap for absolute values; sound for symmetrisation and the hysteresis loops.
**Claims affected.** C-04, C-07, C-11.
**What would close it.** State errors, samples, σxx definition.

## Topic 4: Thermodynamics and magnetisation
**What the paper does.** Cp to 50 mK, LaGaGe phonon reference, M to 0.4 K, AC susceptibility.
**Assessment.** Sound and broad for establishing ordering and anisotropy; gap for γ and TK (no uncertainties, fit windows overlap magnetic and crystal-field terms).
**Claims affected.** B-06, B-07.
**What would close it.** In-field Cp, independent Kondo scale.

## Topic 5: Calculations
**What the paper does.** DFT with 4f in core; Wannier AHC; slave-boson Anderson model with chosen parameters.
**Standard practice.** An AHC calculation must state the time-reversal breaking; model parameters tied to data.
**Assessment.** Gap: Fig. S5 shows nonzero σxy for a paramagnetic state (Onsager relations require zero linear σxy); the toy model sets mM freely and TK ≃ 0.2t. The symmetry analysis is sound.
**Claims affected.** C-09, C-10, D-02, D-03, D-04.
**What would close it.** Spin-polarised P43 calculation; DMFT; fixed mM.

## Topic 6: Availability
**What the paper does.** No data or code statement; refs. [22] and [82] unpublished.
**Assessment.** Gap. **Claims affected.** none directly.
**What would close it.** Deposit M(H,T), ρxx, ρyx and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis reproducible | not enough detail to tell | Topic 5 |
| P-3 | Stated uncertainties | departs | Topic 3 |
| P-4 | Geometry error propagated | departs | Topic 3 |
| P-5 | Controls | departs | claim A-04 |
| P-6 | Alternatives measured | departs | claim C-06 |
| P-7 | Processing described | complies | Methods p.8–9 |
| P-8 | Fit-window robustness | departs | Topic 2 |
| P-9 | Independent evidence | departs | claim E-01 |
| P-10 | Conclusions match results | departs | claim C-08 |
| P-11 | One value per quantity | departs | Minor points (TN, TK, legends) |
| P-12 | Sample count | departs | Topic 3 |
| P-13 | Low-T diffraction | departs | Topic 1 |
| P-14 | AHE with M(H,T) | departs | Topic 2 |
| P-15 | Side jump separated | departs | claim C-07 |
| P-16 | TRS breaking in calculation | departs | Topic 5 |
| P-17 | 4f itinerancy checked | departs | claim D-02 |

## Effect on verdicts
No verdict changed.
