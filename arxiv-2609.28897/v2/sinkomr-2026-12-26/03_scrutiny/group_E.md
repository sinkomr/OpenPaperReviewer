# Group E: TDGL model

### E-01: simulated edge events earlier and faster

**Check.** In Fig. 4d the y0 = 1950 nm trace rises about 10 τ (about 25 ps) before the y0 = 0 trace and rises faster at first. Earlier work also finds position-dependent delay times, but with near-edge absorption slowest at low current, the opposite order [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The simulated traces show both features.

### E-02: mechanism in the simulation

**Check.** The snapshots show a wider normal region for the edge event. The accompanying current and Joule-heating distributions are described but not plotted, and the code is unavailable (P-1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Snapshots are consistent with the described expansion.

### E-03: model explains the experiment

**Claim (verbatim).** "comparing these dynamics with time-dependent Ginzburg-Landau (TDGL) modeling elucidates the physical origins of the position-dependent photoresponse" (abstract)

**Internal evidence.** The model is 4 µm wide against 20 µm measured, at Tsub = 0.5 Tc (about 1.55 K) and 0.8 Idep, with an inductor–50 Ω circuit that omits the amplifier's limited band and the 5 Ω, 470 nH shunt. Voltages are compared by shape only. The paper says the results are not quantitatively representative. Time unit ħ/(kB × 3.1 K) = 2.5 ps, so the simulated features are tens of ps, while measured 10–90% edges are hundreds of ps.

**Literature.** Position-dependent delay from TDGL was reported earlier [C-007]; there near-edge photons give the longest delay at 0.55 Idep, an effect that nearly vanishes at higher current.

**Alternatives.** The measured slew difference could include effects the model lacks: edge-enhanced current, readout bandwidth, or hotspot energy variation.

**Standard practice.** An elucidation claim needs at least a scaled quantitative comparison (P-13).

**Strongest reading.** In a narrower simulated wire, edge absorption gives an earlier and initially faster voltage rise, which is a candidate explanation for the measured behaviour.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 14
- **Would settle it:** Simulated traces passed through the readout transfer function and compared with measured slew and delay differences, including rail current.
- **Summary:** The model gives a plausible qualitative mechanism; no quantitative comparison tests it.

### E-04: same behaviour expected at 20 µm

**Check.** Stated as an anticipation, with the limitation given. No width series of simulations is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** A hedged expectation that the paper states as such.

### E-05: model explains rail improvement

**Claim (verbatim).** "The model also helps explain how the application of superconducting rail current reduces the timing jitter of these devices." (p. 10)

**Internal evidence.** Methods and Fig. 4 describe one current condition with no rail field. The explanation is a verbal argument from lower edge current to later onset. It also assumes partial compensation, whereas Fig. 3c,d shows the order reversed (C-02).

**Literature.** None opened simulates the timing effect of a rail.

**Authors' best reply.** The wording is 'helps explain', and the rail effect is shown experimentally (Fig. 3a,b). The conclusion (p. 12) rests the rail result on that, not on the model, so a caveat suffices.

**Alternatives.** Heating, altered switching current, or changes in vortex nucleation could contribute.

**Standard practice.** Simulate the rail profile (P-13).

**Strongest reading.** A qualitative hypothesis: less edge current delays edge onset and offsets the threshold time walk.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 9–10, 14, Fig. 4
- **Would settle it:** TDGL runs with the rail-modified current profile.
- **Summary:** No simulation includes a rail or a modified current profile.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
