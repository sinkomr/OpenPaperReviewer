# Group A: Premises, requirements and imported statements

### A-01: V2O3 is the only MIT compound tested in a coil

**Claim (verbatim).** "V2 O3 is the only one demonstrated so far inside a superconducting coil." (§1.3, p. 3)

**Internal evidence.** Stated in the abstract and §1.3 with [16–19]. Ref [6] (cited for Fig. 1) has a title naming doped smart insulation materials; its text was not reached, so whether it concerns another compound is unknown.

**Literature.** Refs [16–19] could not be identified from the list (no titles). A web search in this run surfaced only V2O3-based coil tests.

**Alternatives.** An MIT compound other than V2O3 wound into a coil and reported elsewhere; the search does not exclude it.

**Standard practice.** A novelty statement of this kind is normally hedged ('to our knowledge'), which 'so far' partly does.

**Strongest reading.** No coil demonstration with another MIT compound is known to this review.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §1.3
- **Summary:** No counterexample found in this run; a negative existence claim, checked only by a limited search.

### A-02: All literature V2O3 curves switch at 150–170 K

**Claim (verbatim).** "All V2 O3 curves switch at 150–170 K, whatever the processing route." (§1.3, p. 3, Fig. 2)

**Internal evidence.** Read at 400 dpi, Fig. 2: the thick UNIGE (no binder) curve falls smoothly over 10–240 K with no step; the two dashed LNBL film curves are smooth; the CERN curve steps near 185 ± 5 K, above the stated range. Only the schematic dashed V2O3 curve steps near 145 K.

**Literature.** The UNIGE source reports contact resistance varying by more than 8 orders of magnitude between 10 K and room temperature [C-007]; the film source reports amorphous VOx with x from 1.70 to 2.07, not V2O3, with resistivity falling at least 1000-fold from 80 to 300 K [C-008].

**Alternatives.** The film curves are not stoichiometric V2O3 and could be excluded from 'V2O3 curves'; the UNIGE and CERN curves still are not explained.

**Standard practice.** A comparison figure should support the sentence that cites it (P-5).

**Strongest reading.** Crystalline V2O3 has its MIT near 150–170 K; several processed forms in Fig. 2 do not show a step there.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-007; C-008
- **Would settle it:** Replace the sentence with the step temperatures (or their absence) for each curve.
- **Summary:** Fig. 2 itself shows V2O3/VOx curves with no step and one stepping near 185 K.

### A-03: Coil V2O3 layers switch by 10^5–10^6 with 20 K hysteresis

**Claim (verbatim).** "These coils showed resistivity changes of 105 –106 across the transition. The transition appeared at about 150 K on cooling and 170 K on heating" (§1.3, p. 3)

**Internal evidence.** The values are imported; Fig. 2's 'KERI, powder with binder' curve [16] flattens near 0.05 Ω m below about 140 K and spans only about one to two decades from 77 to 300 K, which does not obviously match 10^5–10^6.

**Literature.** Refs [16]–[19] have no title, volume or DOI in the list; a search by author and venue did not find them.

**Alternatives.** The 10^5–10^6 may refer to bare powder or a different specimen than the Fig. 2 curve.

**Standard practice.** Imported values need a traceable citation (P-3).

**Strongest reading.** Unknown from the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §1.3
- **Would settle it:** Complete references for [16]–[19] and the figure the values come from.
- **Summary:** The cited coil papers could not be identified or read.

### A-04: Magnéli-phase transition temperatures

