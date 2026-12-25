# Group A

### A-01: band gap from transmission

**Check.** Fig. S4 shows a fitted onset at 0.325 eV on thin samples from the same growth method; the SM itself calls it a phenomenological onset. It agrees with the GW plus spin-orbit gap of 0.314 eV and the experimental value quoted by Hirayama et al. [C-007]. No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Transmission fit and literature agree on a gap near 0.33 eV.

### A-02: setups differ only in pulse duration

**Claim (verbatim).** "The sole difference between them is the fundamental pulse duration (100 fs and 35 fs FWHM)." (p. 2)

**Internal evidence.** The SM (p. 2) gives different pump spots (about 400x400 um against 330x200 um), probe spots (62 um against about 10 um) and pump photon-energy ranges for the two setups; a 500 Hz pump modulation is stated only for the first.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** A cross-check at a common energy (P-13) exists only as neighbouring points: 0.355 eV (long pulse, 0.97e-4) and 0.358 eV (short pulse, 1.02e-4). For an impulsive drive, a 100-fs against a 35-fs intensity envelope would change the response at 3.6 THz by about exp[-(Omega tau)^2/(16 ln2)], 0.63 against 0.95 (the mid-IR durations themselves are not given).

**Strongest reading.** The two setups give similar responsivities near 0.356 eV, but differ in more than pulse duration.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; paper: SM p. 2
- **Would settle it:** Measured mid-IR durations and a same-energy, same-fluence measurement on both setups.
- **Summary:** The SM shows different spot sizes and probe size in the two setups.

### A-03: pump spot and homogeneity

**Claim (verbatim).** "The pump pulses are focused to > 250 µm FWHM, ensuring nearly homogeneous excitation over the probed area." (p. 2)

**Internal evidence.** SM p. 2 and Fig. S1 give vertical pump FWHM of 164-217 um in the second setup, below the stated >250 um. The probe is about 10 um there and 62 um in the first setup, so the pump is still at least six times wider.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Homogeneity follows from the size ratio (P-3).

**Strongest reading.** Excitation over the probed area is nearly homogeneous; the '> 250 um' figure holds only for the first setup.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM p. 2, Fig. S1
- **Would settle it:** Correct the spot sizes in the main text.
- **Summary:** Homogeneity holds but the stated minimum spot size does not for setup two.

### A-04: penetration depth and surface density

**Check.** Table S1 gives 1.46-513 um against 61 nm at 800 nm; 1460/61 = 24. Recomputing d = lambda/(4 pi k) and R = 0.436 from n = 4.89 agrees. The sub-gap depths rest on an effective absorption that may include defects or scattering (stated, SM p. 9), so Eq. 1 is an upper estimate of carrier density there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The probed layer is much thinner than the pump depth at every energy.

### A-05: bounds on timing variation

**Claim (verbatim).** "These checks bound externally introduced timing variations; they are not applied to erase the physically delayed rises at 0.470 and 0.485 eV." (SM p. 5)

**Internal evidence.** The fluence-dependent shifts and the energy sweep (about 100 fs between 0.358 and 0.429 eV) cover settings up to 0.429 eV. No timing measurement is reported for the 0.470 and 0.485 eV settings, where the DFG is retuned further.

**Literature.** DECP phase is referenced to pump arrival [C-005].

**Alternatives.** A delay offset from retuning the pump source can produce the late steps in Fig. 4b; nothing in the paper excludes it.

**Standard practice.** An independent time-zero reference at every pump wavelength, such as a cross-correlation at the sample (P-12).

**Strongest reading.** Timing varies by about 100 fs or less among the settings at or below 0.429 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM pp. 4-5
- **Would settle it:** Pump-probe cross-correlation at each wavelength.
- **Summary:** The checks do not cover 0.470 and 0.485 eV; 100 fs is already 0.36 of an A1 period.

### A-06: uniform Fourier processing

**Check.** SM p. 8 states window, interval and peak rule; Fig. S3 shows raw trace, background and residual at three energies. The background form differs between energy ranges (stated), but it is slow compared with 3.6 THz. No test of background choice is shown (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Processing after background subtraction is described and applied uniformly.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
