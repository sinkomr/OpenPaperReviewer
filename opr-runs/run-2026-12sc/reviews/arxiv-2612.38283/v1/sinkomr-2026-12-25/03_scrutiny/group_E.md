# Phase 3: Group E, Multilayer circuits

### E-01: clearing extends to a five-superconducting-layer device

**Claim (verbatim).** "Importantly, we extend this demonstration to a fully integrated five-superconducting-layer superconducting circuit, showing that flux can be actively relocated despite the complex pinning landscape of an operating device." (Summary, p. 17; Fig. 7)

**Internal evidence.** Fig. 7b shows vortices near the SQUID and lines before 2.5 mA pulses at 9.2 K and a shifted population after. The image pair is one trial. The 2.5 mA used at 9.2 K is well below the ~6-7 mA that Fig. 5 requires at that temperature on Sample B; Sample C's film and pulses (50 ms against 5 ms in Fig. S2) differ and this is not discussed.

**Literature.** Not applicable.

**Alternatives.** Thermal redistribution on rewarming to 9.2 K without current is not excluded by a zero-current control (P-6).

**Standard practice.** A zero-current control and a repeat; optional for the existence of relocation in the run shown.

**Strongest reading.** Flux was relocated in the run shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** One before/after pair on Sample C shows vortices moved away from the SQUID region.

### E-02: margins recover in a representative run

**Claim (verbatim).** "A representative application of the paired-sweep protocol demonstrates substantial recovery of the circuit operating margins, Figure 8(c), consistent with redistribution of trapped flux away from sensitive circuit regions." (Results, p. 14; Fig. 8c)

**Internal evidence.** Fig. 8c matches series 1 of Fig. S18: after the paired sweep, I_main widens from 2.2-2.6 to 1.6-2.7 mA, I_out from 4.8-5.0 to 3.8-5.25 mA and input amplitude from 1.9-5 to 0.1-5 V. In series 2 of Fig. S18 the same three pairs leave I_main at 0.65-0.92 mA, although I_out and amplitude widen. In series 4 (after a reversed first pair) I_main ends at 1.55-2.25 mA. Calling one run representative is not borne out for I_main.

**Literature.** Flux trapping narrowing SFQ margins is established [C-011].

**Alternatives.** The low window of series 2 lies within the lower of the two shielded states (Fig. S19), but it is not the broad window the paper reports as recovered. Run-to-run scatter between the two I_main states seen even with shields (Fig. S19) may account for part of the change.

**Standard practice.** Many cooldowns with and without the sweep, all shown (P-27).

**Strongest reading.** In the run shown all three margins widen towards the shielded values; across the series, I_out and amplitude widen more consistently than I_main.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 8c, S18, S19
- **Would settle it:** Margins for every unshielded cooldown, before and after the sweep, with the number of runs.
- **Summary:** The run shown is series 1 of Fig. S18; in series 2 the same full sweep left I_main in a narrow low window.

### E-03: repeatable and deterministic restoration

**Claim (verbatim).** "We are able to perform a repeatable and deterministic restoration of circuit operation bias margins starting from the initial heavily suppressed by trapped flux state." (Introduction, p. 5; restated p. 17)

**Internal evidence.** Fig. S18 is the only set of repeats. After the full sweep (Ch1+Ch2, Ch2+Ch3, Ch3+Ch4), series 1 ends with I_main 1.6-2.7 mA and series 2 with 0.65-0.92 mA; before states were alike (about 2.2-2.7 mA). Series 3 lost all operation after two pairs and recovered after the third. The conclusion's 'deterministically and predictively achieve the full circuit functionality with wide margins' is contradicted by series 2 for I_main. The narrower statement that stands: I_out and input-amplitude margins widened in every series that completed the sweep.

**Literature.** Not applicable.

**Alternatives.** The low window may be a second flux-independent operating mode; the paper does not show this, and it would still not be a restoration.

**Standard practice.** A stated success rate over many cycles (P-27).

**Strongest reading.** Pulses repeatably widen I_out and input-amplitude margins in the series shown; I_main is restored in some runs only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S18, series 1, 2, 4
- **Would settle it:** A series of, say, twenty identical cool-and-sweep cycles with all margins reported.
- **Summary:** Identical drive sequences gave I_main windows of 1.6-2.7 and 0.65-0.92 mA; only I_out and amplitude recover consistently.

### E-04: restoring margins of digital electronics without shielding

**Claim (verbatim).** "We demonstrate this approach in complex multilayer circuits, restoring the operating margins of superconducting digital electronics even without magnetic shielding." (Abstract, p. 1)

**Internal evidence.** One circuit (Sample D: a dc/SFQ converter, latch, JTL, toggle flip-flop and output stage) is tested unshielded. Margins widen in series 1 and, after all pairs, in series 3; series 2 keeps a narrow low I_main window (Fig. S18).

**Literature.** Narayana et al. predicted unshielded Earth-field operation from moat design alone [C-010].

**Alternatives.** As E-02.

**Standard practice.** Repeats and more than one circuit (P-20).

