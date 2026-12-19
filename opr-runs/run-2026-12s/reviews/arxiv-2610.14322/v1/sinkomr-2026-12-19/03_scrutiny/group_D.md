# Group D: Pulse-driven intermediate states

### D-01: Pulse-driven LTP and LTD through 30 states

**Claim (verbatim).** "pulse-driven modulation (long-term potentiation (LTP), long-term depression (LTD)) through 30 intermediate synaptic states between HRS and LRS" (Abstract; Sec. 1, p. 4; Sec. 3.3, p. 21; Conclusion p. 28; Fig. 4a–c)

**Internal evidence.** Fig. 4a (eight cycles of 30 pulses at +0.3 V, 200 ns, then 30 at −0.3 V). Read from the panel enlarged to 500 dpi (log axis, ±10–15 %): LTP mean rises from ≈ 3 mS (pulse 1) to ≈ 14 mS (pulse 5), ≈ 20 mS (pulse 10) and ≈ 27 mS (pulse 30). So potentiation is gradual over 30 pulses, but 70 % of the change occurs in the first ≈ 5–10 pulses. LTD: from ≈ 27 mS at pulse 30 to ≈ 19 mS (pulse 31) and ≈ 8 mS (pulse 32) in two pulses, then a slow tail to ≈ 2.3 mS at pulse 60; normalized (Fig. 4b) the first LTD pulse removes ≈ 0.7 of the range, and 28 of 30 LTD pulses lie within ≈ 0.05–0.25. The LTD tail's min–max bars are ±25–40 %. The end of LTD (≈ 2.3 mS) equals the HRS mean (2.57 mS), the end of LTP (≈ 27 mS) is below the LRS (67 mS). So the "30 intermediate states" is a count of LTP pulses spanning ≈ 3–27 mS; the LTD branch is essentially a two-pulse reset followed by a slowly relaxing tail.

**Literature.** [13] and [14] report analog pulse modulation in NiO devices before forming (C-001, C-005 abstract and full text); gradual LTD with identical pulses is not shown in this paper. The paper itself concedes the weakness on p. 23 ("For programming the designed crossbar array from these devices later in the article, we hence use the LTP characteristic and not LTD", with αd = 5.69 against αp = 3.37), but the Abstract, Sec. 1 and the Conclusion still claim LTD "through 30" states, so the caveat does not reach the claim as written (Phase 7 check).

**Alternatives.** None needed for the observation; the interpretation is the count.

**Standard practice.** Symmetry and linearity of LTP/LTD are normally reported, with the read scheme (P-28, P-29).

**Strongest reading.** Thirty identical +0.3 V, 200 ns pulses move the conductance gradually from ≈ 3 to ≈ 27 mS in one device; the negative pulses reset most of it in two pulses.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, b, p. 21–23
- **Would settle it:** an LTD branch with ≥ 10 distinguishable steps (for example lower reset amplitude), or removal of LTD from the claim.
- **Summary:** LTP is gradual over 30 pulses; LTD is a two-pulse drop plus a tail, so "LTD through 30 states" does not hold.

### D-02: Forming-free pulse-driven modulation

**Claim (verbatim).** "without the requirement of a forming step, we demonstrate pulse-driven modulation" (Sec. 1, p. 4; abstract; Conclusion p. 28)

**Internal evidence.** Sec. 3.3 (p. 21) says the data are for "the same device in Figure 2(a)". Fig. 2a is only the device schematic; the likely meaning is the device characterized in Fig. 2b–e (1000 DC cycles to ±1 V, up to ≈ 40 mA), but the text does not say whether it is the same physical device or in which order the DC cycling and the pulse trains were applied (Phase 7: the first version of this block took "the same device" as certain). No pulse train from a never-biased device is shown, and no compliance current is given anywhere. The comparison the paper draws (Introduction p. 3, Table 2) is with pulse trains applied before forming in prior work; the matching experiment here would be pulses on a never-biased device. Against that, Fig. 2b shows the first plotted DC sweep already in the same family as later ones with no separate forming sweep (B-01), the 0.3 V pulse amplitude is below the mean DC set voltage (0.44 V), and the conductance range of the pulse train (≈ 3–27 mS) lies inside the DC window (≈ 2.5–67 mS); so the pulse response is plausibly that of a device that never needed forming, but this is not shown.

