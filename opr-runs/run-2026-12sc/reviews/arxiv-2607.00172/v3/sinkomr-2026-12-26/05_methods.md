# Methods deep-dive

## Topic 1: Notch measurement and circle fit (set-up 1)

**What the paper does.** Spiral glued over a CPW; complex notch model with impedance-mismatch angle; errors from the fit covariance (App. B); −50 dBm.

**What standard practice requires.** Diameter-corrected complex fit with uncertainties (P-11; [C-009, C-010]).

**Assessment.** Sound. Undercoupling is shown (Fig. 8). Gaps: no power sweep, one cooldown, per-point errors not visible.

**Claims affected.** A-01, A-02, C-08.

**What would close it.** Power sweep at 2 K and a repeat cooldown.

## Topic 2: Two-port inductance extraction (set-up 2)

**What the paper does.** Series R–L with shunt C to ground, fitted to four S-parameters up to 200 MHz, with a complex affine background fitted from the first cryogenic set; bond-wire subtraction (Apps. C–E).

**What standard practice requires.** A calibration or a stated sensitivity to the correction, and a standard known better than the claimed precision (unverified judgement).

**Assessment.** A useful independent route with a commercial-part check; the check is at one value and 5 % tolerance, and the correction's effect on L is not shown.

**Claims affected.** A-03, A-04, B-02, B-08.

**What would close it.** Correction coefficients and the spread in L when they are varied.

## Topic 3: Field alignment and history

**What the paper does.** Zero-field-cooled up-sweeps, warm-up between sweeps; no decreasing branch; angle not measured (p. 5); different sessions have different angles.

**What standard practice requires.** Measured or swept angle (unverified judgement).

**Assessment.** Gap. It bears on the field reconstruction, the vortex attribution and BQ. The warm-up above Tc and the disclosure of missing hysteresis data are sound.

**Claims affected.** B-08, B-09, B-10, C-07, D-05, D-07, E-02.

**What would close it.** An angle sweep or vector-magnet alignment.

## Topic 4: Modelling and fits

**What the paper does.** Eqs. 3–5 for L(T); Eq. 6 for Qi(T); Eq. G1 for BQ(w).

**What standard practice requires.** Parameter uncertainties, residuals and identifiability.

**Assessment.** The L(T) fit is good. The Qi(T) fit does not describe the data. Eq. G1 has more free parameters than the data determine. Only App. A's formula name is wrong [C-001].

**Claims affected.** B-01, B-02, C-01, C-03, C-04, D-04, D-05, D-06.

**What would close it.** Residual plots, uncertainties, and a list of fixed and free parameters.

## Topic 5: Devices and replication

**What the paper does.** Six designs; some second devices (D2, D2†); one film.

**What standard practice requires.** Stated number of devices per result.

**Assessment.** Gap: mostly one device per design and data set; width equals gap in every design.

**Claims affected.** B-06, D-03, E-03.

**What would close it.** Replicates of one design on one mounting.

## Topic 6: Consistency and availability

**What the paper does.** Table I, figures and text; data deposit cited.

**What standard practice requires.** Matching values and accessible data.

**Assessment.** Mostly consistent: digitised Qi, f0 and BQ agree with Table I and Fig. 5. Differences: Cself 45 (Table I) and 44 fF (text); D2 f0 2.26 GHz (Table I) against 2.2535 GHz (Figs. 3a, 8); D2 zero-field f0 2.2492 GHz in Fig. 3b against 2.2536 GHz in Fig. 3a; D4–D6 temperature data used in Fig. 5a are not shown. The deposit was not reachable.

**Claims affected.** A-06, A-07, D-01.

**What would close it.** Correct Table I, state why the two D2 zero-field values differ, show D4–D6 data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | not enough detail to tell | A-07 |
| P-2 | Uncertainties and propagation | departs | A-04, A-06, B-02 |
| P-3 | Calibration and its effect | departs | A-04; Topic 2 |
| P-4 | Known-standard or repeat control | complies | A-03; Topic 2 |
| P-5 | Alternatives tested by measurement | departs | B-08, C-07, C-10 |
| P-6 | Processing described and robust | departs | A-04, C-06 |
| P-7 | Conclusions match results | departs | B-09, E-01, E-02 |
| P-8 | Values agree and recompute | departs | C-03, D-04, D-06; Topic 6 |
| P-9 | Number of independent devices | departs | B-06; Topic 5 |
| P-10 | Scatter and exclusions | not enough detail to tell | B-07; Topic 1 |
| P-11 | Circle-fit practice | complies | Topic 1 |
| P-12 | Extraction checked to claimed precision | departs | A-03 |
| P-13 | Geometric formula and accuracy | departs | A-05 |
| P-14 | Loss model test and residuals | departs | C-01, C-03, C-04 |
| P-15 | Field alignment and hysteresis | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
