# Phase 3: Group B, Field selection, wake and energy-matched control

### B-01: Field tunes the overlap

**Claim (verbatim).** "at 5 mT, the spin-wave branch lies between harmonics; at 9.5 mT, it approaches the tenth harmonic; and at 13 mT, it lies above the highest harmonic" (Abstract; Sec. III A; Fig. S1)

**Internal evidence.** Recomputed crossings of the branch with f = 3.4 km/s x k/2pi: 4.9 rad/µm, 2.63 GHz (between 7th, 2.48, and 8th, 2.83 GHz) at 5 mT; 6.7 rad/µm, 3.61 GHz (10th at 3.54) at 9.5 mT; 7.8 rad/µm, 4.22 GHz (above the 10th) at 13 mT. Fig. S1 and Fig. 4(a)-(c) agree.

**Literature.** Consistent with the backward-volume dispersion [C-012, not opened].

**Alternatives.** None needed.

**Standard practice.** Reference dispersion by broadband excitation is standard and was done. (checklist P-13, P-29)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1, Fig. 4(a)-(c)
- **Summary:** Recomputed dispersion agrees at all three fields.

### B-02: Phase-matched resonant excitation

**Claim (verbatim).** "The Fourier-synthesized source excites finite-wave-vector spin waves when its velocity matches the spin-wave phase velocity; at 9.5 mT, this results in a direct resonant excitation by the tenth harmonic of the magnetoelastic excitation." (Abstract)

**Internal evidence.** At 9.5 mT the tenth harmonic dominates (decomposed m_z 4.8e-3 against 2.0e-3 for n = 9). Control amplitudes are 0.6, 4.7-5.1 and 1.2e-3 at 5, 9.5 and 13 mT, and the m_z-strain phase fitted from the vector paths has magnitude 8, 104 and 158 degrees: a resonance passed through. Detuning at 9.5 mT: 3.605 - 3.542 = 63 MHz, inside the 96 MHz half width.

**Literature.** Kunz et al. image resonant SAW-driven spin waves and their phase [C-013].

**Alternatives.** Ordinary magnetoelastic resonance is the same matching condition here, as the paper states.

**Standard practice.** Field sweep and single-harmonic control were done. (checklist P-5, P-7)

**Strongest reading.** Velocity matching and resonance coincide and excite k near 6.5 rad/µm. The data do not separate a Cherenkov process from resonance, which the paper says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), (g)-(i)
- **Summary:** Field dependence and phase progression show resonance at the tenth harmonic.

### B-03: Wake trailing the pulse

**Claim (verbatim).** "Multiharmonic excitation produces a magnetization wake trailing the localized strain pulse" (Abstract; Sec. III A; Fig. 4(e))

**Internal evidence.** At 9.5 mT the envelope is largest just behind the strain peak (about 9e-3, 0.7 µm behind) and falls with distance behind it (about 5e-3 at 4-5 µm, about 3e-3 at 6.5-8 µm) until the next pulse. The 5 mT profile falls similarly. A pattern that repeats every 9.6 µm is what a periodic pulse train must give in steady state, so periodicity does not argue against a wake.

**Literature.** The supplement states the multiharmonic response equals the coherent sum of the single-harmonic responses in the linear regime; the wake and the sum of harmonics are two descriptions of one response. A linear estimate made in Phase 7 reproduces the relative harmonic amplitudes (see A-10).

**Alternatives.** A switch-on transient contributes at 2.2 ns (less than one 2.82 ns period); no time series or isolated pulse is shown. This limits how the decay length is read (C-01), not the presence of a trailing envelope.

**Standard practice.** Time evolution or an isolated pulse would strengthen the result (P-25); a note, not a gap in this claim. (checklist P-3, P-6, P-15, P-25, P-26)

**Strongest reading.** As written, for the periodic pulse train simulated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d)-(e); suppl. Sec. SV
- **Summary:** The envelope is largest just behind the strain peak and falls with distance behind it, unlike the single-harmonic control.

### B-04: Single harmonic gives a periodic response

**Claim (verbatim).** "continuous driving at the tenth SAW harmonic alone, with the same total acoustic energy, produces a conventional periodic magnetoelastic response." (Abstract; Fig. 4(g)-(i))

**Internal evidence.** The control profiles are uniform sinusoids across the window at all three fields. This verdict covers the periodic response only.

**Literature.** Expected for linear forced response [C-005].

**Alternatives.** None needed.

**Standard practice.** Control shown. (checklist P-3)

**Strongest reading.** Periodic response at the drive wave vector.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(g)-(i)
- **Summary:** Fig. 4(h) shows a uniform periodic response; the energy qualifier is judged in B-05.

### B-05: Equal acoustic energy of the control

**Claim (verbatim).** "both strain waveforms normalized to the same total acoustic energy" (Sec. I; Abstract; Sec. II B; Fig. 4 caption)

