# Scrutiny, group D: Sound velocity and propagation

### D-01: Sound velocity 2640 m/s

**Claim (verbatim).** "The obtained speed of sound, vs = 2640 m/s" (Sec. III)

**Internal evidence.** 4 × 80e-9 m / 121.2e-12 s = 2640 m/s: the arithmetic is right. It rests on 8.2 GHz being the quarter-wave fundamental of the 80 nm film alone. That is not shown. A quarter-wave condition suits a film on a much stiffer substrate, but the paper gives no impedances. With a half-wave condition the value is 1320 m/s; if the 40 nm STO layer takes part, d is not 80 nm. No uncertainty is given.

**Literature.** The relation is attributed to [4]; only its abstract could be read, which does not contain it [C-004].

**Alternatives.** The slow oscillation may involve the buffer and substrate, or be a Brillouin-type oscillation whose frequency depends on refractive index and probe wavelength, not thickness [C-003].

**Standard practice.** Thickness series or a layered acoustic model (P-9).

**Strongest reading.** If 8.2 GHz is the quarter-wave resonance of the 80 nm film, vs is about 2.6 km/s.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Frequency against film thickness, or a multilayer model with known STO and LSAT constants.
- **Summary:** Depends on an untested mode assignment.

### D-02: Comparison with parent films

**Claim (verbatim).** "is found to be lower than the reported sound speed in parent BaFe2As2 thin films (3100–3400 m/s [3, 5])." (Sec. III)

**Internal evidence.** 2640 is below 3100-3400, a difference of 15-22 %.

**Literature.** The published forms of [5] and [3] were read only as abstracts [C-002, C-005]; neither abstract gives a velocity. A 2021 preprint by largely the same authors as [5] reports 2457 m/s (9 nm) and 1290 m/s (60 nm) [C-003], which would not support the range; it is the preprint version, its numbers may have changed before publication, and the verdict does not rest on it.

**Alternatives.** Differences in thickness, substrate and mode assignment could account for any difference.

**Standard practice.** Compare like with like, with uncertainties.

**Strongest reading.** Not determinable here: the cited values could not be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Blocked by:** D-01
- **Basis:** C-003
- **Would settle it:** The velocity values and their film thicknesses as printed in [3] and [5].
- **Summary:** Cited values could not be read; a related preprint reports lower ones.

### D-03: Softening from Co and strain

**Claim (verbatim).** "the reduced value of vs may be attributed to elastic softening caused by Co substitution and thin-film strain." (Sec. III)

**Internal evidence.** No undoped reference film, doping series or strain measurement is given.

**Literature.** The abstract of [5] supports that stiffness depends on thickness and strain in BaFe2As2 films [C-002], not that Co substitution softens them.

**Alternatives.** Mode assignment (D-01), film thickness, porosity or buffer-layer participation.

**Standard practice.** Same-geometry comparison of doped and undoped films.

**Strongest reading.** A hypothesis for a difference that is not yet established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Sec. III
- **Would settle it:** Identical measurement on an undoped film of the same thickness on the same substrate.
- **Summary:** Neither the difference nor its cause is established.

### D-04: f1 as the film transit frequency

**Claim (verbatim).** "The laser pulse excites a longitudinal strain wave with the initial frequency of f1 , associated with the acoustic pulse passing through the film thickness" (Sec. III)

**Internal evidence.** The transit time is d/vs with vs from D-01, that is 80 nm / 2640 m/s = 30.3 ps = T2/4 by construction. It equals 1/f1 only because Table I has f1 ≈ 4 f2, so it is not an independent check. A fundamental thickness resonance has period 2d/v or 4d/v; d/v is not a mode of the quarter-wave series the paper uses.

**Literature.** Time-domain Brillouin scattering gives f = 2nv/λ, independent of thickness [C-003, C-008].

**Alternatives.** Brillouin oscillation in a transparent layer or substrate. For STO the value scaled to 800 nm is about 46 GHz [C-008], too high. For LSAT the reviewer's unverified estimate (n ≈ 2.0, v ≈ 6.5-6.8 km/s) is 32.5-34 GHz. A short life and a signal before the pulse reaches the substrate (about 30 ps) count against that reading; it should still be tested.

**Standard practice.** Probe-wavelength dependence to separate Brillouin from thickness modes (P-9).

**Strongest reading.** The origin of the fast feature is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Change the probe wavelength or angle, and the film thickness.
- **Summary:** Transit-time match is circular; Brillouin origin not tested.

### D-05: Why the fast mode loses coherence

**Claim (verbatim).** "This coherent longitudinal acoustic thickness mode rapidly loses coherence due to energy transfer to the substrate, dephasing at the substrate/film interface, and possibly anharmonic coupling with other acoustic modes." (Sec. III)

**Internal evidence.** No impedance estimate, interface characterization or control is given. That the fast feature dies early is shown (B-05); the reasons are not.

**Literature.** None cited.

**Alternatives.** Optical detection depth, inhomogeneous thickness, or a feature that was never a thickness mode.

**Standard practice.** Reflection coefficients from impedances; thickness or substrate series.

**Strongest reading.** Transmission into the substrate is a plausible contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** An acoustic-impedance calculation and a substrate or thickness comparison.
- **Summary:** Listed mechanisms are not tested.

### D-06: Timing of the slow mode as an echo

**Claim (verbatim).** "the ∼30 ps propagation time is in good agreement with the onset of excitation of the f2 echo mode shown in Fig. 1(c)" (Sec. III, last paragraph)

**Internal evidence.** Read as 20 + 30 = 50 ps. L2 reaches 10 % of its maximum at 56 ps and 50 % at 75 ps (tg,2 = 75.5 ps); the refit puts the rise at 44 ps. No criterion for "good agreement" or uncertainty is given. The 30 ps is T2/4 by construction. The 20 ps delay is not explained: in Table I mode 1 already has 19 % of its peak amplitude at 20 ps.

**Literature.** Not applicable.

**Alternatives.** Coincidence within a window some tens of ps wide.

**Standard practice.** Onset criterion and uncertainty.

**Strongest reading.** The slow component builds up tens of picoseconds after excitation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 1(c), Table I
- **Would settle it:** Onset times with uncertainties and their scaling with film thickness.
- **Summary:** Onset value is model dependent and the transit time not independent.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