**Literature.** C-001: analog (pre-forming) states decay in ≈ 400 s per the paper's Table 2 (from the abstract only, "long-term/short-term memory"); C-005: forming-free analog states in Au/NiO/Au.

**Alternatives.** Prior DC cycling conditioned the film (a persistent filament or Ag-containing path), so the pulse response reflects a formed device. Nothing in the paper excludes this.

**Standard practice.** Show pulse programming on virgin devices with stated sweep history (P-24, P-6).

**Strongest reading.** Pulse modulation is observed in a device of the same stack that needs no separate forming step for DC switching; the device's history before the pulse trains is not specified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 21 ("the same device in Figure 2(a)"), Fig. 2b, Fig. 4
- **Would settle it:** LTP/LTD on several never-biased devices, with the measurement order and compliance stated.
- **Summary:** No virgin-device pulse train or measurement order is given; the DC data show no forming step is needed.

### D-03: 30 states, ≈ 5-bit resolution

**Claim (verbatim).** "30 intermediate synaptic states between HRS and LRS (~ 5-bit synaptic weight resolution)" (Abstract; Sec. 1, p. 4, 6; Conclusion p. 28)

**Internal evidence.** log2(30) = 4.91, so even 30 distinct levels give at most 4.9 bits, and the simulation uses 32 (D-08). The count is of pulses. Distinguishability: in Fig. 4a the LTP plateau (pulses 10–30) rises ≈ 1.3 % per pulse (0.0205 → 0.0265 S, a 0.26 rise in ln G over 20 pulses) while the min–max band across eight cycles is ≈ +17 to +24 % / −12 to −17 % of the mean (Phase 7 re-measurement of the 500 dpi crop, ±5 %; the first version read +14/−6 %), so a whole band (ratio ≈ 1.4) covers about 25 pulses. The first five pulses have bands of ±15–60 % (pulse 1 spans ≈ 1.1–4.5 mS). Calculation: for levels that must be separated by a relative conductance step s, N ≈ 1 + ln(9)/ln(1 + s) over the 3–27 mS span (a factor 9): s = 0.10 gives 24 (4.6 bits), 0.15 gives 17 (4.1 bits), 0.20 gives 13 (3.7 bits), 0.30 gives 9 (3.2 bits). With a separation of s ≈ 0.15–0.20 (a judgement, roughly the half-width of the observed band) the answer is about 13–17 levels, 3.7–4.1 bits; if the observed min–max bands (ratio ≈ 1.4) must not overlap, s ≈ 0.35 and N ≈ 8 (3 bits). Both are for one device, open-loop; device-to-device spread (σ/μ ≈ 0.5, Fig. 2g) would remove more. Sec. 3.4 of the paper itself says "4-5 bits (16-32 intermediate states)". Level spacing is also non-uniform (the first levels are 2–5 mS apart).

**Literature.** C-010 (NeuroSim abstract) frames non-linearity as the quantity that limits usable levels; not a benchmark for bit count.

**Standard practice.** Report distinguishable levels with the error or a read-verify scheme (P-28, P-3).

**Strongest reading.** The mean LTP trace passes through 30 pulse-addressable conductance values; allowing for the observed spread, roughly 13–17 separable levels (≈ 4 bits) in this one device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, b; p. 27; calculation above
- **Would settle it:** the histogram of G at each pulse number from at least 20 cycles and several devices, with a distinguishability metric.
- **Summary:** Thirty pulses are shown; the spread supports about 4 bits or fewer, not 5.

### D-04: Cycle-to-cycle variation is minimal

**Claim (verbatim).** "The plot shows that … variation is minimal." (Sec. 3.3, p. 21; Fig. 4a, c)

**Internal evidence.** Eight cycles, one device. Plateau band ≈ +17 to +24 / −12 to −17 % (D-03); the first pulses ±15–60 %; the LTD tail ±25–40 %; the start conductance of each cycle ranges from ≈ 1.5 to 4.5 mS (inset). The heat map (Fig. 4c) shows the peak conductance at pulse 30 varying visibly between cycles (colour scale 0.0011–0.0317 S).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, c
- **Would settle it:** σ/μ at each pulse number over more cycles.
- **Summary:** The plateau spread is ≈ 12–24 % either way, larger at the start and in LTD; "minimal" is unquantified.

