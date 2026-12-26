# Group C: Guided waves and dispersion

### C-01: Waves launched from the step

**Claim (verbatim).** "tilting onto the [0001] zone axis extinguishes vertical breathing contrast and directly images directional 6.7-kilometer-per-second in-plane Lamb wavepackets frequency-locked across both terraces" (Abstract)

**Internal evidence.** Sloped wavefronts leaving the step are clearly visible on both terraces (Fig. 3A,B), with more forward than backward power (5.8×, 3.4×) and spectral peaks at 42–44 GHz. The 6.71 km/s line is calculated from elastic constants and drawn on the maps; it is not a fitted speed. The fitted numbers are a phase speed of 7.6–8.0 km/s and a crest-ridge fit of 7.38 ± 0.42 km/s. On 43L the visible fronts reach only about 350–400 nm, against about 1000 nm on 59L. 'Frequency-locked' rests on peaks of 43.0 and 43.9 GHz with a 7.2 GHz window width.

**Literature.** Step- and edge-launched in-plane waves have been imaged before [C-002, C-003].

**Alternatives.** Residual frame-shift oscillation in the 30–45 GHz band (Fig. S1B) would add contrast in phase across the field and could bias spectral amplitudes; it cannot easily produce the sloped fronts. No scan of a step-free region is shown.

**Standard practice.** Speed should be fitted with an uncertainty and compared with a step-free control (P-3).

**Strongest reading.** The step launches in-plane-sensitive waves near 43 GHz into both terraces; their speed is of order 7 km/s; 6.71 km/s is a model value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, section S5
- **Would settle it:** Fitted front and crest speeds per terrace with uncertainties, on unfiltered data.
- **Summary:** Step-launched waves are imaged; the 6.7 km/s value is calculated, not measured.

### C-02: 43 GHz peak on both terraces

**Claim (verbatim).** "outgoing [0001] basal wave power on both terraces—even on the thinner 43L terrace whose own vertical breathing cavity oscillates at 60.0 GHz—peaks sharply at 42 to 44 GHz" (Results, p8; Fig. 3C,D)

**Internal evidence.** Both maps peak in that band. The 43L map is not sharp: it has several lobes between k = 0.01 and 0.045 rad/nm and power from 30 to 50 GHz. The window FWHM is 7.2 GHz.

**Strongest reading.** The strongest outgoing power on both terraces is near 43 GHz, within a few GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C,D
- **Would settle it:** Peak frequencies with uncertainties from repeat [0001] scans.
- **Summary:** Peak near 43 GHz on both; 'sharp' overstates the 43L map.

### C-03: Dispersion solution and avoided crossing

**Check.** An independent Rayleigh–Ritz solve of the symmetric plate modes made for this review (h = 36.3 nm, the paper's constants) gives 39.46 and 47.35 GHz at k = 0.0405 rad/nm (gap 7.90 GHz), and 0.05 GHz with C13 = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: section S5
- **Summary:** Gap reproduced independently.

### C-04: Observed packet explained by the crossing

**Claim (verbatim).** "level repulsion bends the dispersion branches apart so that 43-GHz hybridized phase crests near k⊥ ≈ 0.035 rad/nm (λ ≈ 182 nm) travel at phase velocity vp = 2πf/k⊥ ≈ 7.8 km/s inside the 6.71-km/s causal group envelope" (Results, p9)

**Internal evidence.** Re-solved for this review at k = 0.0346 rad/nm on 59L: S1 is at 44.8 GHz for h = 36.3 nm and 44.0 GHz for h = 37.06 nm (the thickness implied by the measured 43.25 GHz, section S1); S0 is at 35.4–35.6 GHz. S1 therefore passes within the 7.2 GHz window width of the measured point and gives a phase speed of 8.0–8.1 km/s. Its group speed there is only 1.6–1.8 km/s, and at 43.0 GHz exactly every symmetric branch has a group speed below 1 km/s. Such a packet cannot reach about 1000 nm in 150 ps (6.7 km/s), as the fronts in Fig. 3B seem to. Those far fronts may be lower-frequency S0 waves (5–6.5 km/s) inside the 25–52 GHz band-pass. The paper's FDTD forward spectrum (Fig. S6C) peaks near 33–35 and 50–55 GHz with little power near 43 GHz.

**Literature.** Aversa et al. report 6.7 ± 0.8 km/s at 2–5 GHz in 90–410 nm flakes and describe the waves as not pure Lamb modes [C-004].

**Alternatives.** A different elastic constant, bent geometry, a source that keeps driving near 43 GHz, or processing residue (Fig. S1B) could place power there; none is tested.

**Standard practice.** Data, linear theory and forward simulation should agree on where the power is (P-12).

**Strongest reading.** The 43 GHz peak on 59L is compatible, within window resolution, with the slow S1 branch near the crossing and its ≈ 8 km/s phase speed; that this hybrid mode makes the travelling wavefronts is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B,D, section S1, Fig. S6C; C-004
- **Would settle it:** Extract the measured (f, k) ridge and front speeds over a range of frequencies and overlay them, with the FDTD spectrum, on the branches.
- **Summary:** S1 lies near the measured peak but is slow; the propagating wavefield is not accounted for.

### C-05: Resonant conversion demonstrated

**Claim (verbatim).** "directly images directional 6.7-km/s in-plane Lamb wavepackets frequency-locked across both terraces to the 43.3-GHz cavity of the thicker terrace, demonstrating resonant phonon conversion across a Poisson-mediated avoided crossing." (Introduction, p3)

**Internal evidence.** The data show waves near the thicker-terrace frequency leaving the step. They do not show that the 59L cavity drives them (no variation of step height or thickness), nor that the crossing mediates it. The simulation run to test the mechanism puts little power near 43 GHz (Fig. S6C), and C13 was not switched off in the stepped-plate simulation.

**Alternatives.** Direct impulsive launching at a free edge, which does not need a breathing cavity or an avoided crossing, is reported for MoS2 and graphite [C-002, C-017].

S1 runs near the measured 43 GHz peak (C-04), which makes the proposal plausible, and the model shows a step radiating (E-01); neither shows that the breathing cavity drives resonant conversion in the specimen.

**Standard practice.** Demonstration would need a control where the coupling is absent or the frequencies are mismatched (P-3, P-4).

**Strongest reading.** A step launches in-plane waves near 43 GHz; conversion of the breathing cavity through the crossing is a proposal.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. S6C; C-002
- **Would settle it:** Steps with a different thick-terrace frequency, and a stepped FDTD with C13 = 0 and with breathing excitation isolated.
- **Summary:** Resonant conversion through the crossing is proposed, not demonstrated.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
