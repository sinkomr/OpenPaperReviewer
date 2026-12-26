# Phase 3: Group B, selectivity

### B-01: Selective modification

**Claim (verbatim).** "we demonstrate the possibility to electrically control oxygen vacancy migration on a hand-picked terminal while largely preserving the other two." (Abstract)

**Internal evidence.** While R1 is driven (runs 1–5), it rises 17.0 Ω and pristine R2, R3 fall 1.1 and 1.9 Ω (Fig. 2a–c, read ±0.3 Ω): 7–11 % of the target's change. New fronts appear optically in the driven arm (Fig. 3). Later the picture differs. R1 falls from 517.1 to 506.6 Ω during the ten runs on other terminals, losing 10.5 of 17.0 Ω (62 %). R2 gains 16.5 Ω in runs 6–10 and loses 8.6 Ω (52 %) during runs 11–15.

**Alternatives.** The loss may be spontaneous relaxation (C-06), not an effect of driving another arm. This is the authors' best reply: Sec. 3.1 (p. 6) attributes the decrease in an already-modified arm partly to relaxation, and in Fig. S1d such an arm follows a smooth decay through runs on other arms. But Sec. 3.5 (p. 9) also reports, for the simulation, that the first arm's profile is "significantly smoothed" while another arm is pulsed. In either case the earlier state is not kept over the sequence. No run separates the two, for example by waiting the same time without current (P-3).

**Standard practice.** One device sequence; polarity, order of terminals and timing are not varied (P-9, P-10).

**Strongest reading.** A chosen arm can be modified with small immediate change in unmodified arms. Modifications already written to other arms are not preserved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a–d; Fig. S1d
- **Would settle it:** The same three-terminal sequence with time stamps, plus an equal-time wait without current.
- **Summary:** Pristine neighbours change little, but already-modified terminals lose 52–62 % of their induced change while others are driven.

### B-02: Confinement

**Claim (verbatim).** "allowing modifications to be confined to a single terminal without significantly affecting other regions." (Sec. 4, p. 10)

**Internal evidence.** The same statement is made in Sec. 3.1 ("only its resistance changes significantly"). At run 6 (R2 driven) R1 falls 4.5 Ω; at run 11 (R3 driven) R2 falls 4.3 Ω. These exceed the target's own increments in runs 7–10 (1.2–2.8 Ω) and equal or exceed those in runs 12–15 (1.0–4.4 Ω). Fig. 3j,o and the simulation (Fig. 6g) also show the earlier front fading while another arm is driven; the paper says so for the simulation (Sec. 3.5, p. 9). The conclusion's "without significantly affecting other regions" does not carry that limitation.

**Literature.** Targeted modification without affecting neighbouring terminals was shown in Nb Y-junctions [C-012]. The paper itself (Sec. 3.2) reports negligible relaxation in Nb, so that result does not transfer to YBCO.

**Strongest reading.** The first modification of an arm leaves unmodified arms nearly unchanged. It does not follow that earlier modifications survive.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a–d; Sec. 3.1
- **Would settle it:** Repeat with each modified arm monitored versus time with and without current in another arm.
- **Summary:** In the sequence shown, other arms change by up to 4.5 Ω in one run, more than most later target increments.

### B-03: Replenishment

**Claim (verbatim).** "this decrease is attributed to oxygen replenishment as oxygen atoms migrate away from terminal i toward the central node." (Sec. 3.1, pp. 5–6)

**Internal evidence.** Pristine arms drop 1–2 Ω, mostly in the first run. Fig. 3 shows no oxygen gain in the neighbours.

**Alternatives.** Homogenisation of as-grown disorder by mild heating lowers resistance before migration sets in [C-011], and Fig. S1d shows R3 drifting down during runs on other arms. Neither is excluded.

**Strongest reading.** Neighbour resistance falls slightly; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c
- **Would settle it:** A spatial probe of the neighbouring arm near the node, or a heating-only control.
- **Summary:** A 0.2–0.3 % drop with no image or control that singles out replenishment.

### B-04: What Fig. 2 plots

**Claim (verbatim).** "presenting the final resistance measured when the stop criterion is met after each of five EM runs applied successively to each terminal" (Sec. 3.1, p. 4)

**Internal evidence.** Runs stop at a 5 % rise of Rmin, a pairwise resistance. Run 1 raises R1 from 500.1 to 508.4 Ω, 1.7 %, while R2 falls about 0.8 Ω: R12 rises about 7.5 Ω of 1054 Ω, 0.7 %. A 5 % rise would be about 50 Ω. In Fig. S1d the 5 % runs peak at 4.5–6 % in the single arm and relax to near 1.6 % before the next run.

**Alternatives.** Fig. 2 may show relaxed values read after an unstated delay, which fits Fig. S1d. A different definition of the cutoff would also explain it; none is given.

**Strongest reading.** Fig. 2 shows resistances some time after each stop, not at the stop. Selectivity in kind is unaffected; step sizes depend on the delay.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 1d; Fig. S1d
- **Would settle it:** Time stamps of each plotted value and the Rmin trace of one Fig. 2 run.
- **Summary:** The plotted steps are far smaller than a 5 % stop criterion implies; values must be taken after some relaxation.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
