# Group C: Cryostat comparison and the η parameter

Passages re-read: §3.2.4 (p. 7–8), Eq. 1 and its definitions (p. 8), Fig. 4a–d (cropped at 300 dpi and enlarged), Methods p. 4, Introduction p. 2.

Readings used in this group (Phase 0, §3; current step 1 mA, so ± 1 mA on any switching or retrapping current):

| Panel | System, T | Switch S→N | Return N→S | Resistive branch slope |
|---|---|---|---|---|
| Fig. 4a (= Fig. 1b), Mo | CCR, 4.5 K | +12.1 / −12.2 mA | ≈ ±2 mA | ≈ 7.2 Ω (≈ Rn) |
| Fig. 4b, Mo | 14 T system, 4.5 K | leaves V = 0 at ≈ ±3.5 mA, on the branch by ≈ ±5 mA | ≈ ±3.5 mA | ≈ 2.8 Ω (≈ 37% of Rn) |
| Fig. 4c, NbN | CCR, 10 K | ≈ +12 / −12 mA | ≈ ±1 mA | ≈ 65 Ω |
| Fig. 4d, NbN | 14 T system, 12 K | continuous rise near ±2.5–3 mA, no jump; forward sweep only, range ±4 mA | — | — |

### C-01: Definition of the SDE

**Check.** The definition, critical currents that depend on current direction (Ic+ ≠ Ic−), agrees with the cited review [3] (C-001: "a SDE occurs when Ic+ ≠ Ic−"), which defines the efficiency from the two critical currents (its Eq. 7). Ando et al. [13] (C-007) was confirmed as a record only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard definition, as in the cited review [3].

### C-02: Mo in the 14 T system: hysteresis persists, asymmetry suppressed

**Claim (verbatim).** "for the same film measured in the 14 T cryogenic system, the hysteretic I-V behavior persists, but the pronounced current-direction asymmetry is largely suppressed, resulting in a nearly symmetric I-V response" (§3.2.4, p. 8)

**Internal evidence.** In Fig. 4b forward and backward traces almost coincide: switching and return differ by ≲ 1 mA (one step), against ≈ 10 mA in the CCR. So what is "largely suppressed" is the switching–retrapping hysteresis; the polarity symmetry was already present in the CCR (B-02). "The hysteretic I-V behavior persists" is true only marginally: a sub-step offset remains at the transitions. Two further changes are visible and not mentioned: the switching current falls from ≈ 12 mA to ≈ 3.5–5 mA at the same nominal 4.5 K, and the resistive branch has ≈ 2.8 Ω instead of ≈ 7.2 Ω, staying at that value up to 20 mA.

**Literature.** C-001 for the meaning of the terms.

**Alternatives.** See C-03 and D-07: a lower switching current alone shrinks hysteresis.

**Standard practice.** Same-sample R(T) and Ic(T) in both systems (P-31).

**Strongest reading.** In the 14 T system the Mo I–V loses almost all its hysteresis, and its switching current and resistive-branch resistance are both about 2.5–3 times lower than in the CCR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4b, p. 7–8
- **Would settle it:** R(T) and Isw(T) of the same mount in both cryostats.
- **Summary:** What collapses in the 14 T system is the hysteresis, together with a ≈3× lower switching current and resistive branch; polarity was symmetric already.

### C-03: More symmetric response in the 14 T system with improved thermalization (abstract)

**Claim (verbatim).** "In contrast, the same thin film exhibits a substantially more symmetric response in a 14T cryogenic system with improved sample thermalization." (Abstract, p. 1)

