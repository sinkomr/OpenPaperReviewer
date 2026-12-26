# Phase 3: group C, phonon delay lines

### C-01: Low loss at 4.05 GHz on retained regions

**Claim (verbatim).** "cryogenic surface acoustic delay-line measurements on the retained AlScN-on-SiC regions possess low phononic propagation loss at 4.05 GHz" (Abstract)

**Internal evidence.** Sec. III places the lines on a 14 by 11 mm chip; no selective etch of it is described. Lines up to 10 mm cannot be on the squares of Fig. 1b. The Sezawa loss itself is addressed in C-02.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Checklist P-10.

**Strongest reading.** SAW delay lines on an AlScN-on-SiC chip show loss of order 1 dB/cm at 7 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III; Fig. 1b; Fig. 3a
- **Would settle it:** State the chip's process history, or measure lines on an etched chip.
- **Summary:** Low loss was measured on a separate delay-line chip, not shown to be retained regions of an etched chip.

### C-02: Sezawa propagation loss

**Claim (verbatim).** "From these planar fits, we obtain a propagation loss of 1.02 ± 0.49 dB/cm for the Sezawa mode" (Sec. III, Fig. 4d)

**Internal evidence.** The signal is small: 1.02 dB/cm over the longest path (about 4.5 cm) is about 4.6 dB. In Fig. 4d groups of devices at the same echo number sit apart by a few dB, with longer lines plotting no lower than shorter ones (read from a 3D projection, about ±1 dB, so not digitised). The quoted ±0.49 (48 %) has no stated meaning (standard error or interval). Data, lengths, gate settings and residuals are not given. The 500 um echo steps are not equal (about 15, 10.5, 8 and 4.5 dB, Fig. 4c; the fit uses echoes 0-2), so the plane model is imperfect. The paper does state the value with its large uncertainty and the drive level (Sec. III).

**Literature.** The plane fit follows Mayor et al. [C-008].

**Alternatives.** IDT and wire-bond variation between devices; gating choice; diffraction. None quantified.

**Standard practice.** P-7, P-8, P-18 not met.

**Strongest reading.** The fit gives 1.02 ± 0.49 dB/cm at 7 mK and this drive level: a small loss, known to about a factor of two.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, 4d
- **Summary:** Stated with its 48 % uncertainty; the meaning of the error, per-device data and residuals are not given.

### C-03: Sezawa phonon lifetime

**Claim (verbatim).** "corresponding to an estimated phonon lifetime of 7.6 µs" (Abstract; Sec. III)

**Internal evidence.** 1/(v_g α) with α = 1.02/4.343 = 0.235 /cm and v_g = 5629 m/s gives 7.56 us, so the arithmetic holds. With 1.02 ∓ 0.49 dB/cm it spans 5.1 to 14.6 us, not quoted. The drive is -92.5 dBm on chip: 5.6e-13 W / (h × 4.05 GHz = 2.7e-24 J) ≈ 2e11 microwave photons/s. Over a 0.1 to 1 us transit that is 2e4 to 2e5 phonons in flight if all were converted; with a transducer loss of 10 to 20 dB (assumed; Fig. 3c shows large insertion loss), about 2e2 to 2e4. Either way far above one. No power or temperature dependence was measured, so the loss at single-phonon level, where two-level systems are not saturated, is unknown.

**Literature.** The paper itself names strain-coupled TLS as a possible loss, and Sec. III calls the delay-line losses a propagation-limited bound on resonator performance; neither addresses drive power or the uncertainty, and the Abstract and Sec. IV quote the lifetime without them.

**Alternatives.** TLS saturation at high drive would make the single-phonon lifetime shorter.

**Standard practice.** P-3, P-19 not met.

**Strongest reading.** A delay-line-inferred lifetime of roughly 5 to 15 us at high phonon number.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III; C-012
- **Would settle it:** Loss against drive power down toward one phonon, or a resonator ring-down.
- **Summary:** Propagating the stated error gives about 5 to 15 us, at one high drive level.

### C-04: Rayleigh loss and lifetime

**Claim (verbatim).** "and 3.16 ± 0.18 dB/cm for the Rayleigh mode, corresponding to phonon lifetimes of 7.6 µs and 3.4 µs, respectively" (Sec. I; Sec. III)

**Internal evidence.** 3.16 dB/cm over about 5 cm is about 16 dB, well above the scatter scale, with up to 7 echoes. 1/(4004 m/s × 72.8 /m) = 3.43 us. Data and residuals are not tabulated and the drive is high (-100 dBm on chip); the statement is read as the value at this drive.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Power dependence would still be needed for single-phonon use (see C-03).

**Strongest reading.** Rayleigh loss is about 3 dB/cm at 7 mK at the drive used.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. I; Sec. III
- **Summary:** The Rayleigh fit has a much larger signal and the lifetime follows from it.

### C-05: Group velocities

**Claim (verbatim).** "we obtain a Sezawa-mode group velocity of approximately vg,S = 5629 m/s and a Rayleigh-mode group velocity of approximately vg,R = 4004 m/s." (Sec. III)

**Internal evidence.** Fig. 4c spacing about 0.178 us gives 2 × 500 um / Δt = 5.6 km/s; Fig. 4a spacing about 0.246 us gives 4.07 km/s.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Nothing beyond a clear statement is needed.

**Strongest reading.** Both values agree with the echo spacings.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Summary:** Echo spacings in Fig. 4 reproduce both.

### C-06: Fiftyfold reduction, Sezawa

