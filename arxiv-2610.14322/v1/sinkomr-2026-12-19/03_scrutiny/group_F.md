# Group F: Comparison with prior work and significance

### F-01: "Most prior … reports require forming"

**Claim (verbatim).** "most prior experimental reports (including reports both on solution-processing-based and sputtering-based RRAM devices) require forming to … exhibit non-volatility" (Abstract; Sec. 1, p. 3; Tables 1–2)

**Internal evidence.** The evidence is Tables 1 and 2, which cover NiOx only: Table 1 lists nine prior stacks (six solution-processed, three sputtered), six with "Yes" for forming (Li, Chu, Kannan, Ahn, Park, Sarkar) and three "Not clearly mentioned" (Hadiyal, Ma, Hsin). The sentence is about "RRAM devices" generally, but only NiOx works are compared. Table 1 has errors that touch the comparison: the Kannan row gives "ITO/ NiO (23 nm)/ Ag", the Park et al. stack, while Table 2, Tables ST1 and ST2 and the abstract of [16] give Al/NiO/ITO, 70 nm (C-003); for Ahn and Ma the HRS and LRS conductance entries are reversed in form (HRS ∼60 mS, LRS ∼40 mS; HRS ∼50 mS, LRS ∼10 nS).

**Literature.** C-001 (abstract): after high-voltage electroforming switching becomes digital; before it, analog with long/short-term memory. C-004 (abstract): analog switching at ≤ 1.0 V before electroforming, digital after. C-005 (full text): "analog switching without the necessity of electroforming" in Au/NiO/Au; the paper's Table 1 records Hadiyal's forming as "not clearly mentioned" although Hadiyal states it. C-006 (abstract): forming-free HfO2 devices of 1.5 nm give an initial low resistance: forming-free operation of thin oxide cells is known outside NiO, and thin-film oxides are generally the ones that skip forming. The papers [9], [10], [18], [16] were reached at abstract level (C-002, C-003) or not at all; their abstracts do not say whether forming was needed.

**Alternatives.** The claim could hold for NiOx and fail for RRAM in general; non-volatility without forming in NiOx may exist in work not tabulated; the table includes the authors' own selection.

**Standard practice.** A systematic comparison with stated inclusion criteria; correct table entries (P-33).

**Defence check (Phase 7).** The Introduction (p. 3) scopes the sentence to NiOx ("most prior reports on NiOx RRAM devices, whether the NiOx layer is deposited through sputtering or solution processing, show the requirement of an electro-forming step"), and Table 1 marks six of nine stacks "Yes", so "most" survives for NiOx even after correcting Hadiyal's entry. The Abstract's wording ("RRAM devices") is wider. The claim is therefore established in a narrower (NiOx) form; it is a headline claim, so by the rubric rule for headline claims that hold only in a narrower form the severity stays Major.

**Strongest reading.** Among the nine prior NiOx stacks tabulated, six are listed as needing forming and three are not stated; for non-volatile intermediate states the supporting rows are those of [9], [10], [16], [18] (the table is the only evidence for these four) and [13] (abstract). Forming-free behaviour in NiO is already reported in volatile or analog form (C-005, C-004).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables 1–2, p. 3; C-003; C-005; C-006
- **Would settle it:** a table with inclusion criteria, forming statements checked against each source, and a scope restricted to NiOx.
- **Summary:** The tables support a NiOx-only statement, which is how the Introduction scopes it; the Abstract says "RRAM devices" and some table rows are wrong.

### F-02: Benefits of avoiding forming

**Claim (verbatim).** "Avoiding forming reduces variability, eliminates the need for high voltage pulses, and makes the crossbar array design simpler." (Abstract; Sec. 1, p. 3; Conclusion p. 28)

