# Phase 3: group B, Laboratory load measurements

### B-01: load response visible

**Check.** Fig. 7a shows hot and cold sweeps separated for the devE resonators.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 7a shows shifted, shallower resonances under the warm load.

### B-02: responsivity from two loads

**Claim (verbatim).** "Detector responsivity was measured directly at the SuMAC window by calculating the frequency shift resulting from the change between a cold (77 K) and a hot (300 K) optical load." (Sec. 5, p.13; Sec. 3.1)

**Internal evidence.** R_k = (f_hot - f_cold)/210 K. Sec. 3.1 gives 287 K; Sec. 5 says 300 K. No uncertainty, no intermediate load, and no statement that the response of dark resonators was removed.

**Literature.** Ref 21 load sweeps on a SuperSpec device show curves that bend between 0.2 and 1.4 pW and dark resonators responding at about 40% of the filterbank response [C-004].

**Alternatives.** Part of the shift could be stray light or heating; dark resonators would show it.

**Standard practice.** A third load, or a sweep, and dark-resonator subtraction (P-20, P-21). (P-13, P-20, P-21)

**Strongest reading.** The mean slope of resonance frequency between 77 and 287 K is measured per detector.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1; C-004
- **Would settle it:** A load sweep with intermediate temperatures.
- **Summary:** A two-point secant was measured; it is not the local responsivity at either load, and the hot load is 287 K in Sec. 3.1.

### B-03: laboratory NET

**Claim (verbatim).** "Using noise stares we estimated the NET for both loads, obtaining typical values of 10 and 20 mK/√Hz for the cold and warm loads, respectively." (Sec. 5, p.13; Sec. 3.1, Fig. 8)

**Internal evidence.** Fig. 8c histogram modes at 10 Hz are about 10 (cold) and 20 mK/√Hz (hot), as stated; panel b shows per-detector scatter of roughly 6-100 mK/√Hz. No uncertainty is given. The same secant R_k divides both noise spectra (Eq. 1), so the factor of two is purely a ratio of frequency noise. Panel a x axis says MHz where Hz is meant.

**Literature.** SuperSpec load sweeps in ref 21 are not straight lines [C-004].

**Alternatives.** If df ∝ -T^p, local over secant slope is p T^(p-1)(287-77)/(287^p-77^p). For p = 0.5: 1.47 at 77 K and 0.76 at 287 K, so NET = 6.8 and 26 mK/√Hz (ratio 3.9). For p = 0.75: 1.22 and 0.88, giving 8.2 and 23. For p = 1: 10 and 20. p is not known for these devices (assumption). The curves in ref 21 Fig. 3 are flattest at the lowest loads [C-004], so even the direction of the correction is not fixed by published data.

**Standard practice.** Local responsivity at each load (P-20). (P-3, P-20, P-22)

**Strongest reading.** Frequency noise referred through the average 77-287 K responsivity is about 10 and 20 mK/√Hz in the white part of the spectrum, devE or devE plus devB (not stated).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, Fig. 8; C-004
- **Would settle it:** Responsivity measured by a small load step about 77 K and about 287 K.
- **Summary:** 10 and 20 follow from a 77-287 K secant responsivity; NET at each load needs the local slope, which was not measured.

### B-04: 1/f degradation factors

**Check.** From the values printed in Fig. 8c: 32/10 = 3.2 (cold) agrees; 93/20 = 4.65 (hot) exceeds "up to four times".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 3.1, p.8
- **Would settle it:** Median per-detector ratio.
- **Summary:** Figure values give 32/10 = 3.2 cold and 93/20 = 4.7 hot, above "up to four".

### B-05: cause of higher hot-load NET

**Claim (verbatim).** "This is due to the increase in photon noise and quasiparticle recombination noise." (Sec. 3.1, p.9)

**Internal evidence.** Only the NET at two loads is shown, both using one responsivity.

**Literature.** Ref 21 shows photon noise comparable to or above generation-recombination noise under load in SuperSpec [C-004], so the mechanism is plausible.

**Alternatives.** A lower local responsivity at 287 K raises true NET without extra noise, and the secant calculation hides it; readout or TLS changes after retuning are also possible.

**Standard practice.** A noise-versus-load model with responsivity at each load. (P-7, P-20)

**Strongest reading.** Frequency noise referred by one common slope is about twice as large under the hot load.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1; C-004
- **Would settle it:** Frequency PSDs and local responsivities at both loads, compared with the photon-noise prediction.
- **Summary:** No noise budget separates added photon noise from reduced responsivity at the higher load.

### B-06: correlated noise

**Claim (verbatim).** "suggests a strong correlation between detector noise components, making it possible to subtract this noise to significantly flatten the spectrum and improve sensitivity at lower frequencies." (Sec. 3.1, p.8)

**Internal evidence.** No correlation matrix or cleaned spectrum is shown.

**Literature.** The text says "Redford et al. (2026)10"; the 2026 paper is ref 8, and ref 10 is from 2022. The companion data-reduction paper says a common-mode removal routine is still being investigated [C-003]. Ref 21 found that removing correlated noise lowered the 1/f knee from about 0.7 to 0.3 Hz on a related device [C-004].

**Alternatives.** Correlation can come from bath temperature, readout or load drift; the gain from removing it depends on which.

**Standard practice.** Show cleaned spectra. (P-7)

**Strongest reading.** Plausible that part of the low-frequency noise is common mode; not shown here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1; C-003; C-004
- **Would settle it:** PSDs before and after common-mode removal.
- **Summary:** The cited number [10] is the 2022 design paper; the intended analysis (ref 8) was not found.

### B-07: sky loading

**Claim (verbatim).** "Typical sky loadings at the LMT are in between the two (but closer to the cold load)." (Sec. 5, p.13)

**Internal evidence.** No on-sky frequency shift is compared with the two loads, although skydips are listed among the observations. The paper is also inconsistent: Sec. 3.1 and Sec. 5 put the loading closer to the cold load, while Sec. 4.2 (p.11) names “the sky loading being much higher than the cold load” as a cause of lower sensitivity.

**Literature.** None cited.

**Alternatives.** The colour scale of Fig. 10 runs over 1-exp(-τX) = 0.1-0.5; for a ∼270 K atmosphere (assumption) that is 27-135 K of sky alone, which can be below 77 K before optics are added.

**Standard practice.** Compare on-sky resonance frequencies with the load calibration. (P-7)

**Strongest reading.** Sky loading is probably well below 287 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 5, p.13
- **Would settle it:** Resonance frequencies on sky placed on the load calibration.
- **Summary:** No loading measurement or estimate referred to the detectors is shown.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
