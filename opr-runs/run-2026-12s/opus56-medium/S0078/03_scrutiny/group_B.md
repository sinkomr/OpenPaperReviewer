# Group B: Yields and process dependence

### B-01: Variability at identical settings

**Check.** Fig. 5 shows five or more regimes with sizeable shares at every radius. Fig. S2 a and c share the nominal setting (125 W, 50 s) and differ clearly: map c has a coherent leakage disk, map a a mixture. The other recorded variables of the two wafers are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S2 a and c share power and time but differ strongly, and Fig. 5 shows mixed regimes at every setting.

### B-02: No deterministic process-to-performance mapping

**Claim (verbatim).** "device behavior does not emerge from deterministic process-to-performance mappings" (Abstract; Secs. II B, III, IV)

**Internal evidence.** At fixed radius, power and time, several regimes coexist (Fig. 5), and nominally equal wafers differ (Fig. S2 a, c). So the recorded settings do not determine the regime of a device. The claim goes further: that behaviour does not *emerge* from a deterministic mapping.

**Literature.** Ref. [30], from the same group and stack, finds that SiOx and Cu thickness change the switching behaviour across a wafer: the memory window was 12 times larger at 0.55 than at 0.7 nm Cu [C-002]. Those layers were evaporated, not sputtered, and the oxide was also slightly thinner (11.2 against 11.8 nm); the authors attribute the change to Cu.

**Alternatives.** Spread at fixed recorded settings also arises when a controlling variable is not recorded or is averaged over. Candidates here:
1. Cu deposition time varied between 1.3 and 1.9 s (p. 20), a 46 % range in the Cu dose, and is not among the eight variables of the yield analysis (p. 23).
2. Five of the eight variables, including 3 days to 3 months of ageing, were marginalised in Fig. 5 (p. 25), so their effect appears as spread.
3. Slow run-to-run drift over three years. The coherent, centimetre-sized domains of Fig. S2 c and f show that much of the variation is spatially systematic within a wafer, not random from device to device.

The paper tests none of these.

**Standard practice.** Split the variance into wafer-to-wafer, within-wafer smooth and local random parts, and validate predictions on held-out wafers (P-8, P-12, P-16).

**Strongest reading.** Knowing the eight recorded process settings does not fix a device's regime; it changes the odds.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5 and S2; paper: Sec. V A, p. 20; paper: Sec. V B, pp. 23–25; C-002
- **Would settle it:** a variance decomposition with wafer as the unit, including Cu time and run date, and the regime statistics of adjacent, identically measured devices
- **Summary:** Recorded settings do not fix the regime, but unrecorded or marginalised variables (Cu time, ageing, drift) could produce the same spread and are not tested.

### B-03: Resistive fraction against time

**Claim (verbatim).** "Resistive device fractions decrease systematically with increasing deposition time across all conditions." (Sec. II B, p. 8)

**Internal evidence.** Read from Fig. 5 (± 1–2 points), area-weighted over 0–50 mm for 50, 75, 100 s: 22, 21, 18 % at 125 W; 14, 13, 13 % at 200 W. In the centre the fraction stays at 8–9 % throughout. The trend is clear at 125 W outside the centre and is within reading error at 200 W between 75 and 100 s.

**Literature.** Not needed.

**Alternatives.** A thicker oxide conducts less, which gives this trend without any change of defect density.

**Standard practice.** Yields with wafer-level uncertainty (P-13).

**Strongest reading.** The fraction falls with time at 125 W beyond the wafer centre, and slightly at 200 W.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** the numerical yields with wafer-to-wafer uncertainty
- **Summary:** Clear at 125 W away from the centre; flat near 9 % in the centre and flat within reading error at 200 W above 75 s.

### B-04: Power-induced inversion

**Claim (verbatim).** "toward memristive regimes at 200 W, revealing a power induced inversion of dominant switching pathways" (Sec. II B, pp. 8–9)