**Internal evidence.** Three assertions. (a) "Eliminates high-voltage pulses": the DC sweeps are ≤ 1 V and no forming pulse appears (B-01), so for this device that follows. (b) "Reduces variability": no formed devices are measured for comparison, and the device-to-device spread is 50–58 % (Fig. 2g). (c) "Simpler crossbar design": no array is fabricated or simulated at circuit level; the LRS conductance of 67 mS (15 Ω) and HRS of 2.5 mS (390 Ω) imply large read currents and line-resistance drops in an array, and the linear I–V needs a selector (unverified design judgement). The programming scheme still needs a reset-and-count procedure because LTD is abrupt (D-01).

**Literature.** C-006 (abstract): "a key issue for RRAM crosspoint arrays is the forming operation of the memories which limits the stability and accuracy of the conductance state". This supports the general motivation, in HfO2, not the comparison. [23] reached at metadata only (C-013).

**Alternatives.** Forming-free devices bring their own issues (pristine low resistance, C-006: "initial low resistance"). Nothing here tests them.

**Strongest reading.** For this device no separate forming step is needed (≤ 1 V); the variability and array-design benefits are argued from the literature, not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2g; absence of formed-device or array data; C-006
- **Would settle it:** the same film measured with and without a forming sweep for variability, and a small array or a circuit-level analysis.
- **Summary:** Only the "no high-voltage forming pulse" part is shown for this device; variability and array benefits are asserted.

### F-03: Number of states in prior work

**Claim (verbatim).** "very few non-volatile intermediate states (only about 2-3 states) with high retention time have been reported in both solution-processed and sputtered NiOx devices even after carrying out the electroforming step first" (Sec. 1, p. 6; Table 2)

**Check.** Table 2 gives 3 (Sarkar) and 4 (Chu, Ma, Kannan) intermediate states, not "2-3". The prior works count resistance levels set by different reset voltages or compliance currents (C-002, abstract: "multistate data storage was obtained by adjusting the RESET stop voltage"), while this work counts pulse number; the quantities are not the same. The distinction is partly made in the text (p. 6).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2 against p. 6; C-002
- **Would settle it:** matching the comparison to separable levels.
- **Summary:** The tabulated values are 3–4, not 2–3, and count a different thing from the 30 pulses.

### F-04: "Volatile before forming because of weak filaments"

**Claim (verbatim).** "If intermediate states are measured through the application of pulses before carrying out forming, the states are found to be volatile because of the formation of weak filaments that disintegrate [13,14]" (Sec. 1, p. 3)

**Internal evidence.** Table 2 lists decay times of ≈ 400 s (Li), ≈ 100 s (Hadiyal), ≈ 250 s (Park), ≈ 10 s (Mondal; a sputtered NiOx film with Pd electrode).

**Literature.** C-001 abstract: before electroforming, "analog bipolar resistive switching was realized through the change of the Schottky barrier at p-type NiO/Ag junction by the local migration of the oxygen ion in the interface", with "long-term/short-term memory" behaviour; the mechanism is an interface barrier, not weak filaments. C-005 full text: the devices show "analog switching without the necessity of electroforming"; the paper describes forgetting-and-relearning curves, ascribes conduction to trap-assisted and space-charge-limited paths with oxygen-vacancy filaments discussed generally, and does not say that weak filaments disintegrate; I found no sentence giving that mechanism. C-004 abstract (Park): analog switching at ≤ 1.0 V before electroforming.

**Strongest reading.** Prior NiO work reports pre-forming pulse-driven analog states that relax with time; the attribution of this to weak filaments is the paper's, not the sources'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-005
- **Would settle it:** the full text of [13] on the mechanism and the retention shown.
- **Summary:** Both sources report pre-forming analog states; neither, as far as read, attributes decay to weak filaments.

### F-05: Forming needs complicated peripheral circuitry

**Claim (verbatim).** "carrying out electro-forming first to operate RRAM devices as NVM synapses in a crossbar array requires complicated peripheral circuitry to apply a large forming voltage and handle device-to-device variations related to the forming voltage [22,23]" (Sec. 1, p. 3)