**Claim (verbatim).** "Compared with previously reported room-temperature results[32], these cryogenic losses are reduced by approximately 50× for the Sezawa mode" (Sec. III)

**Internal evidence.** 53 dB/cm / 1.02 = 52; with the ±0.49 the ratio spans about 35 to 100. It compares different chips.

**Literature.** Deng et al. [C-005], read as arXiv v1: αslab = 5.3 ± 0.2 dB/mm.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Nothing beyond a clear statement is needed.

**Strongest reading.** A reduction of tens of times.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-005
- **Summary:** Ref. 32 reports 5.3 dB/mm for Sezawa slab lines at room temperature; 53/1.02 = 52.

### C-07: Thirtyfold reduction, Rayleigh

**Claim (verbatim).** "and 30× for the Rayleigh mode." (Sec. III)

**Internal evidence.** 3.16 × 30 implies about 95 dB/cm at room temperature.

**Literature.** Deng et al. [C-005] refer Rayleigh analysis to supplement section G, not in the copy read. Behera et al. [C-006] give 106 ± 19 dB/cm for a different film thickness.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Nothing beyond a clear statement is needed.

**Strongest reading.** Plausible: an independent room-temperature value of 106 ± 19 dB/cm on a 500 nm film gives 34.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-005; C-006
- **Would settle it:** Quote the room-temperature Rayleigh value in the paper.
- **Summary:** The room-temperature Rayleigh value is in a supplement of ref. 32 that was not read.

### C-08: Strong coupling preserved at cryogenic temperature

**Claim (verbatim).** "These results show that AlScN on SiC can support low-loss SAW propagation at cryogenic temperatures while preserving the strong electromechanical coupling enabled by high Sc concentration AlScN." (Sec. III)

**Internal evidence.** No cryogenic K^2 extraction is reported.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** Piezoelectric coefficients are expected to change little on cooling (judgement, not checked).

**Standard practice.** Checklist P-9.

**Strongest reading.** Transduction works at 7 mK; the coupling value is carried over from other measurements and simulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Extract K^2 from cryogenic S11.
- **Summary:** Loss was measured cold; K^2 was not.

### C-09: Sezawa reflection coefficient

**Claim (verbatim).** "for the Sezawa mode, with RSezawa = 0.071" (Sec. III, discussion)

**Internal evidence.** Eq. 2: each echo adds 20 log10 R plus a small propagation term (about 0.1 dB per mm of path at 1 dB/cm). 20 log10(0.071) = -23.0 dB. Fig. 4c steps are about 15, 10.5, 8 and 4.5 dB (R about 0.17 to 0.6; over echoes 0-2, which the fit uses, the mean is 13 dB, R about 0.23); Fig. 3d steps about 14, 10, 7 dB. A drop of 11.5 dB per echo would give 0.071 if 10 log10 R had been used, which may indicate a factor of two in the convention (a hypothesis). The fit over all devices is not shown.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Checklist P-11.

**Strongest reading.** Sezawa reflection is weaker than Rayleigh reflection; on the 500 um line it is nearer 0.2 than 0.07.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 2; Fig. 4c; Fig. 3d
- **Would settle it:** Give the fitted plane coefficients.
- **Summary:** 0.071 implies 23 dB per echo; the plotted 500 um echoes fall 4.5 to 15 dB per echo.

### C-10: Rayleigh echo markers

**Claim (verbatim).** "The peaks of the Rayleigh and Sezawa echoes are marked with pink and green dots, respectively." (Fig. 3d caption)

**Internal evidence.** Pink markers sit at about 0.23, 0.42 and 0.61 us. The stated v_g = 4004 m/s and L0 = 500 um give a spacing of 0.250 us, and Fig. 4a shows Rayleigh echoes at 0.17, 0.41, 0.66 us. Only the 0.42 us marker matches.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Checklist P-10, P-12.

**Strongest reading.** Green markers are consistent; two of three pink markers are not Rayleigh echo times.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Fig. 4a; Sec. III
- **Would settle it:** Check the marker positions against the gated trace.
- **Summary:** Pink dots are spaced 0.19 us; Rayleigh round trips are 0.25 us.

### C-11: Roughness picture from reflections

**Claim (verbatim).** "Consistent with this picture, the time-domain responses reveal significantly stronger acoustic reflection for the Rayleigh mode" (Sec. III, discussion)

**Internal evidence.** R is reflection at the metal transducers (Eq. 1 text), set by electrode loading and coupling; the paper itself suggests mass loading. Scattering by film roughness is not probed, and no roughness is measured.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** Different mode depth, frequency, TLS or interface participation.

**Standard practice.** Checklist P-6.

**Strongest reading.** Rayleigh loss is higher than Sezawa loss even at a lower frequency; the mechanism is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, discussion
- **Would settle it:** AFM roughness and films of different roughness.
- **Summary:** IDT reflection does not measure roughness scattering loss.

### C-12: First cryogenic loss study

**Claim (verbatim).** "this work represents the first systematic experimental study of microwave surface phonon propagation loss at milli-Kelvin temperatures in AlScN with such high Sc content" (Sec. I)

**Internal evidence.** A web search found no earlier millikelvin delay-line loss study. The group's 4 K values (Sezawa 24 ± 8 dB/cm, different film) [C-006] do not preempt it but are not mentioned.

**Literature.** Behera et al. [C-006].

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Nothing beyond a clear statement is needed.

**Strongest reading.** New to the extent searched.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. I; C-006
- **Summary:** No earlier millikelvin study was found in a limited search.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