**Internal evidence.** Area-weighted from Fig. 5 for 50, 75, 100 s. At 125 W: capacitive 11, 15, 20 %; the four hysteretic and switching regimes together 48, 45, 39 %. At 200 W: capacitive 21, 26, 27 %; the four together 49, 52, 53 %. So the memristive share moves in opposite directions, as stated. The capacitive share rises at both powers, and at 200 W it rises more (+6 points) than the memristive share (+4). What falls at 200 W is plain leakage (16 to 7 %).

**Literature.** Not needed.

**Alternatives.** Changes of 4–6 points may be within wafer-to-wafer scatter; none is given.

**Standard practice.** An interaction effect needs an uncertainty (P-13).

**Strongest reading.** The memristive share falls with time at 125 W and rises slightly at 200 W. The capacitive share rises at both, so this is not an inversion of the two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** wafer-level error bars on the area-averaged yields
- **Summary:** The memristive share does change direction with power, but the capacitive share rises with time at both powers, so the "inversion" is overstated.

### B-05: Wafer position dominates

**Claim (verbatim).** "wafer position emerges as the dominant source of systematic variability" (Sec. IV, p. 18)

**Internal evidence.** Fig. 9: maximum yield change about 15 % for radius, against 6 % for time and 5.5 % for power, others at or below 2 %. Fig. 5 and the raw maps S2 c and f show the same directly.

**Literature.** Ref. [30] also finds large position dependence in this stack, there produced on purpose by thickness wedges [C-002].

**Alternatives.** The centre of each wafer was chosen by "minimizing their azimuthal variance" (SI p. 2), using the same regime maps later analysed against radius. This favours radial over other structure. It cannot create the coherent disks of Fig. S2 c and f, so it affects the size of the effect, not its existence. The ranking covers only the eight variables, over the ranges that were explored.

**Standard practice.** State the shift applied per wafer and repeat the analysis without re-centring (P-11). The measured octagon spans about ± 37.5 mm, so points beyond about 44 mm come only from off-centre wafers; the last 5 mm of Figs. 5 and 6b rest on few devices.

**Strongest reading.** Among the eight recorded variables, radius has the largest effect on regime yields. That is the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 9; paper: Fig. S2, SI p. 2
- **Summary:** Radius changes yields more than twice as much as any other recorded variable, and raw wafer maps show it; re-centring may enlarge the effect but does not create it.

### B-06: Tuning at low oxygen fraction

**Claim (verbatim).** "Prior studies have shown that substantially lower oxygen fractions … enable strong tuning of" (Sec. V B, p. 25)

**Internal evidence.** Citation only.

**Literature.** For ref. [58] only the record could be opened [C-012]; ref. [59] was not found by search [C-013]. The stated range of 0–1.25 % O2 could not be checked.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable. The statement matters for D-04: if composition is tuned mainly below about 1.25 % O2, the 5–25 % window should give films near SiO2, while the plasma model gives x = 1.25–1.7 at 5 %. The paper does not discuss this tension.

**Strongest reading.** Cannot be stated without the sources.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. V B, p. 25; C-012
- **Would settle it:** the composition-against-O2 data of refs. [58] and [59]
- **Summary:** Neither cited source could be read, so the 0–1.25 % O2 range is unchecked.

### B-07: The three most influential variables

**Claim (verbatim).** "which identifies the three most influential variables governing device variability" (Sec. II B, p. 8)

**Internal evidence.** Fig. 9 supports the ranking among eight variables. Cu deposition time, varied by up to 46 % (p. 20), is left out without comment.

**Literature.** Cu content strongly affects this stack [C-002].

**Alternatives.** Cu time could rank among the top three; nothing shown excludes it.

**Standard practice.** Include every varied parameter, or say why one was dropped (P-8).

**Strongest reading.** The three most influential of the eight variables analysed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9; paper: Sec. V A, p. 20; C-002
- **Would settle it:** the sensitivity analysis repeated with Cu deposition time as a ninth variable
- **Summary:** True among the eight variables analysed, but Cu deposition time was varied by up to 46 % and is not among them.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-05
- Registry changes made in this phase: none