**Internal evidence.** Read from the vector paths with the figure's own right-axis ticks (8e-3 = 19.56 pt): the multiharmonic strain peaks at 1.00e-2, as stated; the control strain amplitude in (g), (h), (i) is 0.99e-3, not the stated 3.16e-3. The control m_z amplitude equals the n = 10 component of the multiharmonic run at every field: 0.61 and 0.65e-3 (5 mT), 4.7 and 4.8e-3 (9.5 mT), 1.2 and 1.2e-3 (13 mT). For linear dynamics that equality holds only if both used 1e-3. Energy ratio control/multiharmonic is then (1e-3)^2 / [10 x (1e-3)^2] = 1/10.

**Literature.** The supplement (Sec. SV) uses the per-harmonic amplitude for its single-harmonic runs and says so; the main-text control appears to be of that kind.

**Alternatives.** A wrong strain curve in the plot alone would not explain the matching m_z. A sqrt(10) drive saturating back to the linear 1e-3 response at all three fields, including off resonance, is not credible.

**Standard practice.** An energy-matched control must be run at the stated amplitude. (checklist P-3, P-13, P-14, P-15)

**Strongest reading.** The control is a single harmonic at the same amplitude as one component of the pulse. The abstract's contrast then holds without the energy qualifier: the response is linear (Sec. II B; suppl. Sec. SV), so rescaling a single-frequency drive leaves it periodic (B-04), while the pulse train gives a trailing envelope (B-03). Sizes cannot be compared. The energy statement is a premise of that headline result (B-04), not a result of its own. Hence Major, not Critical.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)-(i) and caption; Sec. II B
- **Would settle it:** Rerun the control with A = 3.16e-3 and replot Fig. 4(g)-(i); or release the input files.
- **Summary:** The plotted control ran at the per-harmonic amplitude, a tenth of the stated energy.

### B-06: Weaker resonant component argument

**Claim (verbatim).** "note that the resonant tenth-harmonic component is larger in the control, so the wake appears despite a weaker resonant component." (Sec. II B)

**Internal evidence.** The n = 10 component at 9.5 mT is 4.8e-3 (multiharmonic, decomposed) and 4.7e-3 (control). It is not larger in the control.

**Strongest reading.** The envelope shape differs between the two runs; no statement about a weaker resonant component follows. The shape difference does not need it: in the linear regime (Sec. II B; suppl. Sec. SV) it is independent of the control's amplitude, so removing the clause leaves the conclusion standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(e), (h)
- **Would settle it:** The rerun of B-05.
- **Summary:** Both runs have the same tenth-harmonic amplitude.

### B-07: Phase relation across resonance

**Check.** Sinusoidal fits to the plotted curves give |phase| = 8, 104 and 158 degrees at 5, 9.5 and 13 mT: consistent with the words 'nearly', 'close to' and, loosely, antiphase.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(g)-(i)
- **Summary:** Fitted phase magnitudes are 8, 104 and 158 degrees.

### B-08: Previous-pulse explanation

**Claim (verbatim).** "this wake has not fully decayed when the next pulse arrives." (Sec. III A)

**Internal evidence.** The envelope falls with distance behind the strain peak but is still about 3e-3 (a third of its maximum) near the next pulse (B-03), consistent with a lifetime of 1.66 ns against a 2.82 ns pulse period.

**Alternatives.** A switch-on transient at 2.2 ns may contribute; no time series is shown.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e), suppl. Table S3
- **Summary:** The envelope is still about a third of its maximum when the next pulse arrives.

### B-09: Wake as evidence for Cherenkov mechanism

**Claim (verbatim).** "The pronounced wake under multiharmonic SAW excitation, absent in the corresponding single-harmonic response, provides additional evidence for a Cherenkov-type excitation mechanism." (Sec. III A)

**Internal evidence.** Linearity (suppl. Sec. SV) makes the multiharmonic response the sum of single-harmonic responses, each uniform; their sum is non-uniform regardless of mechanism. Asymmetric envelopes also appear at 5 mT (Fig. 4(d)), where no harmonic is phase matched. The absence of a wake in a single harmonic is automatic.

**Literature.** Yan 2013 identify Cherenkov emission by wave fronts from a source exceeding a threshold speed [C-001].

**Alternatives.** Off-resonant interference; transient ringing.

**Standard practice.** A discriminating test varies source speed or threshold with the spectrum fixed (P-7). (checklist P-5, P-7, P-26)

**Strongest reading.** A trailing envelope is what a source faster than the group velocity should leave, so it is consistent with Cherenkov-type emission; it does not separate that from resonance. Sec. IV says as much ("rather than a proof that separates the two"), and Sec. I A calls the two complementary descriptions, so only the weight of "additional evidence" is at issue.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d)-(f); Sec. IV; suppl. Sec. SV
- **Would settle it:** Single isolated pulse with variable speed v across the minimum phase velocity and crossings: emitted k should follow omega(k) = kv.
- **Summary:** The trailing wake is consistent with Cherenkov-type emission but follows from linear superposition, so it adds little independent evidence.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
