# Group E: Interpretation, background and significance

### E-01: "establish industrial RPCVD as a promising route toward high-coherence, high-fidelity silicon spin qubits"

**Claim (verbatim).** "Our results establish industrial RPCVD as a promising route toward high-coherence, high-fidelity silicon spin qubits." (Abstract; Discussion p. 7)

**Internal evidence.** The pieces that support the sentence are: a highly enriched layer (A-01, 29Si in the tens of ppm), a surface-oxide-limited thermal budget (B-04, narrower than stated), Hall-bar transport comparable to earlier industrial stacks (C-01, C-08), and a working single-qubit device with interleaved gate fidelities of ≈ 99.9 % (D-05, re-read in Phase 7). The "high-coherence" half is the weak one. The paper's own introduction gives T2* ≈ 1 µs for natural silicon and the measured T2* is 0.62 µs; the sources opened in this run report 120 µs (C-002) and 20 µs (C-003) at about 800 ppm 29Si, and a hyperfine-limited T2* of order 70–540 µs would be expected at ≤ 40 ppm (D-04, calculation). So the one device measured does not show a coherence benefit from the isotopic purification. There is no control (a natural-Si device from the same process) and no noise spectroscopy, so the dephasing cannot be assigned to the material. Which wafer structure the device is on and its thermal budget relative to B-04 are not given (P-32, P-27). The wafer-level uniformity, thickness control and 300 mm integration "remain to be demonstrated" (Discussion).

**Literature.** C-002, C-003 as above.

**Alternatives.** The low T2* may reflect device/charge-noise limits unrelated to the epilayer; the data cannot tell.

**Standard practice.** A claim about a material route to coherence is normally backed by coherence data on that material that exceeds the natural-silicon level for the same device design, or by a device-independent measure (e.g. ESR on donors or spin echo on an ensemble).

**Strongest reading.** Enriched 28Si epilayers with 29Si at the tens-of-ppm level can be grown by industrial-type RPCVD and are compatible with making a working MOS spin qubit with single-qubit gate fidelity of ≈ 99.9 %. That the route yields high coherence is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Introduction (T2* ≈ 1 µs natural Si) versus Fig. 6c; C-002; C-003
- **Would settle it:** T2*/T2 on devices from this wafer compared with a natural-Si device of identical design, with noise spectroscopy, or ESR/echo coherence of the epilayer itself.
- **Summary:** The material is highly enriched and supports a working qubit, but T2* = 0.62 µs is at the natural-silicon level the paper cites, so "high-coherence" is not shown.

### E-02: "approaching the level of specialized laboratory enrichment"

**Claim (verbatim).** "We have demonstrated that an industrial RPCVD system can grow 28 Si epilayers with an isotopic purity of 99.997% (29 Si ≤ 30 ppm) — approaching the level of specialized laboratory enrichment [7,8,10] — directly on high-resistivity FZ-Si substrates." (Discussion p. 7)

**Internal evidence.** See A-01 (≈ 30–40 ppm 29Si as plotted, no uncertainty) and A-07. The photo in Fig. 1a shows a 200 mm wafer; no thickness or isotopic uniformity map is given, and the Discussion says so. The comparison with laboratory enrichment cites [10] (99.999 % crystals) and [7,8]; the industrial CVD precedent in its own list, [11], which is the closest comparison (title: 99.992 % 28Si on 300 mm substrates), is not named in this sentence. The reference record for [11] carries the wrong first author and pages (Crossref: Mazzocchi et al., 509, 1–7; C-004, record only).

**Strongest reading.** An industrial-type RPCVD reactor grows an ≈ 83 nm 28Si layer with 29Si of tens of ppm on a FZ wafer; uniformity and integration are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; Discussion p. 7 (its own limitation); C-004 (record only)
- **Would settle it:** a wafer map of thickness and 29Si, and a numerical comparison with [11].
- **Summary:** The layer is highly enriched; "approaching the level of specialized laboratory enrichment" holds, but wafer-scale uniformity is not shown and the paper says so.

### E-03: uncited "ultrafast coherent qubit operation in a collaborating group"

**Claim (verbatim).** "this high-purity isotopic material platform has previously enabled an ultrafast coherent qubit operation in a collaborating group" (p. 4)

**Check.** No citation, data, device, or description is given; it cannot be checked. The paper's own qubit (Sec. II.D) is the only qubit shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 (no reference or data)
- **Would settle it:** a citation or the data.
- **Summary:** Asserted without citation or data.

### E-04: "≈ 1 µs in natural silicon) [6]"

**Claim (verbatim).** "≈ 1 µs in natural silicon) [6]" (Introduction p. 1, as part of "…limiting qubit coherence (T2 * ≈ 1 µs in natural silicon) [6]")

**Check.** C-002 (reference [6], opened) does not state T2* ≈ 1 µs for natural silicon. It reports 37 ns and 94 ns for GaAs dots, "T2* = 360 ns" for Si/SiGe dots, and its own T2* = 120 µs in 800 ppm 28Si. C-003 (opened) says "T2* ~ 2 µs" for natural Si/SiGe dots, limited by the 29Si field. The order of magnitude (0.4–2 µs) is right; the figure is not in the cited source.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** citing the source of the ≈ 1 µs value.
- **Summary:** Natural-Si dots give 0.4–2 µs in the sources opened, but [6] does not state ≈ 1 µs.

### E-05: nuclear spins limit dephasing

**Check.** C-003 states that the T2* ~ 2 µs of natural Si/SiGe dots "is limited by the fluctuating nuclear-spin field due to 5% 29Si", and C-002 reports T2* = 120 µs in 800 ppm 28Si against 360 ns for natural-Si/SiGe. Textbook background, supported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hyperfine dephasing in natural Si dots and its reduction by enrichment is documented in the cited work.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