**Internal evidence.** The observational core holds: the forward and backward traces in Fig. 4b coincide, unlike those in Fig. 4a. But "symmetric" here can only mean forward/backward (hysteresis), since the CCR loop already had |Ic+| = |Ic−| (B-02). "Improved sample thermalization" is not measured anywhere in the paper; it is inferred from the cryostat design (Fig. 5 schematic) and a room-temperature simulation (E-03). The 14 T curve also differs in ways better cooling cannot produce. In the superconducting state R = 0, so a better-cooled film at the same bath temperature should switch at the same or a higher current, not at ≈ 3.5–5 mA instead of ≈ 12 mA. From the CCR data, Isw ≈ 17 mA at 4 K (Fig. 1c, 0 T) and ≈ 12 mA at 4.5 K (Fig. 1b), so dIsw/dT ≈ −10 ± 3 mA/K. Extrapolating linearly, Isw ≈ 4 mA corresponds to T ≈ 5.1–5.6 K (calculation, assuming the same sample state and an Isw(T) roughly linear above 4.5 K; consistent with Isw → 0 near Tc ≈ 5.8 K). The 14 T run therefore looks like the CCR film measured ≈ 0.6–1 K warmer, or a film whose state has changed: the resistive branch is ≈ 2.8 Ω rather than Rn ≈ 7.2 Ω.

**Literature.** C-002 records that low retrapping currents are commonly attributed to self-heating; it says nothing about switching currents falling with better cooling.

**Alternatives.** (i) Thermometer offset between cryostats. (ii) Ageing or damage of the film or contacts between runs (order and interval not stated). (iii) Different contact geometry after remounting (the paper says "the same four-probe configuration" but not the same contacts). (iv) Residual field of the 14 T magnet: Fig. 1c shows 0.5 T lowers Isw by only ≈ 25%, so a remanent field cannot account for a factor ≈ 3. Nothing in the paper excludes (i)–(iii).

**Standard practice.** P-5, P-30, P-31: show that both systems reproduce the same Tc and Isw on the same mount, or vary cooling within one system.

**Strongest reading.** The same film, measured in a second cryostat at a nominal 4.5 K, shows an almost non-hysteretic I–V with a ≈ 3× lower switching current.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** C-02, D-07
- **Basis:** paper: Fig. 4a, 4b, p. 7; Fig. 1b, 1c, p. 4
- **Would settle it:** Tc and Isw(T) of the same mount measured in both cryostats, establishing a common temperature scale.
- **Summary:** Traces coincide in the 14 T system, but improved thermalization is inferred, and the ≈3× lower switching current points to other differences.

### C-04: η quantifies the diode-like shift

**Claim (verbatim).** "For quantitative analysis the diode-like shift in the I-V characteristic is quantified by the parameter (η) calculated using equation.1 given below." (§3.2.4, p. 8)

**Internal evidence.** Eq. 1 is η = (|IC+| − |IC−|)/(|IC+| + |IC−|), with "IC- is the switching current corresponding to the transition from the normal state to the superconducting state and IC+ is the switching current corresponding to the transition from the superconducting state to the normal state during a negative to positive current sweep" (p. 8). Whichever sweep IC− is taken from (≈ −2 mA in the forward sweep, ≈ +2 mA in the backward one), a normal-to-superconducting transition is the retrapping current Ir. So Eq. 1 is (Isw − Ir)/(Isw + Ir), a normalised hysteresis width, non-zero for any hysteretic loop however reciprocal. Recomputed: CCR (12 − 2)/(12 + 2) = 0.71, the paper's value. The reciprocity measure the paper itself defines (p. 2) and [3] uses, (Ic+ − |Ic−|)/(Ic+ + |Ic−|) with both currents superconducting-to-normal, is (12.1 − 12.2)/24.3 = 0.00 ± 0.06 (B-02).

**Literature.** C-001, Eq. 7, defines η from jc+ and |jc−|; return currents are a separate quantity. C-002 likewise uses Ic± and sets Ir± aside.

**Alternatives.** None: the issue is the definition, as printed.

**Standard practice.** P-24, P-25.

**Strongest reading.** Eq. 1 is a well-defined measure of switching–retrapping hysteresis for one sweep direction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. 1 and definitions, p. 8; Fig. 1b, p. 4; C-001
- **Would settle it:** η recomputed with both critical currents measured from the superconducting state.
- **Summary:** Eq. 1 compares a switching with a retrapping current, so it measures hysteresis; the diode efficiency of the same data is 0.00 ± 0.06.

Severity note: not headline itself, but the headline claims B-02, F-05 and the reading of C-05/C-09 as diode measures rest on it; by the rubric's test it is Critical.

### C-05: Mo η falls from 0.71 to 0.16

