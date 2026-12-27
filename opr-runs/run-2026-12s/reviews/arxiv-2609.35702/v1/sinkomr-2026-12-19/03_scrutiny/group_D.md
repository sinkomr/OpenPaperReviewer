# Group D: Single emitters SE1 and SE2 (Sample B)

### D-01: Two isolated, stable peaks on the red edge

**Check.** Fig. 3a shows two narrow vertical lines (SE1 at 1278.99 nm, SE2 at 1279.02 nm per SI p.27) over about 2.7 h of repeated scans, with the cavity reflection overlaid. The lines persist across scans. How many other spectral regions or cavities were searched, and why the red edge, is not stated (Q-14), but the observation itself is as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3a shows both lines persisting over the 2.7 h series.

### D-02: Individual V centres with high-purity single-photon emission

**Claim (verbatim).** "we isolate individual vanadium centers with high-purity single photon emission" (Abstract; p.7)

**Internal evidence.** Fig. 4c: g⁽²⁾(0) = 0.0184 ± 0.0082, not background-corrected, 992 ns bins, bins normalised to the level at large delay. The two-equal-emitter threshold derived for the detector is 0.346 (D-06). The measured value is (0.346 − 0.0184)/0.0082 = 40 standard deviations below it and about 19 times smaller. The value is 2.2 σ above zero and is attributed to dark counts. For two emitters of relative brightness r, g⁽²⁾(0) = 2r/(1+r)² × S_SE, with S_SE = e^(−40/109) = 0.693 (SI Eq. 53): 0.0184 corresponds to r ≈ 0.013, so any second emitter in the cavity mode and the laser line would have to be about 1 % as bright as SE1. SE2 also shows antibunching (Fig. S12a, zero bin ≈ 0.15, read, with no value quoted). The bunching at |n| = 1–20 reaching 1.45 raises the neighbouring bins; it does not affect the zero bin and makes the normalisation to large delay conservative.

**Literature.** Single V⁴⁺ centres in 4H-SiC were isolated in bulk with a fitted g⁽²⁾(0) = 0.1(1) [C-001] and a measured g⁽²⁾(0) = 0.255 ± 0.180 [C-002]; the value here is lower and has a smaller uncertainty, with a different (pulsed, resonant) method.

**Alternatives.** A single fluctuating emitter (blinking) does not produce antibunching of this depth at zero delay. Two emitters at the same frequency inside the 19 GHz cavity and the 750 MHz line would raise g⁽²⁾(0) toward 0.35 unless very unequal. Detector afterpulsing would raise it, not lower it.

**Standard practice.** Background level and dark-count rate should be reported next to a g⁽²⁾ with a non-zero minimum; the signal-to-background ratio is not given in the main text (the SI derivation uses a ρ not stated numerically). The dead time is taken at the datasheet's upper bound, the conservative choice.

**Strongest reading.** SE1 emits at most one photon per pulse, at a purity (g⁽²⁾(0) < 0.03 uncorrected) that excludes a second emitter of more than a few per cent of its brightness.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c, SI Sec. 7.1, Fig. S12; C-001, C-002
- **Summary:** g⁽²⁾(0) = 0.018 ± 0.008 sits 40 σ below the dead-time-corrected two-emitter threshold of 0.346.

### D-03: The emitter is an implanted V⁴⁺ centre

**Check.** Evidence is indirect: the line (1278.99 nm) lies about 0.17 nm (≈ 31 GHz) from the 1278.8 nm V⁴⁺ GS1–ES1 line of [15] (C-001), within the inhomogeneous distribution of the implanted ensemble; the emission is ZPL light under resonant excitation; the line is lost by ionization and recovered by the 905 nm repump (Fig. 3, S8–S10), as expected for a charge-sensitive deep centre. No spin or hyperfine signature or isotope check ties it to V. Given the sample (HPSI SiC implanted with V only) and the wavelength, V⁴⁺ is the likely identity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Wavelength, ZPL character and charge dynamics fit V⁴⁺ in an implanted sample; no direct signature is shown.

### D-04: SE1 lifetime of 109 ns

**Check.** Fig. 4b: mono-exponential fit, 109 ± 1 ns, over about six lifetimes with a residual structure not visible on the log scale. The collection window opens after the AOM edges, so edge effects are excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A clean single-exponential decay of 109 ± 1 ns is shown.

### D-05: The lifetime reduction is a Purcell enhancement

**Claim (verbatim).** "a Purcell-enhanced lifetime of 109 ns" (Abstract; p.7)

