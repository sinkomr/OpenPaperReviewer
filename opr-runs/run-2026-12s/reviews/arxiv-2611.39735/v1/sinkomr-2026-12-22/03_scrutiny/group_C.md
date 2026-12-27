# Phase 3: Group C, Two-arc device

### C-01: Arc frequencies

**Check.** Markers in Fig. 2b read 100 kHz and 1 Hz; 1/(2πf) gives 1.6 µs and 159 ms (agrees). The low-frequency arc is measured only to 316 mHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values match the figure.

### C-02: Both arcs are recombination-type

**Claim (verbatim).** "Both processes therefore have the same functional role: they are associated with recombination, and no transport contribution is resolved beyond that included in the series resistance."

**Internal evidence.** Fig. 2c shows two IMVS arcs at the IS frequencies (arc sizes about 6 and 3 Ω cm²); Fig. 2d shows two non-inverted IMPS arcs. A series RC element would be absent from IMVS and inverted in IMPS. Table S1 is consistent: aη·Rrec reproduces the IMVS limit, 0.71 × 14.0 = 9.9 Ω cm² (recomputed).

**Literature.** The method follows ref. 24 [C-001].

**Alternatives.** Transport could hide inside the fitted RS (5.47 Ω cm²); the paper says so. Transport coupled to recombination would count as recombination-type by the stated definition.

**Standard practice.** One device, one intensity (P-9).

**Strongest reading.** Within a series-versus-parallel description, neither resolved arc is a series-path element.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b-e; SI S1
- **Summary:** Both arcs appear in IMVS and neither inverts in IMPS.

### C-03: The slow process is ion-related

**Claim (verbatim).** "a fast electronic process and a slow ion-related process"

**Internal evidence.** The assignment rests on the 160 ms time scale and on literature; the Discussion says so (p. 21). No temperature, intensity or bias series is given.

**Literature.** Refs 37 and 38 were read as abstracts only [C-012, C-013]; ref. 38 links steady-state behaviour and impedance to mobile ions, but neither abstract gives the 160 ms scale. Attributing such responses to ions is common practice in the field (recollection).

**Alternatives.** Slow trapping or thermal drift could also act on this scale; electronic processes in an otherwise identical cell are much faster (1.6 µs).

**Standard practice.** A temperature series giving an activation energy would test it (P-5).

**Strongest reading.** A slow process, plausibly ionic.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §2.2, §3
- **Summary:** Conventional assignment from the time scale, with the basis stated.

### C-04: Both responses grow toward low frequency

**Check.** Fig. 2c: W′ rises from about 6.2 toward 9 Ω cm²; Fig. 2d: Q′ rises from about 44 to 50 %. Visible directly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from the spectra.

### C-05: High Voc supports suppression

**Claim (verbatim).** "the interpretation of the low-frequency ion-related response suppressing recombination is consistent with the high VOC of this device."

**Internal evidence.** No calculation links the low-frequency arc to Voc. The same low-frequency behaviour appears in the three-arc device (Voc 1.118 V).

**Literature.** None cited.

**Alternatives.** Ionic charge accumulation gives the same low-frequency rise, as the paper itself says; a high Voc is compatible with either.

**Standard practice.** A comparison that differs between the two readings would be needed (P-5).

**Strongest reading.** High Voc does not conflict with that reading, nor with the other.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.2, p. 14
- **Would settle it:** Compare Voc or luminescence before and after ionic relaxation.
- **Summary:** Voc does not discriminate the two interpretations.

### C-06: The fit reproduces the frequency shifts

**Claim (verbatim).** "The global fit described below reproduces these frequency shifts using the same circuit parameters for all three spectra"

**Internal evidence.** The review recomputed the circuit from Table S1. High-frequency apices: IS/IMVS 109 kHz, IMPS 280 kHz (marked 100 and 251 kHz; agrees). Low-frequency apices: 0.73 Hz and 1.28 Hz (marked 1 and 2.51 Hz): a shift of 1.8 against a marked 2.5. The IMPS high-frequency arc is overshot: fit peak 21.7 %, data 19.9 ± 0.4 %. No residuals are given.

**Literature.** None needed.

**Alternatives.** The low-frequency arcs are truncated at 316 mHz, so their marked apices are poorly defined.

**Standard practice.** Residual plots (P-6).

**Strongest reading.** The fit reproduces the large high-frequency shift and the direction of the low-frequency one; amplitudes agree to about 10 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b-d; Table S1
- **Would settle it:** Show residuals for the three spectra.
- **Summary:** Shifts reproduced approximately; IMPS amplitude off by about 9 %.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
