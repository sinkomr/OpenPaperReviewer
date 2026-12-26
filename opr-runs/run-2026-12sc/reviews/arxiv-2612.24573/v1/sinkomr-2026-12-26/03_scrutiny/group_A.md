# Phase 3: Group A, Readout architecture and device

### A-01: Device geometry

**Check.** The SEM image in Fig. 1b shows the circular interleaved structure and the 23 µm dimension; per-channel data for 32 channels appear in Fig. 2d and Fig. A2. Width and pitch are stated, not imaged at resolution; nothing contradicts them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Fig. 1b
- **Summary:** Routine fabrication statement consistent with the figures.

### A-02: Readout memory matched to recovery

**Claim (verbatim).** "the electrical memory of the readout is matched to the intrinsic recovery time of the nanowire, so that the charge deposited on the coupling capacitor by a detection event is cleared within the detector's own recovery." (Sec. 2.1 (also Abstract, Sec. 3))

**Internal evidence.** The component values follow the design rule of [39] (L = C·R²: 51 pF × (50 Ω)² ≈ 127 nH, recomputed). The paper gives no kinetic inductance or electrical recovery constant, so the matching itself cannot be checked. It gives a dead time of 6–7 ns and complete recovery at about 10 ns (Fig. 2a), while the waveform in Fig. 2e has a negative component that returns to zero only at about 20–25 ns, and Sec. 2.2 says it "takes more than 20 ns to return to its baseline". The component values satisfy the condition under which [39] shows analytically that the coupling poles cancel, leaving only the nanowire's own electrical recovery; that is a design argument, not a measurement on this array. The long output tail does not by itself disprove it, since current recovery can outlast efficiency recovery and the amplifier chain can add to the waveform, but it leaves the claim unshown.

**Literature.** [39] establishes, for single SNSPDs, that reducing the coupling capacitance with an RL branch shortens the readout memory and gives a bipolar pulse [C-001]. It does not measure this array.

**Alternatives.** "Recovery" may mean the current recovery, which is slower than efficiency recovery; the paper gives no value to test this. The 7 ns reflection distorts the tail but does not explain its length.

**Standard practice.** A matching claim needs the two time constants side by side (P-12).

**Strongest reading.** The readout is designed by the rule of [39] and yields a bipolar pulse. That the charge is cleared within the nanowire's recovery is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Fig. 2a, Fig. 2e; C-001
- **Would settle it:** State the nanowire kinetic inductance and recovery constant and show the simulated or measured coupling-capacitor charge against the bias-current recovery.
- **Summary:** Designed by the rule of [39], but the recovery constant is never given and the matching is not measured; the pulse tail outlasts the 10 ns efficiency recovery.

### A-03: MCR suppresses readout-induced degradation

**Claim (verbatim).** "this architecture suppresses readout-induced timing degradation, preserves stable operation, and mitigates the trade-off between count rate and timing jitter." (Abstract)

**Internal evidence.** No figure compares this array with and without MCR. Fig. 3c shows jitter rising with rate; it cannot say how much readout-induced degradation was removed.

**Literature.** [39] compares MCR with a conventional readout on a single SNSPD: jitter about 29 ps against 45 ps near 10 Mcps and a nearly constant maximum bias current with rate [C-001]. That supports the direction of the effect at about 10 Mcps per detector. In the array each channel runs at about 32 Mcps at 1 Gcps total.

**Alternatives.** Stable operation and the achieved count rate could follow from short nanowires, parallel division of the flux and the reduced 0.77 Isw bias; nothing in this paper separates these from the readout.

**Standard practice.** A control readout on the same device (P-6).

**Strongest reading.** An architecture that in a single-detector study reduced jitter and bias compression was applied to a 31-channel operating array, which runs stably up to the rates reported.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2–4 (no control); C-001
- **Would settle it:** Measure jitter and usable bias against count rate on the same array with a conventional AC-coupled readout.
- **Summary:** Shown with a control only for single detectors in the cited preprint, not for this array.

### A-04: Stable operating point without readjustment

**Claim (verbatim).** "the detector operating point remains stable under dynamically varying photon flux, without requiring bias-current readjustment as the count rate increases." (Sec. 2.1)

**Internal evidence.** Fig. 2g shows efficiency against steady count rate. No SDE-versus-bias curves at several rates, no baseline measurement and no modulated-flux test are shown. "Suppressing baseline drift" (same paragraph) likewise has no baseline trace.

**Literature.** [39] shows a nearly unchanged upper bias limit for one SNSPD under steady illumination [C-001]; it does not test dynamically varying flux.

**Alternatives.** At 0.77 Isw there is a large margin below switching, which alone could keep a fixed bias usable.

**Standard practice.** Bias scans at several rates, or a burst test.

**Strongest reading.** The array counted up to 4.5 Gcps under steady illumination; no readjustment is reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Fig. 2g
- **Would settle it:** SDE-versus-bias curves of the array at several count rates and a test with stepped or burst illumination.
- **Summary:** No bias scan at different rates and no time-varying flux measurement for this array.

### A-05: Anti-latching robustness

**Claim (verbatim).** "the additional damping branch provides an anti-latching current path, enhancing the robustness of the SNSPD array against transient electromagnetic disturbances." (Sec. 2.1)

**Internal evidence.** No latching-current, disturbance or with/without-branch measurement. That a series RL branch to ground gives an extra current path follows from the circuit; enhanced robustness against electromagnetic transients is untested.

**Literature.** [39] says RL approaches in general enhance resistance to latching [C-001]; no disturbance test is given there.

**Alternatives.** Not applicable: nothing was observed.

**Standard practice.** A latching-current comparison or an injected-transient test.

**Strongest reading.** The branch adds a low-frequency current path.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1
- **Would settle it:** Latching current or injected-transient test with and without the branch.
- **Summary:** No latching or disturbance test is reported.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