**Internal evidence.** The attribution rests on the comparison of 109 ns with the bulk value of 167 ns taken from [15] (p.6). The paper does not report SE1's lifetime with the cavity detuned, nor the lifetime of any unstamped emitter in Sample B. SE2 shows 137.9 ± 1.2 ns (Fig. S12b), explained by poorer coupling. The ensemble in Sample A shows the ZPL lifetime following the cavity detuning against an off-resonance baseline of ≈ 160 ns (Fig. S5), which is a proper control for that sample. For SE1, Eq. (7) of the SI gives F_P = 12–118 with D = 0.25 and η_QE = 0.02–0.2; with the theoretical η_rad = 0.23 and D = 0.39 of [14] (C-003) it gives 6.6. The simulated F_P ≈ 30 (SI p.16) with those same inputs predicts τ between 147 and 71 ns, which brackets 109 ns without discriminating.

**Literature.** [15] reports a 167 ns ensemble lifetime for this line and a lifetime of about 0.17 µs for implanted single V centres in bulk, "identical to ensemble" (C-001); [14] reports 163–164 ns (C-003). Implantation alone therefore does not shorten the lifetime in bulk in these sources, which supports the attribution. Crook et al. (C-005) obtain the Purcell factor of a SiC centre from on- and off-resonance lifetimes of the same emitter.

**Alternatives.** Non-radiative coupling to the nearby Si layer or the interface, strain from stamping, lattice damage in this particular anneal, and emitter-to-emitter variation. Nothing in the paper excludes these by measurement. The apparatus can shift the cavity by nanometres (N₂ condensation, SI p.7), far more than the 19 GHz cavity width, so a detuned-cavity lifetime of SE1 was within reach.

**Standard practice.** On/off-resonance lifetimes of the same emitter (P-24).

**Strongest reading.** SE1's decay time (109 ± 1 ns) is 35 % shorter than the bulk value of 167 ns reported in the literature and in this paper's own off-resonance ensemble data, and is consistent with, but not independently shown to result from, a Purcell factor of order 10–100. The abstract states the cause as established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4b, Fig. S5, Fig. S12b, SI p.16; C-001, C-003, C-005
- **Would settle it:** the lifetime of SE1 with the cavity tuned several linewidths away, and of an emitter in an unstamped region of Sample B.
- **Summary:** The shorter lifetime is shown and plausible as Purcell, but its cause is not tested on the emitter itself.

### D-06: Dead-time-corrected threshold 0.346

**Check.** S_SE = exp(−τ_d/τ_SE) = exp(−40/109) = 0.693; threshold = ½ S_SE = 0.3465, as stated (0.346). The derivation (SI Sec. 7.1) is self-consistent; the dead time is the datasheet's upper bound (conservative).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: 0.5 × e^(−40/109) = 0.3465.

### D-07: SE2 gives similar lifetime and antibunching

**Check.** SE2: τ = 137.9 ± 1.2 ns against 109 ns for SE1 (Fig. S12b), a 27 % difference that the SI itself calls "slower". Antibunching is shown on a log-delay histogram (Fig. S12a), with a zero-bin value near 0.15 (read; not quoted) against 0.018 for SE1. Both are below 0.346, but "similar" overstates the agreement of the numbers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S12, SI p.28
- **Would settle it:** the SE2 g⁽²⁾(0) value with its uncertainty.
- **Summary:** SE2 is antibunched and shortened, but at 138 ns and g⁽²⁾(0) ≈ 0.15 it is not "similar" to SE1.

### D-08: Bunching caused by spectral diffusion

**Check.** Bunching of up to 1.45 (SE1) and 2.4 (SE2) at |n| ≤ 20 (20 µs) vanishes at 6 K (Fig. S12a). Wolfowicz et al. observed bunching on a 2 µs scale in single implanted V⁴⁺ and attributed it to a shelving state during optical pumping (C-001), and the V⁴⁺ ground state has a spin-½ electron coupled to a 51V nuclear spin of 7/2 (C-002). Spin relaxation in V⁴⁺ speeds up strongly with temperature between 100 mK and 2 K [C-008], so the disappearance of a spin-shelving bunching at 6 K is also expected. The temperature dependence therefore does not distinguish spectral diffusion from optical spin pumping. The paper's own repump-induced shift (Fig. S11) shows that the emitter's frequency changes, but on timescales of 0.2 s, not microseconds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Fig. S12a; C-001, C-008
- **Would settle it:** g⁽²⁾ with an applied magnetic field and with the laser detuned across the line, which would separate spin shelving from frequency diffusion.
- **Summary:** The bunching and its temperature dependence are shown; spin shelving is an equally likely cause.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-05
- Registry changes made in this phase: none
