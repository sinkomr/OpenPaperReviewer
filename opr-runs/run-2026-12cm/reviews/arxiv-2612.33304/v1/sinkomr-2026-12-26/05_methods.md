# Phase 5: Methods deep-dive

## Topic 1: Multi-exponential fitting and model order

**What the paper does.** Fits ΔR/R with A0 plus two exponentials up to 80 K and three from 90 K (Eq. 1, S2, S8), by fminsearch, with uncertainties from a separate orthogonal-distance regression.

**What standard practice requires.** Unverified judgement (no source opened): residuals or a goodness measure for the chosen order, stated fit window and starting values, and a fixed model across a range where parameters are compared.

**Assessment.** Gap. R² is defined (Eq. S10) and never reported. The order changes exactly where τ1, τ2 and τ2/τ1 step. Sound: error bars are shown on the times, and Fig. S5 openly overlays both models.

**Claims affected.** A-02, B-03, B-04, B-01, B-02. Fig. S5(a,b) shows that a third term adds nothing at 7 or 80 K, which supports the choice of order; what is missing is a fixed-order comparison of the parameters.

**What would close it.** Both model orders fitted from 60 to 130 K with residuals.

## Topic 2: Residual and FFT analysis

**What the paper does.** Subtracts the fitted background and Fourier transforms the residual (Figs. 4c,d; 5).

**What standard practice requires.** Unverified judgement on thresholds: state window, padding and apodization; a feature needs several periods in the window; time-domain Brillouin frequencies relate to velocity through f = 2nv cos θ/λ [C-010].

**Assessment.** Gap. None of the window parameters is stated. The bin spacing is about 2 GHz, equal to the whole reported LFC shift. The residual is a few chirped cycles, for which a single FFT maximum is a poor frequency estimate; the time traces carry the clearer information (C-02, D-01).

**Claims affected.** C-02, C-03, C-06, C-08.

**What would close it.** Damped, chirped sinusoid fits in the time domain; a longer delay record.

## Topic 3: Heating

**What the paper does.** Single-pulse estimate (S6, Table TS2).

**What standard practice requires.** Unverified judgement: at 250 kHz and low temperature, also the average-power rise; state the optical constants.

**Assessment.** Gap at 7 K; adequate at 294 K. An order-of-magnitude estimate by this review (absorbed 0.8 mW, σ = 25 µm, κ assumed 1-5 W/(m K)) gives 1-6 K of steady heating.

**Claims affected.** A-03, D-05.

**What would close it.** A measured or modelled spot temperature; fluence series at several base temperatures.

## Topic 4: Consistency between data series

**What the paper does.** Reports temperature series at 155 µJ/cm² and fluence series at 7 and 294 K.

**What standard practice requires.** The same condition gives the same value within the quoted uncertainty (a matter of logic).

**Assessment.** Sound at 7 K (τ2 and A(P1+P2) agree) and for back-to-back runs (Fig. S3). Gap at 294 K: τ values differ by about two and A(P1+P2) changes sign.

**Claims affected.** A-05, B-01, D-03, D-04.

**What would close it.** Disclosure of what differed, and a repeat.

## Topic 5: Controls for a magnetic origin

**What the paper does.** Compares temperatures and two fluence series; compares times with −dM²/dT from magnetization.

**What standard practice requires.** A comparison where the magnetic effect is absent or tuned independently: an applied field, a related non-ordering compound, or a direct magnetic probe (unverified judgement).

**Assessment.** Gap. Temperature changes heat capacity, expansion, optical constants and magnetic order together. The −dM²/dT proxy is negative below about 70 K and cannot stand for a heat capacity there.

**Claims affected.** B-02, B-06, B-08, C-08, D-05, E-01, E-02.

**What would close it.** Field-dependent pump-probe or Kerr measurements; measured specific heat and elastic constants.

## Topic 6: Samples, derived constants and availability

**What the paper does.** Uses crystals characterized in earlier work [C-001]; takes n, B and ν from other sources; gives no data or code statement.

**What standard practice requires.** Characterization of the measured crystal, sources for constants, available data (C-AVAILABILITY).

**Assessment.** Gap. Orientation, number of crystals and spots are not stated; n rests on a source not accessed [C-009]; B and ν belong to other compounds. Sound: the pump-probe set-up is described in useful detail (pulse width, repetition rate, spots, fluences, instrument response, balanced detection).

**Claims affected.** A-04, A-06.

**What would close it.** Those disclosures and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties carried through | departs (frequencies have none) | C-02, C-03 |
| P-3 | Control where effect absent | departs | Topic 5 |
| P-4 | Ordinary alternatives tested | departs | Topics 1-3, 5 |
| P-5 | Processing steps described | not enough detail to tell | Topics 1, 2 |
| P-6 | Robustness to analysis choices | departs | Topics 1, 2 |
| P-7 | Conclusions match results | departs | E-01, E-02, D-05 |
| P-8 | Same conditions, same values | departs at 294 K | Topic 4 |
| P-9 | Derived numbers recompute | complies for velocities and ratios; heating not recomputable | A-03, A-04, C-04 |
| P-10 | Samples, spots, runs stated | departs (runs only) | Topic 6 |
| P-11 | Values within physical limits | departs | B-06, C-08 |
| P-12 | Frequencies against FFT resolution | departs | Topic 2 |
| P-13 | Plausible sound velocity | departs for the LFC | C-06 |
| P-14 | Model order justified and fixed | departs | Topic 1 |
| P-15 | Cumulative heating estimated | departs | Topic 3 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed several verdicts; see 07_verification.md.