**Check.** Consistent with §3.3. Vanadium oxide tables give V8O15 70 K and V9O17 79 K [C-001] and V8O15 70 K, V5O9 135 K [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-003
- **Summary:** Independent reviews read in this run give V8O15 70 K, V9O17 79 K, V5O9 135 K.

### A-05: Doping and oxygen excess shift the V2O3 transition

**Check.** Imported background. McWhan et al. report that Ti3+ suppresses the antiferromagnetic insulating phase [C-005]; the abstract does not itself address Cr.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** The cited study's abstract reports Ti3+ suppression of the insulating phase; the rest is established background.

### A-06: Al:ZnO and PYCCO are tunable MIT compounds

**Claim (verbatim).** "Two of them, Al-doped ZnO and PYCCO, (Pr1−y Yy )1−x Cax CoO3 , are even tunable by composition [24, 25]." (§1.4, p. 4)

**Internal evidence.** Table 1 also credits these references for other compounds.

**Literature.** [24] is a systematics of transition temperatures in vanadium oxides; its preprint (read as arXiv:1510.08286v1, published version not opened) contains no Al:ZnO or PYCCO [C-001]. [25] is titled and summarised as a study of vanadium oxides [C-010].

**Alternatives.** The statement itself may be correct from other sources; the reference numbers look misassigned.

**Standard practice.** Each imported value needs its source (P-3).

**Strongest reading.** The values may be right; these citations do not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-010
- **Would settle it:** Cite the primary Al:ZnO and PYCCO work.
- **Summary:** Both cited works concern vanadium oxides.

### A-07: REBCO window of 30–70 K

**Claim (verbatim).** "To be effective in a REBCO magnet, the transition should lie between 30 K and 70 K." (§1.2, p. 3; abstract; §5)

**Internal evidence.** The lower bound follows from operation up to 20 K with transients to 25–30 K. The upper bound rests on 'Above 70–80 K, the quench may have progressed too far', with no calculation. §4.3 reports, for a 10-turn test coil, that TMIT = 25 K protects (hot spot about 124 K) while TMIT = 50 K, above the current-sharing temperature of about 37 K, opens the layer only locally and lets the hot spot rise to 146–201 K (a range that also covers the low-contrast case, and lies at or below the 200 K of §1.2). The authors conclude the transition belongs below the current-sharing temperature, 'in the lower part of the 30–70 K window'. On that reading the workable range for this case is roughly 30–37 K.

**Literature.** No source is given for the 70 K bound.

**Alternatives.** Current-sharing temperature depends on operating current fraction and field, so another design point could allow a higher TMIT; no such scan is shown.

**Standard practice.** A design window is normally derived from a parameter study (P-9).

**Strongest reading.** The transition must lie above the operating temperature and, on the paper's one unpublished case, below the current-sharing temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §1.2; paper: §4.3
- **Would settle it:** Hot-spot temperature against TMIT for several operating current fractions, shown in the paper.
- **Summary:** The paper's own later modelling narrows the usable window to below about 37 K.

### A-08: MIT response time 0.5–2 s

**Claim (verbatim).** "Interface-scale modelling in this study places this response at about 0.5–2 s for representative hot-spot energies." (§1.2, p. 3)

**Internal evidence.** §4 describes a 3-turn coil model and an unpublished 10-turn model; neither reports a layer response time. The energies, thickness and thermal properties behind 0.5–2 s are not given. The cp input of the first model is stated to be wrong by about 100, so any time derived with it would scale accordingly.

**Literature.** None cited.

**Alternatives.** The number may come from the earlier cp input.

**Standard practice.** A quantitative model result needs the model and inputs (P-2).

**Strongest reading.** Heating a finite layer takes finite time; its value is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §1.2; paper: §4
- **Would settle it:** Show the interface model, inputs (with measured cp) and response time against energy.
- **Summary:** No interface-scale model, geometry or result appears in the paper.

### A-09: LTS self-protection appears excluded

**Claim (verbatim).** "Full self-protection of an LTS magnet by an SI layer therefore appears excluded." (§1.2, p. 3; §5)

**Internal evidence.** The argument compares NZPV (m/s in LTS) with a layer needing about 1 s (A-08).

**Literature.** [4] gives 1–100 cm/s for HTS and 10–80 m/s for NbTi, 1–50 m/s for Nb3Sn [C-004].

**Alternatives.** A thin layer in an impregnated winding could respond much faster; not examined.

**Standard practice.** P-9.

**Strongest reading.** Fast normal-zone propagation makes a slow thermal trigger unattractive for LTS; 'excluded' needs the response time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: §1.2
- **Would settle it:** The response-time calculation of A-08.
- **Summary:** NZPV values are sourced, but the layer response time they are compared with is not shown.

### A-10: Resistivity targets for an SI layer

**Claim (verbatim).** "this corresponds to ρ ≳ 102 Ω m in the insulating state and ρ ≈ 10−1 –10−6 Ω m in the metallic state." (§2.1, p. 5)

**Internal evidence.** ρ = R_A/t needs both the areal resistance and t; neither is stated, and the metallic range spans five decades.

**Literature.** [4] discusses bridge resistors for an LTS Nb3Sn coil [C-004]; it was not found to state these SI targets.

**Alternatives.** —

**Standard practice.** State t and R_A (P-2, P-4).

**Strongest reading.** Order-of-magnitude targets the authors work with.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.1
- **Would settle it:** State t and the target R_ct.
- **Summary:** The layer thickness and the resistance targets behind the numbers are not given.

### A-11: Smart insulation could combine both coil concepts

**Check.** Stated as 'could'; Fig. 1 illustrates it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §1.1
- **Summary:** A conditional statement of the concept, which follows from its definition.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-07, A-08
- Registry changes made in this phase: none
