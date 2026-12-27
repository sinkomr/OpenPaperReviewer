# Group A: Device, geometry and acoustic characterization

### A-01: Co film deposition

**Check.** A routine statement of deposition conditions (p. 3); nothing in the paper contradicts it, and it is not checked by any measurement (no thickness calibration, XRD or magnetometry). It is accepted as a report of what was done.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine deposition record, stated without any characterization.

### A-02: Warm deposition narrows linewidths

**Check.** The claim is a generic benefit of heated deposition. The paper shows one film (Fig. 2a), gives no linewidth value, and has no unheated comparison film, so no narrowing or reproducibility is shown. Plausible in general but untested here (P-3, P-27).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2a (no value, no comparison)
- **Would settle it:** FMR linewidth vs frequency for films grown at room temperature and 600 K.
- **Summary:** Narrowing and reproducibility are asserted with no comparison film or number.

### A-03: Delay-line and film geometry

**Claim (verbatim).** "The delay line length was 4.2 mm, with the Co film positioned at its center and separated from the nearest IDTs by approximately 1 mm" (p. 3)

**Internal evidence.** The Co film is "4 × 4 mm2" (p. 3). A 4 mm film (along x) with about 1 mm to each IDT needs 4 + 1 + 1 = 6 mm between the IDTs, not 4.2 mm. Fig. 1a labels "4.2 mm" under the film, which suggests 4.2 mm may be a film or window dimension, or the transducer-to-transducer distance may be about 6 mm. The paper does not say which.

**Literature.** None needed.

**Alternatives.** A wording slip (4.2 mm being a different length), or a film oriented 4 mm along y with a shorter extent along x. Nothing in the paper says so.

**Standard practice.** Geometry should be given once and consistently, because it fixes the acoustic delay used for gating (P-6, P-7).

**Strongest reading.** The device is a Co square on a LiNbO3 delay line, with the stated dimensions mutually inconsistent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 (4 mm film, about 1 mm gaps, 4.2 mm line), Fig. 1a label
- **Would settle it:** the mask layout with IDT-to-IDT distance and film extent along x.
- **Summary:** Stated film length plus gaps (about 6 mm) exceeds the stated 4.2 mm line.

### A-04: Harmonic spectrum

**Check.** Fig. 1b does show a comb of peaks at about 0.32, 0.95, 1.6, 2.25, 2.9, 3.52 GHz (±0.05 GHz), i.e. odd multiples of 0.32 GHz, as expected for an IDT with a periodic finger pattern. But λ_SAW = 16 µm with f1 = 0.32 GHz gives v = 5.1 km/s. The Rayleigh velocity on this cut given in the cited [12] (opened, C-002) is 3912 m/s, which would put f1 at 0.245 GHz and the 11th harmonic at 2.69 GHz, not 3.52 GHz. The mode is therefore not shown to be the Rayleigh wave the paper names (p. 3 "Rayleigh-type"). The S21 axis is also positive (0–16 dB), which a passive delay line cannot have in an absolute sense, and the 11th peak is about 7.8 dB here against about 10.4 dB in Fig. 3b (P-8, P-26). The existence of harmonics stands; the identity of the mode and the amplitude scale are unclear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, p. 3 (λ = 16 µm); C-002
- **Would settle it:** the measured delay, the IDT mask period and the mode velocity, plus the absolute S21 reference.
- **Summary:** Odd harmonics are shown, but their frequencies imply v about 5.1 km/s, not a Rayleigh wave.

### A-05: Time gate

**Claim (verbatim).** "A temporal gate centered at 145 ns with a width of 45 ns was employed to suppress unwanted electromagnetic crosstalk and isolate the acoustic signal propagating through the delay line." (p. 3)

**Internal evidence.** Calculation (units shown): acoustic delay t = L / v. For L = 4.2 mm and v = 5.12 km/s (from Fig. 1b, 0.32 GHz × 16 µm): t = 4.2e-3 m / 5.12e3 m/s = 820 ns. For v = 3.912 km/s ([12]): 1.07 µs. The gate 145 ± 22.5 ns (122–168 ns) corresponds to a path of 0.57 mm (0.48–0.66 mm) at 3.912 km/s. To reach 4.2 mm in 145 ns needs 29 km/s, about 7.5 times the 3.912 km/s Rayleigh velocity reported in [C-002]. Even the shortest route from the film to an IDT (about 1 mm) takes about 200–260 ns. So the stated gate does not contain the acoustic pulse of the stated device; a signal arriving at about 145 ns is much earlier than the acoustic transit and nearer to the electromagnetic feedthrough the gate is meant to exclude. No time-domain trace is shown.

**Literature.** [C-001] uses a time window to cancel "electromagnetic crosstalk and triple transit interference" on an 850 µm line; [C-002] reports a gate "centered at 145 ns and spanning over 45 ns" for its own device. The present paper's numbers are the same as those in [C-002]'s paper but a different, longer device is described.

**Alternatives.** The gate value is a transcription of another device's setting while the data were gated correctly (possible; the paper says nothing), or the line is much shorter than stated (contradicts A-03).

**Standard practice.** The gate should be shown in the time domain with the acoustic pulse inside it (P-24).

**Strongest reading.** The stated gate cannot have isolated the acoustic pulse of the stated device. Whether the data were nevertheless gated correctly is not shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3 (4.2 mm line, 145 ns gate, λ = 16 µm), Fig. 1b; C-001; C-002
- **Would settle it:** the time-domain S21 trace showing the acoustic pulse inside the gate and the crosstalk outside.
- **Summary:** A 145 ns gate cannot contain the acoustic arrival of a 4.2 mm line (about 0.8–1.1 µs).

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-05
- Registry changes made in this phase: none
