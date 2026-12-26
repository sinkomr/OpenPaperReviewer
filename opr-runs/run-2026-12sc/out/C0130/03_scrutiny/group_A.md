# Group A: mechanism and design

### A-01: resonant excitations are transferred out and dissipated

**Claim (verbatim).** "When an intrawell transition becomes resonant with a lossy readout mode, excitations are transferred out of the qubit and dissipated, as established by spectroscopy and relaxation measurements." (Abstract)

**Internal evidence.** Fig. 2a shows the avoided crossing at ω01 = δb and the three-level one near ω02 = 2δb, matching the fitted two-mode model. Fig. 2d shows the first-excited-manifold T1 falling from 1–2.9 µs off resonance to about 0.6 µs, close to 2/κb = 0.49 µs. Fig. S14 shows the same hybridisation with the filter.

**Literature.** Autoparametric exchange with a buffer is established for dissipative cats [C-006].

**Alternatives.** Faster relaxation from a spurious mode or from ramp errors: the T1 minimum sits at the fitted crossing and both preparation sides agree, so neither is likely.

**Standard practice.** Spectroscopy plus time-domain relaxation is adequate (P-11). Relaxation was measured at one flux bias and only for the first excited manifold.

**Strongest reading.** The first excited manifold hybridises with the readout resonator and relaxes at near the linewidth limit at resonance.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2d; S14
- **Summary:** Anticrossings and a T1 dip to near 2/κb show the transfer for the first excited manifold.

### A-02: exchange acts as identity on the logical qubit

**Check.** Substituting â ≈ Ẑ⊗(α + d̂) gives Ẑ² = I for every term of â²b̂†, so Eq. (4) follows. It is an approximation valid for well-separated cats, which n̄ ≥ 7 satisfies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Algebra is correct within the shifted-Fock approximation.

### A-03: computational manifold essentially unaffected

**Claim (verbatim).** "Importantly, this interaction cools the excited states while leaving the computational manifold essentially unaffected." (p.1)

**Internal evidence.** The parity argument of S10; TZ at the resonance points is not shorter than the single-photon-loss value (Fig. 4b); a Z drive works at the resonance.

**Alternatives.** Dephasing from the hybridised mode would shorten TZ; the data show no shortening beyond the scatter.

**Standard practice.** An on/off comparison of TZ and ground-manifold frequency would be stronger (P-6); optional here.

**Strongest reading.** No extra phase-flip rate is visible at the factor-2 level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; S10
- **Summary:** Parity argument and TZ data show no large disturbance of the code space.

### A-04: no added drive or element

**Check.** Fig. 1c and S1 show the only modes are the oscillator, readout resonator and Purcell filter, all present for readout and drive delivery. No cooling tone is applied.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The circuit and pulse descriptions contain no dedicated cooling hardware or tone.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
