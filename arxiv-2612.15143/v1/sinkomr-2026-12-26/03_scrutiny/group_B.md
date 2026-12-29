# Group B: Vertical Pauli spin blockade

### B-01: vertical PSB initialization and readout

**Claim (verbatim).** "Pauli spin blockade between vertically stacked dots provides vertical single-spin initialization and readout." (Abstract)

**Internal evidence.** Latching and two sensor branches (Fig. 1d,e); four-state histograms (Fig. S10) and ramp-time and field maps (Fig. S9); Rabi contrast 0.850(22) at (1,1) (Fig. S11). No state-preparation-and-measurement fidelity is extracted, which SI 4.2 states.

**Literature.** PSB readout in planar dots is established [32]-[35] (not opened here).

**Alternatives.** Tunnel-rate or charge latching without spin selection is excluded by the parity pattern over four prepared states (Fig. S10) and by the Rabi oscillations.

**Standard practice.** A SPAM number would normally accompany a readout claim; the claim as worded does not need it.

**Strongest reading.** Vertical PSB initializes and reads spin parity with about 0.85 Rabi contrast at (1,1).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e, Figs. S9-S11
- **Summary:** Parity pattern over four states and Rabi oscillations show working vertical readout; no SPAM fidelity is given.

### B-02: parity-mode readout

**Check.** Fig. S10 shows the same sensor signature for the two antiparallel states and another for the two parallel states at (1,1), with one threshold. This is what parity readout predicts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S10
- **Summary:** Four prepared states separate into two parity classes.

### B-03: diabatic mapping

**Claim (verbatim).** "vertical PSB in our device proceeds by initialization and readout that are diabatic with respect to the ST− anticrossing, mapping the singlet S(2,0) of the coupled system onto the |↑↓⟩ state of the isolated spins" (SI 4.1)

**Internal evidence.** No inversion of the blocked population with ramp time or azimuth (Fig. S9b,c) and an exchange below resolution (Figs. S7, S8) are consistent with diabatic passage. That the prepared state is |↑↓⟩ rather than |↓↑⟩ rests on which odd state is lower in energy; no measurement shown tests it separately.

**Alternatives.** A partly mixed initial state would look similar; SI 4.1 notes regions of lower fidelity.

**Strongest reading.** The ramp-time data show no diabatic-to-adiabatic crossover; the mapping onto |↑↓⟩ is a consistent interpretation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9, SI 4.1
- **Would settle it:** a tomographic or Larmor-resolved identification of the initialized state, for example which qubit's π pulse raises or lowers the pair energy.
- **Summary:** Diabatic passage is consistent with the maps; the identity of the initialized state is inferred, not measured.

### B-04: parity readout at higher occupancy

**Claim (verbatim).** "Vertical PSB readout remains parity-selective at all these occupancies (Supplementary Fig. S11)." (Sec. IV)

**Internal evidence.** Fig. S11 shows, at (3,1) and (5,1), one histogram each for the initialized state and a Rabi trace. The four-state test that established parity selectivity (Fig. S10) is shown only at (1,1). Contrast falls from 0.850(22) to 0.536(29) and 0.39(4); SI 4.3 states this, the main text does not; it also reports ramp-time and field checks at (3,1) and (5,1) without showing them. At (1,1) the Fig. S11a distribution is close to single-peaked and its threshold was set by hand (caption).

**Alternatives.** Oscillating contrast shows state-dependent readout of the driven spin but not which two-spin states are blocked.

**Strongest reading.** Readout still distinguishes states during Rabi driving at 3 and 5 holes, with markedly lower contrast.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S10, S11, SI 4.3
- **Would settle it:** four-state histograms at (3,1) and (5,1).
- **Summary:** State-dependent readout persists but parity was tested with four states only at (1,1), and contrast more than halves.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
