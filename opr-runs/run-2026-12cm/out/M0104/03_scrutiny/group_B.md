# Group B: SIMS method and room-temperature exposure

### B-01: Depth-scale calibration

**Check.** Fig. S1 gives AlScN between about 135 and 1580 s; for 300 nm that is 0.21 nm/s. The average rate does not separately calibrate the oxidized surface layer, so depths of a few nanometres carry an unstated systematic uncertainty (P-23).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2; Fig. S1
- **Summary:** A per-film average sputter rate is stated and illustrated.

### B-02: Capped film as baseline

**Claim (verbatim).** "This profile served as a baseline for the oxygen signal originating from oxygen incorporated during growth and the measurement background." (Sec. 2.2; Fig. S7)

**Internal evidence.** Fig. S7 shows a flat capped-film signal near 2.4e3 and an exposed-film signal falling from 2e5 to that level over the whole film. The reference does subtract growth oxygen and constant chamber background. It does not contain an intense surface oxygen source, so it cannot show what such a source does to later data: ion knock-on mixing, redeposition of sputtered oxide, sampling of regions etched at different rates, or roughness. The MOCVD film, taken by the authors as showing little penetration, also has a tail of about 1e3 counts/cm² at 10 nm that does not change from 373 to 773 K (Fig. 3a), comparable with the 31% sputtered film at 373 K (2e3).

**Literature.** No source was opened that quantifies these effects on this instrument.

**Alternatives.** Profiling artefacts, listed above. The growth of the PVD tail with temperature (Fig. 3b) and time (Fig. S8b) argues that not all of it is artefact.

**Standard practice.** A control with a known surface oxide and no in-diffusion, for example a freshly oxidized single crystal, or a re-capped exposed film; crater-edge gating (P-6, P-21).

**Strongest reading.** The baseline removes growth oxygen and constant background. The paper already cautions about roughness, depth resolution and ion yields (Sec. 3.2.1), and the MOCVD tail, measured the same way, stays fixed while the sputtered tail grows (Figs. 3a, 3b), so the gap leaves the qualitative conclusions standing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2; Fig. S7; Fig. 3a
- **Would settle it:** Profile a film with a thick surface oxide and no expected penetration with identical settings, and compare its tail.
- **Summary:** The capped reference has no surface oxide, so cannot show profiling artefacts from one.

### B-03: MOCVD d0 over months

**Claim (verbatim).** "The film deposited by metal organic chemical vapor exhibits little change in characteristic penetration depth over several months" (Abstract; Fig. 2a)

**Internal evidence.** Fig. 2a: d0 ≈ 3.1, 3.25 and 3.35 nm (read ±0.2 nm). √t scaling from 1 h to 2 months would be a factor near 38.

**Literature.** No source needed.

**Alternatives.** A depth resolution of a few nanometres would also pin d0; the PVD films measured alike do change, which argues against this as the whole explanation.

**Standard practice.** One film and one profile per time; no uncertainty (P-3, P-19).

**Strongest reading.** For this film, d0 changes by under 10% over two months.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. S6a
- **Summary:** d0 moves from about 3.1 to 3.35 nm between 1 h and 2 months.

### B-04: Self-limiting oxide

**Claim (verbatim).** "This behavior is consistent with the formation of a surface oxide layer that limits oxygen transport into the underlying Al1-xScxN, resulting in apparently self-limiting oxidation at room temperature." (Sec. 3.2.1)

**Internal evidence.** The unchanged profile is what a passivating layer predicts, and the wording is 'consistent with'.

**Literature.** The cited ScN study reports passivation only for its highly ordered films, not its polycrystalline ones [C-005, abstract].

**Alternatives.** Depth-resolution floor (P-20); the measurement cannot separate a 3 nm oxide from a narrower one broadened by profiling.

**Standard practice.** Oxide thickness by XPS or TEM would be a direct test.

**Strongest reading.** Consistent with self-limiting oxidation at the resolution of the method.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-005
- **Summary:** Offered as consistency with a passivating oxide, which the data allow.

### B-05: PVD 31% d0 grows with time

**Check.** Read from Fig. 2b: 2.2 (1 h), 2.8 (1 month), 4.8 nm (2 months), ±0.2 nm. One profile per time. Note that at 1 h and 1 month this film's d0 is below the MOCVD film's (3.1–3.25 nm).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** d0 goes 2.2, 2.8, 4.8 nm.

### B-06: Higher-Sc films reach deeper

**Check.** Fig. 2: at 1 month 5.4 nm (38%) vs 2.8 nm (31%); at 2 months 9.0 (38%) and 5.8 nm (39% Pt) vs 4.8 nm. The paper states that composition and microstructure are not separated; the films also differ in thickness (200, 300, 80 nm).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–d
- **Summary:** At 1–2 months d0 is about 5–9 nm against 2.8–4.8 nm.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