**Claim (verbatim).** "For the 128 nm thick Mo film η decreases from 0.71 in the CCR to 0.16 in the 14 T cryogenic system." (§3.2.4, p. 8)

**Internal evidence.** As a number defined by Eq. 1, it reproduces: (12 − 2)/(12 + 2) = 0.714 in the CCR; in the 14 T system, Isw ≈ 3.5–5 mA and Ir ≈ 3.5 mA give 0–0.18, which includes 0.16. No uncertainty is given (P-3, P-4); with ± 1 mA on each current the CCR value lies between ≈ 0.57 and ≈ 0.86 and the 14 T value between 0 and ≈ 0.25. The decrease is far larger than this, so the claim does not depend on the missing precision. What η means is judged under C-04.

**Literature.** Not applicable.

**Alternatives.** Not applicable to the arithmetic.

**Standard practice.** P-3, P-4, P-11.

**Strongest reading.** As written: Eq. 1's η falls from ≈ 0.7 to ≈ 0.1–0.2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b, Eq. 1, p. 7–8
- **Summary:** The η values follow from Eq. 1 and the plotted switching and retrapping currents; uncertainty is missing but much smaller than the change.

### C-06: 77.5% and 4.4-fold reduction

**Check.** (0.71 − 0.16)/0.71 = 0.775 and 0.71/0.16 = 4.44: both reproduce from C-05 (P-17). The NbN half of the original sentence is judged under C-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The percentages follow arithmetically from the stated η values.

### C-07: NbN in the CCR shows pronounced polarity asymmetry

**Claim (verbatim).** "I-V characteristics of a 100 nm thick NbN thin film at T =10 K measured in the CCR, exhibiting a pronounced polarity asymmetry between the forward and reverse current branches." (Fig. 4 caption, p. 7)

**Internal evidence.** Fig. 4c: the forward sweep switches at ≈ +12 mA and the backward sweep at ≈ −12 mA; retrapping ≈ ±1 mA on both. The loop is reciprocal, like the Mo loop (B-02). The text's "hysteretic and nonreciprocal" (p. 8) is right for hysteresis, not for nonreciprocity. Eq. 1 gives (12 − 1)/(12 + 1) = 0.85 (paper: 0.84), again a hysteresis measure (C-04).

**Literature.** C-001.

**Alternatives.** None needed.

**Standard practice.** P-24, P-25.

**Strongest reading.** NbN in the CCR shows a large, reciprocal switching–retrapping hysteresis.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, p. 7
- **Would settle it:** Ic+ and |Ic−| for NbN from repeated sweeps.
- **Summary:** NbN switches at ≈ +12 and ≈ −12 mA in the CCR; the loop is hysteretic but not polarity-asymmetric.

### C-08: NbN in the 14 T system at 12 K: no hysteresis or asymmetry

**Claim (verbatim).** "When the same NbN thin film is measured in the 14 T cryogenic system at T = 12 K, the current-direction asymmetry is strongly suppressed, and the response becomes nearly symmetric for positive and negative current sweeps, with no appreciable hysteresis or current-direction asymmetry" (§3.2.4, p. 8)

**Internal evidence.** Fig. 4d shows one forward trace from −4 to +4 mA: a smooth, odd-symmetric curve with no jump. That supports "symmetric" and suggests a non-hysteretic, continuous transition, but no backward trace is plotted, so the absence of hysteresis is not shown (P-10). The comparison partner, Fig. 4c, is at 10 K and ±20 mA; this one is at 12 K and ±4 mA. The NbN Tc is not reported, so how close 12 K is to Tc, and how much of the change is due to temperature, cannot be judged. The maximum dissipation also differs: ≈ 1.3 V × 20 mA ≈ 26 mW in Fig. 4c against ≈ 0.06 V × 4 mA ≈ 0.24 mW in Fig. 4d (calculation from the plotted endpoints).

**Literature.** None needed.

**Alternatives.** Temperature alone: a lower critical current at 12 K (≈ 3 mA here versus ≈ 12 mA at 10 K) means less heat after switching, and so less hysteresis, in any cryostat. Nothing in the paper separates this from the cryostat change.

**Standard practice.** Same temperature and same sweep range in both systems (P-5, P-31).