### D-05: States stable for 10^3 s

**Claim (verbatim).** "Many of these states are measured to be stable at least up to 103 seconds confirming their non-volatility" (Abstract; Sec. 3.3, p. 23; Fig. 4d)

**Internal evidence.** Fig. 4d is a 3D plot of 15 states selected from 30 ("selected", caption), 0–1000 s, log conductance axis 0.001–0.1 S. The state curves look straight, but the perspective projection slopes every trace, so drift cannot be read; a decay of the size of the volatile states in Table 2 (to ≈ 1/e in ≈ 100–400 s) would be visible, a drift of 10–20 % would not. Not stated: read voltage and delay, how each state was set (fresh train per state or one train), whether the selection excludes states that drifted. One device, one run, room temperature, 1000 s ≈ 17 min.

**Literature.** C-012 (abstract) discusses conductance fluctuations and the stability of states; the paper's retention for other works is 10^4 s (Table 1).

**Alternatives.** Read disturb or recovery masking a decay; selection bias.

**Standard practice.** A per-state drift coefficient, read conditions, and all states (P-26, P-10, P-22).

**Strongest reading.** For 15 selected states of one device, no decay as large as that of the cited volatile states is visible over 10^3 s at room temperature. "Non-volatility" here means 1000 s, not years.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Fig. 4d shows no gross decay of 15 states over 1000 s; drift is not quantified.

### D-06: Fit parameters

**Check.** The fit of Eq. (1) to the normalized 8th LTP cycle gives Ap = 0.3499. A check of Eq. (1) with this value gives normalized G = 0.26 at pulse 3 and 0.81 at pulse 15, against ≈ 0.33 and ≈ 0.85 read from Fig. 4b (±0.05), so the fit is consistent. αp = 3.3725 comes from a mapping table of the NeuroSim package [31, 32] that is not reproduced, so it cannot be recomputed here. One cycle only; no uncertainty. The values for other pulse widths differ by up to 17 % (Table ST4: αp = 3.93 at ±0.3 V, 500 ns).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ap = 0.35 reproduces the plotted data to within ±0.07; αp rests on an unseen mapping table.

### D-07: Which of LTP and LTD is more sudden

**Claim (verbatim).** "Change in conductance is more sudden for LTP than LTD as also observed in Figure 4(a), (b). This explains lower … factor reported for LTP compared to LTD." (Sec. 3.3, p. 23)

**Internal evidence.** In Fig. 4b normalized conductance, LTD falls from 1.0 to ≈ 0.3 at the first negative pulse and then to ≈ 0.05; LTP needs ≈ 10 pulses to reach 0.7. The fitted values are αd = 5.69 against αp = 3.37 and Ad = 0.14 against Ap = 0.35: a larger α (smaller A) is stronger non-linearity, i.e. a more sudden change, so the paper's own numbers show LTD, not LTP, is the more sudden one. The sentence is also self-inconsistent: a lower non-linearity for LTP would be explained by LTP being less sudden.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b, p. 22 (αp, αd)
- **Would settle it:** correcting the sentence; no new data needed.
- **Summary:** Fig. 4b and αd > αp show LTD is the more abrupt branch, the opposite of the text.

### D-08: 4–5 bits, 16–32 states

**Claim (verbatim).** "Experimental data presented in Figure 4(b), (d) show that the NiOx RRAM device in this work can store 4-5 bits of synaptic weight (16-32 intermediate states)." (Sec. 3.4, p. 27)

**Internal evidence.** Fig. 4b shows 30 LTP pulses of one cycle; Fig. 4d 15 retained states. No experiment shows 32 states, and 30 states is 4.9 bits. By the D-03 calculation the separable count is ≈ 13–17 (about 4 bits), so "4–5 bits" is the upper end of what is shown; the simulations then use 5 bits (32 levels).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4b, d; calculation in D-03
- **Would settle it:** as D-03.
- **Summary:** Up to 30 states are shown, not 32; about 4 bits are separable.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-06 (E-01)
- Registry changes made in this phase: none
- Phase 7: D-02 evidence corrected (Fig. 2a is a schematic; history unstated) and severity kept at Major by the headline rule; plateau band in D-03 and D-04 re-measured (see 07_verification.md)
