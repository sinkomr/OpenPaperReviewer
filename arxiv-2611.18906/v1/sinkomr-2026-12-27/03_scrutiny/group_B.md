# Group B: A-exciton polarization measurements

### B-01: Gap below the LMCT edge

**Claim (verbatim).** "We also observed a robust polarization gap, defined as the difference in decay time constants between the σ + /σ + and σ − /σ − configurations, in both the fast and slow decay components of the A-exciton" (p. 8, Fig. 2c, S3)

**Internal evidence.** Fig. 2c: σ−−σ+ slow constant is about +26 ps (4.2 K), +19 (15 K), +8 (25 K), −3 (35 K), −2 (40 K), −4.5 (50 K), −4 (55 K). Error bars (2–4 ps) are undefined. In Fig. 2d, where the paper says there is no gap, neighbouring temperatures differ by up to 23 ps (rms 11 ps over 11 points), so the true repeatability is near 10 ps, not 3 ps. The fast component is only in Fig. S3, not supplied.

**Literature.** Free excitons in monolayer WSe2 decay in a few ps (C-009); a 250–290 ps component is a long tail whose link to valley population the paper does not discuss.

**Alternatives.** Fit correlation and drift; polarization-dependent instrument response; a tail of the IRF (Fig. 1e shows one extending to hundreds of ps).

**Standard practice.** No fit procedure, deconvolution, repeat or reference sample (P-4, P-5).

**Strongest reading.** On one device, the fitted slow XA constant differs between helicities by about 26 ps (10%) at 4.2 K and 19 ps at 15 K under 695 nm, about 2 and 1.7 times the rms scatter seen elsewhere.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2d
- **Would settle it:** Repeated cool-downs with fit uncertainties from raw decays, and a field-reversed measurement.
- **Summary:** A helicity difference appears at low temperature, but it is only about twice the unexplained scatter, on one device; the fast component is not available.

### B-02: Gap vanishes above the edge

**Claim (verbatim).** "This polarization gap vanishes in both the fast and slow decay components of the A-exciton when excited with above-LMCT-gap laser pulse energy" (p. 8, Fig. 2d, S3)

**Internal evidence.** At 4.2 K the slow constants agree (262 vs 263.5 ps). From 4.2 to 35 K, σ+−σ− alternates in sign (+10 ps at 20 K, −12 at 25 K; mean about −1 ps), so no systematic gap appears below TN. From 40 to 55 K it is −3.5 to −23 ps (mean −15), outside the plotted bars, where no ordered moment should produce a gap. So the panel cannot exclude differences of order 10 ps or more. The fast component (Fig. S3) was not supplied.

**Literature.** None needed; this is the paper's own figure.

**Alternatives.** The differences are probably scatter or drift, which would then apply to Fig. 2c too.

**Standard practice.** A null needs a stated uncertainty (P-2).

**Strongest reading.** The slow component shows no systematic helicity difference below TN, within a scatter of about 10 ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** Error bars from repeats, showing the above-edge differences are consistent with zero at all temperatures.
- **Summary:** No systematic slow-component gap below TN, but no defined uncertainty, differences up to 23 ps elsewhere, and the fast component is not available.

### B-03: Gap closing near TN

**Check.** In Fig. 2c the difference has closed by about 30 K (sign reversed at 35 K), below the marked TN = 37 K; the sharp rise is in both time constants above 45 K, not in the gap. The sentence is garbled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Reword, and give the temperature at which the difference vanishes with its uncertainty.
- **Summary:** Gap closes near 30 K; the rise near 50 K is in the time constants themselves.

### B-04: Only one helicity is modulated

**Claim (verbatim).** "The spin-selective charge transfer at the interface (Figure 1c) modulates the decay time constant of one polarized state (σ + /σ + ) while the other polarized state (σ − /σ − ) remains unchanged due to opposite spin states at the interface." (p. 8)

**Internal evidence.** The σ− constant at 4.2 K is 281 ps under 695 nm (Fig. 2c) but 263.5 ps under 532 nm (Fig. 2d), and in Fig. 2c it falls to 267.5 ps at 40 K. Both helicities change: σ+ sits about 7 ps below and σ− about 18 ps above the 532 nm values.

**Literature.** Not needed.

**Alternatives.** A common wavelength- or temperature-dependent background shift with scatter.

**Standard practice.** Would need a reference state without transfer measured the same way.

**Strongest reading.** Both constants move by similar amounts (σ+ about 18 ps, σ− about 13.5 ps from 4.2 to 40 K). These are 1–2 times the ~10 ps scatter estimated under B-01, so the data show neither that σ− is fixed nor securely that it moves. The paper's conclusions rest on the difference between the helicities (Conclusion, p. 14), not on σ− being fixed, so correcting the sentence leaves them as already judged.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2d
- **Would settle it:** A bare-WSe2 reference giving the unperturbed constants at each wavelength.
- **Summary:** The plotted σ− values change by about 14–18 ps with temperature and excitation; no unperturbed reference shows that only σ+ is modulated.

### B-05: Origin of the gap

**Claim (verbatim).** "The polarization gap in the decay components of XA in Figure 2c arises due to spinpolarized charge transfer at the interface of the magnetic heterostructure." (p. 8; abstract; conclusion)

**Internal evidence.** The support is the closing of the gap on warming and its absence under 532 nm. The abstract calls this direct evidence. No quantity tied to charge transfer (rise or quench rate versus a reference, field reversal) is measured.

**Literature.** Excitation 130 meV or more above the A exciton was found to lower valley polarization in monolayer WSe2 (C-014); another group found little loss up to 2.33 eV (C-015). 695 nm is about 60 meV above XA, 532 nm about 600 meV.

**Alternatives.** Valley preparation depending on excitation detuning, proximity exchange, and fit scatter. None is excluded: there is no bare-WSe2 reference. A fixed optical-path asymmetry is unlikely, since the difference in Fig. 2c changes with temperature.

**Standard practice.** Missing reference, magnetization reversal and power or energy series (P-4, P-9, P-10).

**Strongest reading.** A temperature-dependent helicity difference under one excitation is compatible with a magnetic origin; compatibility does not identify spin-polarized transfer.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-014
- **Would settle it:** Both wavelengths on bare WSe2 and on the heterostructure after opposite field cool-downs.
- **Summary:** No measurement separates charge transfer from detuning, exchange or scatter; the evidence is indirect, not direct.

### B-06: Time-reversal breaking

**Claim (verbatim).** "The observed polarization gap directly signals the breaking of time-reversal symmetry in WSe2 without an applied magnetic field" (Conclusion, p. 14)

**Internal evidence.** A true σ+/σ+ versus σ−/σ− difference would require broken time-reversal symmetry, so the logic is sound. The difference itself is weakly established (B-01).

**Literature.** Zero-field contrast on defect emission is reported in a related CrPS4/WSe2 sample (C-001).

**Alternatives.** Fit scatter or drift. A fixed optical-path asymmetry is largely answered by the temperature dependence in Fig. 2c, since it would persist on warming.

**Standard practice.** Instrument check on an unmagnetized reference and field-cooled reversal (P-10).

**Strongest reading.** If the low-temperature difference is reproducible and reverses with magnetization, it signals broken time-reversal symmetry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: Fig. 2c
- **Would settle it:** Show the sign of the gap reverses with the magnetization.
- **Summary:** Valid inference in principle, but it depends on a difference that is only weakly established (B-01) and has no field reversal.

## Group B summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
