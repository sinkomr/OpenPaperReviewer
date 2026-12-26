# Group A: Samples, setup and imported premises

### A-01: Commercial LiNbO3 crystals at room temperature

**Check.** A routine statement. The paper does not give composition (congruent or stoichiometric), supplier or domain state, and uses one crystal of each cut (P-51). Nothing here is contradicted; the gaps matter for B-09 (satellite peaks) and for comparing coefficients with literature values measured on congruent material (P-52).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Subcycle X-ray diffraction with 10-fs XFEL pulses

**Claim (verbatim).** "Here we resolve terahertz-driven structural dynamics in the prototypical ferroelectric LiNbO3 by subcycle X-ray diffraction using 10-fs hard X-ray free-electron laser pulses." (Abstract; Methods p. 15)

**Internal evidence.** The X-ray pulse (10 fs) and the shot-by-shot timing correction (~20 fs, A-03) are far shorter than the 590-fs period at 1.7 THz. Fig. 3a shows diffraction changes that track the sign changes of E_THz(t) within the first picosecond, which demonstrates in the data that the effective resolution is below a half cycle. What is not stated: the X-ray probing (extinction or absorption) depth and the THz–X-ray velocity mismatch across it, which would add a depth-dependent delay (P-41). The data themselves show it is not large enough to wash out the sub-ps structure.

**Literature.** The timing tool [49, 50] was not opened; the claim does not rest on it beyond the stated number.

**Alternatives.** None that would mimic a sub-ps field-following response; slow drifts would not.

**Standard practice.** Timing jitter correction and pulse duration are stated (P-27, P-45). Probed depth is not (P-41), an optional disclosure here.

**Strongest reading.** Time-resolved diffraction with sub-half-cycle resolution at 1.7 THz was achieved, as the claim says. What the structural dynamics are is judged in groups B and C.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Methods p. 15–16; Fig. 3a

### A-03: Timing uncertainty ≈ 20 fs

**Check.** A standard SACLA arrival-time diagnostic [49, 50]; the stated value is consistent with the sub-ps structure seen in Fig. 3a. No histogram or residual jitter is shown, which is optional for a 590-fs period.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: THz spectrum peaking at 1.7 THz, extending to ~4 THz

**Check.** Fig. 3c shows the spectrum peaking near 1.7–1.8 THz and falling to near zero by ~4 THz. The caption says the FFT is "within the temporal window encompassing the single-cycle pulse", whereas the waveform in Fig. 3a rings for the full 8 ps; the spectrum of the whole pulse train would be narrower around its peak. This matters for C-07 and C-02, not for this statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: THz spot much larger than X-ray spot

**Check.** Fig. 1d shows a 1.9-mm THz spot and a 39-µm X-ray spot, so the lateral field is uniform over the probe. This addresses lateral but not depth uniformity, nor the field inside the crystal (P-37), which is taken up under B-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: Phonon-polaritons enhance THz χ(2) [34]

**Check.** Lu et al. [34] (C-005, full text) report, in its title and abstract, "Giant enhancement of THz-frequency optical nonlinearity by phonon polariton in ionic crystals", studied in a LiNbO3 waveguide. The citation supports the sentence. That work concerns a difference-frequency THz nonlinearity in a waveguide, not the electro-optic response probed here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-07: THz fields drive phonon-polaritons directly [30]

**Check.** Dastrup et al. [30] (C-008, full text, arXiv version) compare THz and ISRS excitation in a 0.5-mm x-cut LiNbO3 and state that "THz excitation offers advantages of selectively driving only the forward propagating phonon-polariton mode". The citation supports the sentence. Note that the mode they detect is at 3.9 THz, set by the probe's wavevector selection, and that their initial signal includes "an electro-optic signal" following the incident field.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04, A-07
- Registry changes made in this phase: none