**Check.** C-006 (abstract of [22]) supports the general point that forming limits stability and accuracy of conductance states in crosspoint arrays and that forming-free devices help; the abstract does not discuss peripheral circuitry or forming-voltage variation. [23] reached at metadata only (C-013, "selector-less TaOx/TiO2 bilayer RRAM"). The statement is plausible and common in the field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006; C-013
- **Would settle it:** the full texts of [22] and [23].
- **Summary:** The general issue is supported at abstract level; the specific circuit claim could not be checked.

### F-06: "One of the few reports"

**Claim (verbatim).** "this is one of the few reports of forming-free occurrence of non-volatile binary states (HRS, LRS) and non-volatile intermediate states in NiO RRAM devices" (Conclusion, p. 28)

**Check.** Hedged ("to the best of our knowledge", "one of the few"). It is not contradicted by anything opened; it cannot be tested without a systematic search, which the paper does not describe. It also inherits the limits of D-02 (device history) and D-05 (10^3 s).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Tables 1–2
- **Would settle it:** a systematic search with stated criteria.
- **Summary:** A hedged novelty statement, not testable from the paper.

### F-07: Identical-pulse programming simplifies peripherals

**Claim (verbatim).** "Programming devices in this manner requires very complicated peripheral circuitry, which isn’t the case in our work since we use the identical pulse scheme" (Sec. 1, p. 6; Conclusion p. 28)

**Check.** Asserted without analysis. Open-loop programming by pulse count is simple only if the levels are reproducible (D-03, D-04); the abrupt LTD means weight changes need a reset then up to 30 set pulses; and no circuit is described. No comparison of circuit complexity against the amplitude-modulated schemes in [10], [16], [18] is made.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6 (no circuit analysis)
- **Would settle it:** a programming-circuit comparison with accuracy under the observed variation.
- **Summary:** A design claim asserted without a circuit or an accuracy analysis.

### F-08: Table 1 accuracy

**Claim (verbatim).** "Comparison of previously reported NiOx RRAM devices and the device in our work in terms of their current vs voltage characteristics" (Table 1 caption, p. 4–6)

**Check.** Rows compared with the paper's own other tables and, for [16], with its abstract (C-003: Al/NiO/ITO device): Kannan et al. [16] appears in Table 1 as "ITO/ NiO (23 nm)/ Ag" but in Table 2 as ITO/NiO (70 nm)/Al (120 nm) and in ST1 as Al (120 nm) top electrode; Ahn et al. and Ma et al. have HRS conductance larger than LRS conductance in the printed entries (columns appear interchanged); the caption is printed twice; Hadiyal's forming entry is "not clearly mentioned" while the source states none was needed (C-005). The entries for the sputtered works [9], [10], [21] were not checked (Appendix C).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Table 2, ST1, ST2; C-003; C-005
- **Would settle it:** a corrected table.
- **Summary:** Several rows of Table 1 disagree with Table 2, ST1 or the source.

### F-09: Energy efficiency of crossbar ANNs

**Check.** The statement is a widely reported result: "it has been shown experimentally that implementing such ANNs on these crossbar arrays is much faster and energy-efficient [1–4]". [1]–[4] are reviews matching their records (verified by identifier; not opened). Experimental demonstrations exist in the paper's own list ([55]–[59]; not opened).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An established statement with review citations whose records match; the reviews were not opened.

### F-10: Suitability of solution-processed oxides

**Claim (verbatim).** "Solution-processed resistive random-access memory (RRAM) devices based on transition-metal oxides are suitable as such synaptic devices because of their cheap and easy fabrication method, stability, and suitable memristive properties." (Abstract)

**Check.** Background statement. For this device the process includes sputtered Ti/Pt, five spin-coat cycles each with plasma and bake, a 20 h precipitation, a 350 °C anneal and lithography, so "cheap and easy" is not shown; stability is shown to 10^3–10^4 s only (B-07, D-05); and the paper's own results show high spread (B-05) and a modest memory window (B-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, B-05, B-07, D-05
- **Would settle it:** cost and yield data.
- **Summary:** A general motivation; the device's own data show limited stability and uniformity.

## Group F summary

- Verdicts: 2 Supported, 7 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
- Phase 7: F-01 defence checked; severity kept at Major by the headline rule (see 07_verification.md)