**Strongest reading.** In some unshielded runs of one SFQ test circuit, pulsing widened the margins to near the shielded ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 8c, S18, S19
- **Would settle it:** Success statistics over cooldowns and a second circuit.
- **Summary:** Restoration is shown in some runs of one small test circuit, not reliably.

### E-05: controlled poisoning and clearing confirm the sweeping mechanism

**Claim (verbatim).** "This controlled flux poisoning and flux clearing of the circuit confirms the sweeping mechanism, which can either suppress or restore the full margins depending on where the magnetic flux is swept." (Supplement S5.1, p. 50)

**Internal evidence.** Fig. S18 shows that pulses change margins, sometimes removing operation altogether, which shows an effect of the pulses on the circuit. Where the flux went is not observed, and the outcome is not reproduced between series.

**Literature.** Not applicable.

**Alternatives.** Vortices moved in superconducting Nb layers at 8.8 K, flux induced by the pulses, or scatter between cooldowns would also change margins.

**Standard practice.** Imaging of this circuit, or a reproducible map from drive lines to margins (P-8).

**Strongest reading.** Current pulses on the drive lines change the circuit's margins.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S18
- **Would settle it:** Scanning SQUID images of Sample D before and after each pair.
- **Summary:** No flux was imaged in the circuit and the same sequences gave different outcomes.

### E-06: shielded reference is a repeatable flux-free state

**Claim (verbatim).** "The test circuit is small enough to achieve a repeatable flux-free state (Figure S19)." (Supplement S5.2, p. 50)

**Internal evidence.** Fig. S19 shows I_main near 0.55-1.0 mA in eight resets and 1.5-2.8 mA in four. The same section says shielding and reset 'do not uniquely establish the higher-current operating state' and attributes it possibly to trapped flux at defects. The reference of Fig. 8c (1.5-2.8 mA) is the minority state, and the low window of series 2 in Fig. S18 is the majority shielded state.

**Literature.** Not applicable.

**Alternatives.** Trapped flux at chip defects (as the authors suggest) or two electrical operating modes.

**Standard practice.** A stable reference, or comparison against the full shielded distribution (P-27).

**Strongest reading.** Shielded resets give two I_main states; I_out and amplitude margins are repeatable.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S19; Fig. 8c
- **Would settle it:** The same reset series on the defect-free chip mentioned, with data shown.
- **Summary:** Twelve shielded resets split 8 to 4 between two I_main windows.

### E-07: pulses operate with Nb normal and NbN superconducting

**Claim (verbatim).** "The application of the pulse sequence is designed to bring the circuit over the Tc of Nb but to keep it below the Tc of the bottom NbN layer." (Results, p. 13)

**Internal evidence.** The same paragraph says the device was warmed to 8.8 K, 'immediately below the Nb transition (~8.9 K)', chosen so that the Nb layers do not become normal. No temperature during the pulses is measured and no heating estimate is given. Table S2 lists a patterned NbN inductor layer (MN1) with Tc ~11 K that stays superconducting below 11 K in any case. The drive current, 0.75 mA per line, is far below what the paper's own map and model require to move NbN vortices near 9 K (about 6-7 mA in Fig. 5; Fig. 2g,h).

**Literature.** Not applicable.

**Alternatives.** The pulses may act on vortices in superconducting Nb just below its Tc, where pinning is weak; that is not the described regime.

**Standard practice.** Thermometry during the pulse and a force estimate for Sample D (P-25, P-26).

**Strongest reading.** Pulses at a nominal 8.8 K changed the margins; which layer's vortices moved is not known.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 13; Table S2; Figs. 2h, 5
- **Would settle it:** Measured temperature during the pulses, and the same test above 11 K.
- **Summary:** The stated pulse temperature, 8.8 K, is below Nb Tc and below the 11 K of the second NbN layer; no heating is shown.

### E-08: circuit results verify the central premise

**Claim (verbatim).** "The fact that the clearing protocol remains effective in this environment indicates that separating flux management into a higher-Tc NbN layer can largely decouple vortex transport from the complexity of an active circuit." (Discussion, p. 16)

**Internal evidence.** Sample C (Fig. 7) shows relocation in a stack with NbN at the bottom, without a device lacking that layer or a zero-current control. Sample D (Fig. 8) is judged only by margins, is not imaged, was pulsed at a nominal 8.8 K with Nb and MN1 superconducting (E-07), and did not restore reliably (E-03).

**Literature.** Not applicable.

**Alternatives.** Sweeping of vortices in the Nb layers near their Tc could give relocation without any role for NbN; the authors' earlier all-Nb work reports sweeping vortices by pulsed lines [C-006].

**Standard practice.** A matched single-Tc circuit, or pulses above the circuit layers' Tc with thermometry (P-6, P-8).

**Strongest reading.** In one trial on Sample C, pulsed at 9.2 K with the Nb layers nominally normal, flux was relocated under a multilayer stack. The SFQ circuit adds no support for decoupling.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-07
- **Basis:** paper: Figs. 7, 8, S18; p. 13; Table S2
- **Would settle it:** The same circuit with and without the NbN layer, pulsed at measured temperatures above all circuit-layer transitions.
- **Summary:** One multilayer device shows relocation above Nb Tc; the SFQ test was run below Nb and MN1 transitions and shows no decoupling.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
