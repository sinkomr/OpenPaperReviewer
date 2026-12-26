# Methods deep-dive

## Topic 1: time-resolved RIXS and XAS as used

**What the paper does.** O K RIXS at the ZRS resonance with 68.4 meV resolution at one momentum, with XAS by fluorescence yield recorded alongside and used to correct timing drift (p. 7).

**What standard practice requires.** Sound use of an established instrument. Where the pump moves the resonance, a check of the incident-energy dependence (unverified judgement).

**Assessment.** Sound for detecting spectral changes; gap: the pumped ZRS resonance shifts by up to +103 meV (Fig. 2d) and no pumped or equilibrium incident-energy map is shown.

**Claims affected.** B-05, D-02, D-08.

**What would close it.** RIXS at several incident energies, pump on and off.

## Topic 2: pump conditions and heating

**What the paper does.** 800 nm, up to 10 mJ/cm², 1.1 MHz within trains, cryostat at 24 K (p. 7). Fluence is the peak value of a Gaussian spot.

**What standard practice requires.** A statement of heating per pulse and accumulated; a single-pulse estimate for a bulk crystal of a related cuprate gives a rise of about 100 K at 10 mJ/cm² [C-001].

**Assessment.** Gap: no heating estimate. The x-ray spot (360 µm high) against a 640 µm pump (both FWHM) also means the probed region sees about 80 to 100% of the quoted peak fluence in the vertical direction (calculation); this is a small correction.

**Claims affected.** A-02, A-03, E-05.

**What would close it.** Thermal model or in situ check; repetition-rate dependence.

## Topic 3: peak fitting and time-trace fitting

**What the paper does.** Five-peak fit; detailed-balance factor removed for the plasmon after t0; time traces fitted by step-plus-exponential with free σ, t0, amplitude and offset per trace and shared τ per doping (Supp. Note 4).

**What standard practice requires.** Fitted parameters reported; resolution fixed by an independent measurement or shown to agree with it; robustness to line shape shown [C-001 reports its cross-correlation and decay constants].

**Assessment.** Gap. σ, t0 and τ are not reported; alternative line shapes are mentioned without results; the CT width narrows at t0 (Supp. Fig. 12) without discussion in the main text; error bars are fit errors only.

**Claims affected.** A-04, A-05, C-04, C-06, D-01, E-01.

**What would close it.** A parameter table and a comparison of shifts across peak models.

## Topic 4: controls

**What the paper does.** Negative delays as baseline; fluence and doping series. The undoped film is measured only by XAS.

**What standard practice requires.** A condition in which the claimed mechanism is absent or reversed (card C-CONTROLS).

**Assessment.** The series are a real strength: the shift scales with fluence and doping and recovers. Gap: no condition separates field dressing from carrier population (no detuning, polarization or cross-correlation test).

**Claims affected.** E-01, E-05, G-01.

**What would close it.** Pump photon energy above and below the CT scale; in-plane versus out-of-plane polarization; better time resolution.

## Topic 5: model calculations

**What the paper does.** Four-cell exact diagonalization, time-dependent and Floquet, plus a second-order high-frequency reduction.

**What standard practice requires.** Stated drive amplitude and pulse width, convergence checks, and use of the high-frequency expansion where ħΩ is large [C-005].

**Assessment.** The agreement of the two many-body calculations is a useful internal check. Gaps: A0(F) and σ not stated; equilibrium peak 0.37 eV high; second-order formulas give the opposite sign to the one described.

**Claims affected.** F-01, F-02, F-03, F-05, F-06, F-07.

**What would close it.** Publish amplitudes and code; replace or correct Supp. Note 5.

## Topic 6: data and code

**What the paper does.** Raw XFEL data DOI given; "Zenodo" without identifier; code on request.

**What standard practice requires.** Identifiers for processed data and code (card C-AVAILABILITY).

**Assessment.** Gap (minor): Zenodo record not identified; code not deposited. The XFEL DOI was not opened in this review.

**Claims affected.** none.

**What would close it.** Give the Zenodo DOI and deposit the fit and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Samples and values consistent | departs | A-02, D-04, F-03, F-07 |
| P-3 | Figures match text | complies | D-01, B-01; panels checked show different data |
| P-4 | Null control for CT shift | not enough detail to tell | D-02; negative delays only |
| P-5 | Alternatives tested by measurement | departs | D-02, E-01, E-05 |
| P-6 | Evidence proportionate for tier 3 | departs | E-01, G-01 |
| P-7 | Analysis described and robust | departs | Topic 3 |
| P-8 | Scans, counts, scatter | not enough detail to tell | counts not stated; scatter in Figs. 3, 4 is compatible with the error bars |
| P-9 | Systematic uncertainties | departs | D-01, D-06 |
| P-10 | Field-following vs population | departs | E-01 |
| P-11 | Resonance shift vs RIXS shift | departs | D-02; Topic 1 |
| P-12 | Laser heating | departs | A-03; Topic 2 |
| P-13 | High-frequency expansion validity and sign | departs | F-05, F-06 |
| P-14 | Fluence-to-field mapping | departs | F-01, F-02 |

## Effect on verdicts

No verdict changed.
