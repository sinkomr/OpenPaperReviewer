# Phase 3: Group B, Lifetimes and bandwidths

### B-01: Lifetimes of 48.5 and 14.2 ps

**Claim (verbatim).** "The devices achieve ultrafast relaxation lifetimes of 48.5 ps in MoS2/Au and 14.2 ps in MoSe2/Ag" (Abstract; p. 4; Fig. 1b)

**Internal evidence.** The traces decay on tens of picoseconds (MoS2) and about ten (MoSe2). No uncertainty, fit window, baseline or fit function is given. The curves sit on a pre-pulse level of 0.1 to 0.15 (Fig. 1b); without subtraction an exponential through the MoS2 points at 8, 50, 100 and 140 ps gives about 75 ps, with about 0.1 subtracted about 50 ps (reviewer estimate from read values). The same device type gives 44.6 ps in Fig. 2c. The interface is Ni, not Au.

**Literature.** Picosecond responses in monolayer MoS2 have been reported [C-005].

**Alternatives.** Carrier recombination or trapping, or circuit response, can set the decay.

**Standard practice.** P-2, P-6, P-12.

**Strongest reading.** Decay times of order 50 ps and 15 ps for one device each.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 2c; p. 12
- **Would settle it:** Fits with stated baseline, window and uncertainty on several devices, with the instrument response.
- **Summary:** Values lack uncertainty and depend on baseline treatment

### B-02: 3-dB bandwidths 4.4 and 7.5 GHz

**Claim (verbatim).** "translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively." (Abstract; p. 4; Fig. 1c)

**Internal evidence.** Fig. 1c plots current amplitude and draws its guide at 0.5, where the labelled 4.4 and 7.5 GHz sit. For an amplitude, 3 dB is 0.707, not 0.5 (0.5 is -6 dB). For an exponential response f3dB = 1/(2πτ): 3.3 GHz for τ = 48.5 ps and 11.2 GHz for 14.2 ps (the 0.5 crossings would be 5.7 and 19.4 GHz). The reported pair matches neither, and its ratio is 1.7 where the lifetimes differ by 3.4. Reviewer FFT of the digitized Fig. 1b traces at the 0.707 level gives 3.2-4.2 GHz (MoS2) and 4.1-6.2 GHz (MoSe2), range set by the baseline choice. The 165 ps window of Fig. 1b resolves only about 6 GHz.

**Literature.** No source needed: definition of 3 dB and the Fourier transform of an exponential.

**Alternatives.** Baseline, window and padding choices move the crossing.

**Standard practice.** P-3, P-13.

**Strongest reading.** The Fig. 1c spectra fall to half amplitude at about 4.4 and 7.5 GHz and the responses have GHz-scale bandwidth; as 3-dB values the two numbers are inconsistent with the figure and the lifetimes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b,c
- **Would settle it:** Define the level, the record length and the baseline, and give f3dB at 0.707 with uncertainty.
- **Summary:** Read at the half-amplitude level and inconsistent with the lifetimes

### B-03: Fast rise then exponential decay

**Claim (verbatim).** "the time-resolved photocurrent waveforms display an ultrafast pulse rise followed by a rapid exponential decay (Fig. 1b)." (Results, p. 4)

**Internal evidence.** Fig. 1b shows a pulse and decay. The MoS2 decay has a quick initial drop (1 to 0.8 within a few ps) and then a slower part on a non-zero baseline, so a single exponential is approximate.

**Literature.** -

**Alternatives.** -

**Standard practice.** P-7.

**Strongest reading.** A pulse followed by decay over tens of picoseconds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Would settle it:** Show fits and residuals.
- **Summary:** Decay is not a clean single exponential

### B-04: Cold diffusion is too slow

**Claim (verbatim).** "In layered semiconductors with room-temperature mobilities below 100 cm²V⁻¹s⁻¹, conventional cold-carrier diffusion requires hundreds of picoseconds to extract charges across micron-scale distances." (Results, p. 4)

**Internal evidence.** With D = μkT/q, μ ≤ 100 cm2/Vs gives D ≤ 2.6 cm2/s; t = L²/2D for L = 1 µm is at least 1.9 ns. The claim's 'hundreds of picoseconds' is conservative for micrometre distances.

**Literature.** -

**Alternatives.** -

**Standard practice.** -

**Strongest reading.** Cold diffusion over micrometres takes at least hundreds of picoseconds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4
- **Summary:** Einstein relation gives nanoseconds

### B-05: GHz response proves hot-carrier transport

**Claim (verbatim).** "The realization of a multi-GHz photoresponse at zero bias demonstrates that interfacial charge extraction completely circumvents band-edge drift limits and is governed by non-equilibrium hot-carrier transport" (Results, pp. 4-5)

**Internal evidence.** Only the speed of the response is offered. A decay can be fast because carriers recombine or are trapped, with no transport to the contact at all.

**Literature.** Monolayer MoS2 photodetectors show about 3 ps intrinsic response attributed to carrier and exciton recombination, not to hot-carrier extraction [C-005].

**Alternatives.** Recombination, trapping, displacement current and circuit response; none excluded.

**Standard practice.** P-5, P-20.

**Strongest reading.** The zero-bias signal is not slower than tens of picoseconds.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1b,c; C-005
- **Would settle it:** Compare decay with a measured carrier lifetime on the same flake and vary the contact distance.
- **Summary:** Speed alone does not identify transport

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