**Strongest reading.** At 12 K in the 14 T system the NbN forward I–V is continuous and odd-symmetric, over a five-times smaller current range than in the CCR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, 4d, p. 7–8
- **Would settle it:** NbN loops in both systems at the same temperature and current range, with both sweep directions.
- **Summary:** Forward trace is smooth and symmetric, but no backward trace is shown and the comparison changes temperature and current range too.

### C-09: NbN η falls from 0.84 to zero

**Claim (verbatim).** "The deduced η for NbN thin film decreases from 0.84 in the CCR to zero in the 14 T cryogenic system." (§3.2.4, p. 8; with "the diode-like response vanishes entirely in NbN thin film", same page)

**Internal evidence.** CCR: Eq. 1 gives 0.85 from Fig. 4c. 14 T: with no jump in the forward trace, Eq. 1's switching and retrapping points coincide, so η ≈ 0; how IC± were picked on a continuous curve is not stated (P-9). The two values belong to different temperatures (10 vs 12 K) and current ranges (±20 vs ±4 mA), so their difference cannot be assigned to the cryostat (C-08). "Diode-like response" means the Eq. 1 hysteresis measure (C-04).

**Literature.** Not applicable.

**Alternatives.** As C-08.

**Standard practice.** P-4, P-9, P-31.

**Strongest reading.** Eq. 1's η is ≈ 0.85 for NbN at 10 K in the CCR and ≈ 0 at 12 K in the 14 T system.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** C-04, C-08
- **Basis:** paper: Fig. 4c, 4d, p. 7–8
- **Would settle it:** the same comparison at a common temperature and current range.
- **Summary:** The values reproduce, but the drop comes with a 2 K temperature change and a five-fold smaller sweep, so it cannot be put on the cryostat.

### C-10: NbN measured under identical electrical conditions

**Claim (verbatim).** "NbN thin-film samples were also measured in both systems under identical electrical conditions to compare the two measurement environments." (§2, p. 4)

**Internal evidence.** The NbN data shown differ in temperature (10 K, Fig. 4c; 12 K, Fig. 4d), in current range (±20 mA vs ±4 mA) and in sweep directions shown (loop vs forward only). The maximum Joule power differs by a factor ≈ 100 (26 mW vs 0.24 mW, C-08). These are the conditions that matter for an electrothermal comparison.

**Literature.** Not applicable.

**Alternatives.** Data taken under identical conditions exist but are not the ones shown; the paper does not say so.

**Standard practice.** P-2, P-8.

**Strongest reading.** The same instruments and probe arrangement were used in both systems.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, 4d and caption, p. 7
- **Would settle it:** NbN I–V loops at the same temperature and current range in both systems.
- **Summary:** The NbN data shown differ in temperature, current range and dissipated power (≈100×) between the two systems.

### C-11: Similar behaviour in NbN reference films (abstract)

**Claim (verbatim).** "together with similar behavior observed in NbN reference films" (Abstract, p. 1)

**Internal evidence.** One NbN film (100 nm) is shown. Like the Mo film, it has a large, reciprocal switching–retrapping hysteresis in the CCR (Fig. 4c) and a continuous, non-hysteretic forward I–V in the 14 T system (Fig. 4d). So the behaviour is similar in kind. But the NbN comparison is made at different temperatures and current ranges (C-08, C-10), and "films" is plural while one film is shown (P-16, P-20).

**Literature.** None.

**Alternatives.** As C-08: the NbN change can be produced by the 2 K temperature difference alone.

**Standard practice.** P-16, P-20, P-31.

**Strongest reading.** One NbN film shows hysteresis in the CCR at 10 K that is absent in the 14 T system at 12 K, as the Mo film's hysteresis is absent in the 14 T system.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** C-07, C-08, C-10
- **Basis:** paper: Fig. 4c, 4d, p. 7
- **Would settle it:** NbN data in both systems at one temperature and current range, for more than one film.
- **Summary:** One NbN film shows a similar loss of hysteresis, but with temperature and sweep range changed as well; "films" is plural for one sample.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04, C-07, C-08
- Registry changes made in this phase: C-06 split; its NbN half is judged under C-09 (registry updated).
