# Phase 5: Methods deep-dive

## Topic 1: Conducting-AFM statistics and replication

**What the paper does.** Hundreds of I-V traces per state at random positions on one or two films per molecule and batch (Table S3); log-normal fits to |I| at ±0.75 V; G(0) from the arithmetic mean I-V; two batches reported side by side (Tables 1, 2).

**What standard practice requires.** Log-normal statistics with methods that tolerate outliers, for single monolayers and for comparing them [C-009]. That the film, not the trace, is the unit for comparing molecules is this review's judgement.

**Assessment.** Sound: large trace counts, full distributions shown, a second batch reported in full although it disagrees. Gap: traces are repeats on a film, so each spacer comparison rests on one film per batch or a pooled pair; no between-film uncertainty is given; two different estimators (log-normal current, arithmetic-mean G) order AZ2 and AZ3 differently.

**Claims affected.** B-03, B-04, B-05, F-03.

**What would close it.** Three or more films per molecule and one ratio estimator with its between-film spread.

## Topic 2: Trace rejection and instrument range

**What the paper does.** Rejects traces at compliance (5×10⁻⁷ A), with steps, or at the noise floor (pp. 31-32).

**What standard practice requires.** Disclosed rules, with their effect on the reported distribution (unverified judgement).

**Assessment.** Rules are disclosed and counts tabulated. Gap: cis-state currents near ±1 V reach compliance (Fig. 1e), so rejection truncates the distribution; 64% of AZ1 cis traces in batch #2 are rejected, cause not broken down. Measurement near the noise floor matters for AZ2 after heating (peak at 25 pA).

**Claims affected.** A-04, D-03.

**What would close it.** A gain setting that does not clip the cis state, and rejections counted by cause.

## Topic 3: Irradiation, isomer population and kinetics

**What the paper does.** Fibre-coupled LEDs, power measured at the sample position, tip lifted, I-V in the dark (p. 34); current used as a proxy for isomer fraction, which the paper states (p. 9).

**What standard practice requires.** Isomerization depends on the irradiation wavelength, and cis returns thermally as well as optically [C-010].

**Assessment.** Sound: photon-dose axis, measured powers, and a plain statement that current is an indirect probe. Gap: wavelength differs between molecules and batches; no spectroscopic population; saturation not shown; time between irradiation and measurement not given; AZ2's time axis differs between Fig. 4 and Figs. 1 and S11.

**Claims affected.** B-06, C-01, C-02, C-04, C-06, C-07.

**What would close it.** Dose series to saturation at stated wavelengths with an optical measure of cis fraction.

## Topic 4: Single-level-model fitting

**What the paper does.** Fits every trace with Eq. S4 over ±1 V, N = 10, and tests N = 5 and 20 (pp. 33-34).

**What standard practice requires.** Interpret only what the data determine; the combined coupling is the determinable quantity [C-001].

**Assessment.** Sound: the model, N and its effect are written out, and Γ is called effective. A zero-bias check reproduces the measured G of pristine AZ1 to within 15%. Gap: Γ1 and Γ2 are tied to the voltage division, so their equality is imposed by symmetry of the data; fit quality and correlations are not reported for individual traces; TVS is shown for one molecule.

**Claims affected.** D-04, F-01, F-06.

**What would close it.** Report Γ1Γ2 (or its square root), or fit the voltage-division factor independently.

## Topic 5: DFT+NEGF

**What the paper does.** One relaxed geometry per isomer, gold top contact at van der Waals distance, PBE transmission (pp. 13-15, 42-43).

**What standard practice requires.** GGA level alignment limits accuracy of conductance and sometimes of trends [C-005]; switching sign depends on contact geometry [C-002].

**Assessment.** Sound: parameters are given, convergence is stated, and the AZ4 disagreement is reported. Gap: no conformer or contact-distance sampling; the top-electrode spacing in each isomer is not reported, so length and orientation are not separated.

**Claims affected.** E-02, E-04, E-05, F-02, F-04.

**What would close it.** T(E_F) over conformers and spacings, with a level correction.

## Topic 6: Synthesis, monolayers and availability

**What the paper does.** Synthesis with NMR and HRMS; ellipsometry; SAMs from TMSE-protected molecules; data on request (p. 17).

**What standard practice requires.** Characterization consistent with structure; evidence of the monolayer; accessible data.

**Assessment.** Sound: thickness is measured per batch with its uncertainty. Gap: listing errors (A-01); area formula (A-03); the monolayer paragraph does not say how the TMSE group is removed (a cited study reports direct adsorption for a related molecule [C-007]) and no XPS is given; no data repository or code.

**Claims affected.** A-01, A-03.

**What would close it.** Corrected SI, XPS of the SAMs, and deposited I-V data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Values agree across sections | departs | claims B-03, B-06, D-02 |
| P-3 | Derived numbers recompute | departs | claims A-03, E-04; ratios in Tables 1, 2 do recompute |
| P-4 | Figures match text | departs | claims B-03, C-03 |
| P-5 | Control without switching | not enough detail to tell | claims B-01, C-07; reversal is the only internal control |
| P-6 | Alternatives tested | departs | claims F-01, F-03 |
| P-7 | Conclusions match results | departs | claims B-03, C-02 |
| P-8 | Independent units | departs | Topic 1 |
| P-9 | Rejection rules and effect | departs | claim A-04; Topic 2 |
| P-10 | Uncertainties on ratios | departs | Topic 1 |
| P-11 | Instrument range and dose calibration | departs | Topic 2; dose is measured, Topic 3 |
| P-12 | Log-normal comparison between samples | departs | Topic 1 |
| P-13 | Fit identifiability | departs | claim D-04; Topic 4 |
| P-14 | Isomer population and wavelength | departs | Topic 3 |
| P-15 | Length against coupling | departs | claim F-01 |
| P-16 | DFT accuracy respected | departs | claims E-02, E-05; Topic 5 |
| P-17 | NMR and HRMS consistency | departs | claim A-01 |

## Effect on verdicts

No verdict changed.
