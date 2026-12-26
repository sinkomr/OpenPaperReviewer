# Phase 3: Group A, Samples and measurement set-up

### A-01: XRD scans and fitted thicknesses are shown for all six compositions

**Check.** Fig. S1 and Table I give scans, c-axis values and thicknesses for all six compositions. Individual mosaic pieces are only averaged, and no thickness uncertainty is given (see C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; paper: Table I
- **Summary:** XRD scans and fitted thicknesses are shown for all six compositions.

### A-02: The run log lists 2.25 and 2.75 keV for the reused 2021 data

**Claim (verbatim).** "Hence all experiments use a 3 keV muon incident beam" (SI A, p. 14)

**Internal evidence.** Table II lists ZF runs at 2.25 keV (x = 0%, 2021) and 2.75 keV (x = 20%, 2021); Table IV lists x = 20% wTF at 2.75 keV.

**Literature.** Ref. [23], the source of these data, optimised energy per sample [C-001].

**Alternatives.** A logging error would explain it; the paper gives none.

**Standard practice.** Settings should be stated per data set (P-5).

**Strongest reading.** All 2024-2025 runs used 3 keV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II (x = 0% 2.25 keV; x = 20% 2.75 keV)
- **Would settle it:** State the energy per data set.
- **Summary:** The run log lists 2.25 and 2.75 keV for the reused 2021 data.

### A-03: The reference levels carry no uncertainty and two samples with equal caps give an unexplained 0.61 against 0.47

**Claim (verbatim).** "The horizontal dashed line represents the threshold FM value corresponding to a fully magnetic nickelate layer, as determined by the fraction of incident muons implanted in the film calculated using TRIMP.SP." (Results, p. 5; Fig. 2)

**Internal evidence.** The x = 10% and x = 25% mosaics have the same caps (9 nm Au, 2.5 nm SrTiO3) and nickelate thicknesses 6.6 and 7.3 nm (Table I), yet their dashed levels are 0.61 and 0.47 (Fig. 2c,f, read ±0.02). At one beam energy and equal overlayers, a slightly thicker layer should stop at least as many muons. No calculation, densities or uncertainty are given; SI A says substrate and plate contributions are subtracted but not how.

**Literature.** Ref. [23] used the same construction with a SrTiO3 muonium correction [C-001].

**Alternatives.** Different effective densities, Au thickness spread between pieces, or a different background or muonium correction per sample could explain it; none is reported.

**Standard practice.** Implanted fractions should be tabulated per sample with their inputs and an uncertainty, ideally checked by an energy scan as in ref. [23] (P-3, P-9).

**Strongest reading.** The dashed lines are model estimates of the right general size; their accuracy is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,f; paper: Table I; C-001
- **Would settle it:** Publish the TRIM.SP inputs and per-layer fractions for all six mosaics, with an implantation-energy scan.
- **Summary:** The reference levels carry no uncertainty and two samples with equal caps give an unexplained 0.61 against 0.47.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03
- Registry changes made in this phase: none
