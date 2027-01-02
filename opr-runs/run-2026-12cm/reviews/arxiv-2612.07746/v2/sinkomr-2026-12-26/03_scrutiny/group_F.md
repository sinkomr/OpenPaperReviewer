# Phase 3: Group F, Implications, detection and availability

### F-01: Testable by established techniques

**Claim (verbatim).** "The spin-Cherenkov condition identified above can, in principle, be tested with established experimental techniques." (Sec. III C)

**Internal evidence.** The drive is eps_xz = 1e-3 per harmonic, 1e-2 at the pulse peak, and 1e-2 per harmonic (0.1 peak) in Sec. III B. The limitations paragraph does not mention amplitude.

**Literature.** Dreher et al. use strains of order 1e-6, with eps_xz about 20 times below eps_xx [C-005]; Geilen et al. see secondary modes at 5e-5 in the simulations that accompany their experiment [C-004].

**Alternatives.** If the effective simulated drive is about 20 times lower (A-10), the needed strain is near 5e-5 for the linear results, still in eps_xz, which is suppressed at the surface (A-09). The linear response scales down with strain, so a weaker drive gives the same pattern with smaller signal.

**Standard practice.** State the expected signal for an achievable strain (P-27). (checklist P-27, P-28)

**Strongest reading.** The linear frequency and wave-vector matching can be tested at achievable strain, with proportionally smaller signal; nonlinear results need their threshold restated. The claim says "in principle", and Sec. IV names drive amplitude as a key parameter for realisation, so the missing signal estimate is a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II B, Sec. III C; C-004; C-005
- **Would settle it:** Predicted m amplitude for measured device strain (eps_xx and eps_xz from the S-parameters) against the BLS noise floor.
- **Summary:** The simulated strain is far above the reference values in cited work, and no expected signal is estimated.

### F-02: BLS can resolve the wave

**Check.** 2 pi/0.97 µm = 6.5 rad/µm, within the range micro-focused BLS normally detects; the cited reviews were not opened, so confidence is Medium.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Summary:** k near 6.5 rad/µm is within usual micro-BLS range.

### F-03: Probing solution II

**Claim (verbatim).** "The shorter-wavelength solution II could instead be probed electrically through acoustic spin pumping and the inverse spin Hall effect [45, 46]." (Sec. III C)

**Internal evidence.** Fig. 1 places II near 700 GHz (recomputed 450 GHz, wavelength 8 nm). The measured device reaches about 5 GHz. No route to such SAW frequencies is given.

**Literature.** The cited spin-pumping works were not opened.

**Strongest reading.** Solution II is a kinematic solution of the continuum dispersion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a)
- **Would settle it:** A transducer or source able to deliver coherent SAWs at hundreds of GHz.
- **Summary:** Solution II lies near 450-700 GHz, far above any SAW source shown.

### F-04: Data availability

**Claim (verbatim).** "The simulation data and MuMax3 input files supporting the findings of this study are openly available [60]." (Sec. VII)

**Internal evidence.** [60] reads 'Zenodo (2026)' with no identifier. The supplemental URL [39] is also a placeholder.

**Standard practice.** Give a DOI (P-1). (checklist P-1, P-2)

**Strongest reading.** A deposit may exist.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ref. [60]
- **Would settle it:** The Zenodo DOI.
- **Summary:** Ref. [60] gives no DOI or link; a web search did not find the record.

## Group F summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
