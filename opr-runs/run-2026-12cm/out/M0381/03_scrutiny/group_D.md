# Phase 3: Group D, Measured Q

### D-01: Lattice Q of 3.2e5

**Claim (verbatim).** "a room-temperature circuit of standard discrete components reaches Q = 3.2 × 10⁵" (Abstract; Fig. 5c)

**Internal evidence.** Q = 3.2e5 means a width of 0.62 Hz. In Fig. 5c points are 0.5 Hz apart and only the maximum, about 3.8e7 Ω, lies above peak/√2 (2.7e7 Ω); the next is 2.3e7. As Methods states, the curve is a Lorentzian fitted to |Z|; its width at peak/√2 is 0.62 Hz, so the figure and the number agree. That shape is not a single pole's |Z|. A single-pole |Z| line fits the digitised points with smaller residuals (still imperfectly) and lets the width fall far below 0.1 Hz. The neighbouring points put the half-power width under 1 Hz (Q above about 2e5) if the line has one maximum and the high point is not a noise excursion; they set no upper value.

Fig. 5d,e, at the stated optimum (4.18 nF, 88 mV), give 1.24e5 with 0.6 Hz steps. The conditions of Fig. 5c are not stated. No uncertainty or repeat is given.

**Alternatives.** Drift during the sweep can narrow or distort a line; V16 near the noise floor (Ext. Data Fig. 1a) can produce a high single point; the paper notes both noise and jitter. Neither is excluded by a repeated or reversed sweep.

**Standard practice.** Several points per linewidth, a stated model, an uncertainty and repeats (P-2, P-12, P-14) [C-010].

**Strongest reading.** A driven response with a sharp feature of width about 1 Hz or less, Q of order 1e5 or above; the two-digit value is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c-e; Methods p.21; C-010
- **Would settle it:** Repeated up and down sweeps with 0.05 Hz steps at stated κ and V_Amp, with complex fits and uncertainties; or a ring-down.
- **Summary:** One point above half-power, so the value depends on the assumed lineshape; no uncertainty, repeats or conditions; other sweeps give 1.24e5.

### D-02: Passive resonator Q

**Claim (verbatim).** "compared with Q = 88 for a passive resonator built from the same type of components" (Abstract; S1)

**Check.** 201146 − 198872 = 2274 Hz about 200009 Hz gives Q = 88. The "passive" case is the same node with the converter unpowered, which S1 says then loads it with about 3Rg. That makes the baseline somewhat lossier than a bare LC node.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1b
- **Summary:** Fig. S1b half-power frequencies give 200009/2274 = 88.

### D-03: Single node with gain

**Check.** Half-power frequencies 199647 and 199903 Hz give 780, and the line is sampled by many points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1b, Fig. 5c
- **Summary:** 199775/256 = 780; the peak is well sampled.

### D-04: Dimer Q

**Check.** 1.82e4 at 200.5 kHz is an 11 Hz width; in Fig. 5c the points are about 10 Hz apart, so the value is as poorly constrained as D-01. It is the best of the amplitudes 1.1-1.2 V (Fig. S2d,e). The order 1e4 stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c, Fig. S2e
- **Would settle it:** Finer sweep with repeats.
- **Summary:** An 11 Hz width from points about 10 Hz apart, selected as the best of three amplitudes, without uncertainty.

### D-05: Cause of the dimer limit

**Check.** **Internal evidence.** S2 cites a 750 Hz interval over which the reconstructed eigenvalue nearest the origin "stays close to it", and calls this fluctuation. No time series or repeated spectra are shown. S2 says the interval is not a linewidth, yet a resonance wandering by 750 Hz during a sweep would not give the clean 11 Hz line of Fig. S2e. Eq. (7) predicts broadening but not its size.

**Alternatives.** Coarse 201-point sampling, the ill-conditioned (I+T)(I−T)^-1 reconstruction near resonance, gain-loss imbalance, or drive-amplitude tuning could each limit the dimer.

**Standard practice.** Repeated linewidth and centre-frequency records for both circuits under matched conditions (P-4, P-15).

**Strongest reading.** The dimer's best measured Q was about 2e4.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S2, Fig. S2
- **Would settle it:** Time series of peak frequency and width for dimer and lattice at matched drive.
- **Summary:** The 750 Hz 'cloud' is a range in reconstructed spectra, not a measured time fluctuation, and coexists with an 11 Hz line.

### D-06: Sharp optimum in κ and drive

**Check.** Fig. 5d,e show one spectrum far sharper than its neighbours. 1.24e5 is a 1.6 Hz width against a 0.6 Hz step, read without a stated fit. The sharp optimum stands; the value is approximate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d,e; p.21
- **Would settle it:** Finer steps at the optimum with repeats.
- **Summary:** The peak is clear; its Q rests on about three points and has no uncertainty.

### D-07: Two sweeps reproduce Qmax

**Check.** The κ sweep at 88 mV and the amplitude sweep at 4.18 nF share one setting. Identical values to three digits there are what one shared trace gives. No sign of two acquisitions (different noise, timestamps) is shown (P-11).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.13, Fig. 5d,e
- **Would settle it:** Show the two traces at the shared setting separately.
- **Summary:** Both sweeps pass through (4.18 nF, 88 mV); nothing shows the shared spectrum was acquired twice.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
