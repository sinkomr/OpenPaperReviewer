# Phase 3, group A: Instrument and performance

### A-01: Combined capability of the setup

**Claim (verbatim).** "We combine time-of-flight photoelectron detection with 10.8 eV probe pulses of high repetition rate, energy resolution, and time resolution." (Abstract, p. 1)

**Internal evidence.** Fig. 1 shows the source, the ARTOF 2 analyzer and a time trace. Repetition rate is 120 kHz. Time resolution: 475 ± 20 fs FWHM cross-correlation (p. 6). Energy resolution: only a 10-20 meV probe bandwidth is stated (p. 2); no Fermi-edge or other resolution measurement appears.

**Literature.** Sec. II itself compares 460 fs with 700 fs [C-006] and 250 fs [C-007]; both checked. 250 fs setups exist at this photon energy, so 'high' time resolution is relative.

**Alternatives.** The pre-pump EDC tail in Fig. 4B falls more slowly than a 300 K Fermi function (claim E-07), which could be extra energy broadening with non-Gaussian tails, heating, or space charge; the paper does not exclude any.

**Standard practice.** A new-instrument claim of high energy resolution normally shows a resolution measurement on a metal Fermi edge (P-25). (P-19, P-25)

**Strongest reading.** A working 10.8 eV, 120 kHz TR-ARPES setup with time-of-flight detection, 2D momentum coverage and a measured 475 fs cross-correlation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 6; paper: Fig. 1; C-006; C-007
- **Would settle it:** A Fermi-edge measurement on a cold polycrystalline metal giving the total energy resolution.
- **Summary:** Combination and 120 kHz operation shown; energy resolution is never measured and 475 fs time resolution is intermediate.

### A-02: Large momentum coverage

**Check.** 2D maps to about 0.2 inverse angstrom are shown, well beyond the surface-state Fermi wave vector.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2A; paper: Fig. 3A
- **Summary:** 2D maps to about 0.2 inverse angstrom are shown, well beyond the surface-state Fermi wave vector.

### A-03: Probe pulse duration

**Claim (verbatim).** "which corresponds to a probe pulse duration of 460 ± 20 fs" (Sec. II, p. 7)

**Internal evidence.** sqrt(475^2 - 120^2) fs = 459.6 fs reproduces 460 fs from the 120 fs pump (p. 6), and matches trise = 0.47 ± 0.02 ps of interval 6. The text gives the trace energy as E-EF = 0.525 eV; the Fig. 1 caption says 0.6 eV.

**Literature.** No outside source needed.

**Alternatives.** Any finite filling time at this energy lengthens the fitted width, so 460 fs is an upper limit on the probe duration.

**Standard practice.** A cross-correlation on an instantaneous response (e.g. a laser-assisted or image-potential signal) is the usual check. (P-9, P-12)

**Strongest reading.** The cross-correlation is at most 475 ± 20 fs, so the probe is at most about 460 fs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1E caption vs p. 6; paper: Table 1
- **Would settle it:** A statement of the value as an upper limit, or a cross-correlation on a signal known to be instantaneous.
- **Summary:** Value is an upper bound that assumes an instantaneous rise; the energy of the trace is given as 0.525 and 0.6 eV.

### A-04: Probe bandwidth

**Claim (verbatim).** "10.8 eV photon source generating narrow bandwidth (10-20 meV) pulses" (Sec. I, p. 2)

**Internal evidence.** No measurement of the 10.8 eV spectrum or of the total resolution is shown. A 460 fs pulse has a Fourier limit near 4 meV (1.82 eV fs / 460 fs), so 10-20 meV is physically possible.

**Literature.** None cited.

**Alternatives.** Total resolution also includes the analyzer, sample inhomogeneity and space charge.

**Standard practice.** Fermi-edge measurement (P-25). (P-18, P-25)

**Strongest reading.** The paper asserts, but does not show, a 10-20 meV bandwidth.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 2, 13
- **Would settle it:** Measured Fermi-edge width.
- **Summary:** No spectrum or resolution measurement is shown, although Sec. IIIC uses it as the experimental resolution.

### A-05: Comparison of time resolution

**Check.** Both values were found in the arXiv versions of the two sources. Source: [C-006], [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006; C-007
- **Summary:** Both values were found in the arXiv versions of the two sources.

### A-06: Collinear geometry

**Check.** Path difference across the spot at 1.5 degrees is about 10 micrometres, tens of fs, small against 475 fs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5
- **Summary:** Path difference across the spot at 1.5 degrees is about 10 micrometres, tens of fs, small against 475 fs.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
