# Group E

### E-01: Hall-driven charge pileup

**Claim (verbatim).** "Away from integer filling, the Hall current piles charge against the boundary and produces a broader, dissipative peak." (Abstract)

**Internal evidence.** FEA at ν=0.5 with bulk parameters and σxy = 0.5e²/h gives a 250 nm Im peak and finite Re (Fig. 6h), against about 300 nm seen (Fig. 4). Charge maps show the pile-up (Fig. 6f). No run with σxy = 0 is shown, so the share of the peak due to the Hall term is not demonstrated. The inputs c_q = 0.70 µF/cm², σxx = 0.75 µS come from the inversion questioned in B-01. The simulated Re has a broad maximum inside the edge; the measured Re in Fig. 4b is mostly a step.

**Literature.** Hall-driven edge charging in bounded 2D systems is classical (Refs. 57, 58, not opened).

**Alternatives.** Density accumulation at the edge of a gated flake from fringing fields (the paper’s Ref. 56) gives a local filling, hence σxx and c_q, that differ near the edge; so does edge disorder. Neither is simulated or measured (P-4, P-5).

**Standard practice.** A σxy = 0 simulation with all else fixed, and a data–model overlay, are the minimum.

**Strongest reading.** A uniform sheet with these parameters and Hall conductivity produces a broad dissipative edge enhancement similar to the data: the mechanism is sufficient, not shown to be the cause.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 6e–h, S9
- **Would settle it:** Show FEA with σxy = 0 and with an electrostatic edge density profile, overlaid on measured line cuts.
- **Summary:** Simulation shows sufficiency; no Hall-off run or test of edge density accumulation.

### E-02: double peak

**Claim (verbatim).** "the double-peak feature at 𝜈 slightly above an integer in Fig. 4 emerges naturally when both the compressible edge strip and the bulk parameters are retained" (III, p. 11)

**Internal evidence.** S9.3 and Fig. S10d–f: the double peak is obtained only after inserting an 80 nm insulating interval between bulk and strip, which the SM describes as "phenomenologically" modelled; strip parameters also change (c_q 100 against 5 µF/cm² in Fig. 6d). Strip plus bulk alone is not shown to give it.

**Literature.** No outside source needed.

**Alternatives.** The 80 nm width is a chosen parameter that places the second peak (about 150 nm inside).

**Standard practice.** Main text and SM should state the same model (P-2).

**Authors’ best reply.** An incompressible strip between edge and bulk is what the band diagram of Fig. S10d implies, and S9.3 states openly that it is modelled phenomenologically. This answers the charge of inconsistency; it does not make the width derived.

**Strongest reading.** A model with a compressible bulk, a chosen 80 nm insulating interval (physically motivated, S9.3) and an edge strip produces a double peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III, p. 11; S9.3; Fig. S10
- **Would settle it:** State the interval in the main text and derive its width from electrostatics, or show the two-component model alone.
- **Summary:** Double peak is reproduced only with a hand-set insulating interval, which the main text should state.

### E-03: quantitative account

**Claim (verbatim).** "FEA simulations built on the density response theory account quantitatively for most key features of our experiment." (III, p. 11)

**Internal evidence.** Widths compare: 100 vs 90 nm, 250 vs about 300 nm. Profiles are never overlaid on data; amplitudes are normalized within the simulation and not compared. The edge FEA uses a static 10 nm gap with no tapping demodulation (S9), unlike the measurement and the bulk FEA (S3.3); tapping amplitudes of the data are 3.5 or 10 nm. Parameters for the edge strip are chosen.

**Literature.** No outside source needed.

**Alternatives.** With chosen strip width, c_q, σ and interval, matching widths constrains little beyond tip geometry.

**Standard practice.** Common axes, demodulated signal, stated free parameters (P-14).

**Strongest reading.** The simulations reproduce the presence, sign of Re and approximate widths of the edge features.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, S9, S3.3
- **Would settle it:** Overlay demodulated FEA on measured line cuts with fixed calibration and a parameter table marked fitted or chosen.
- **Summary:** Agreement is in shape and width, not a quantitative comparison of signals.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
