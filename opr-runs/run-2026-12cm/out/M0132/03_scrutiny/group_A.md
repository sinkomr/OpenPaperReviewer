# Phase 3: Group A, Electrolyte, resist and via filling

### A-01: Pt onset potential

**Check.** The voltammogram shows cathodic current in this range; the figure's own 'Deposition Start' marker is at −0.5 V, and [26] was not opened. A voltammogram alone does not separate Pt deposition from other cathodic reactions, but nothing later depends on the exact onset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cathodic current on the voltammogram is consistent with a Pt onset near the value given.

### A-02: Reverse-scan peak

**Claim (verbatim).** "In the reverse scan, a peak appears around the same cathodic region, often associated with hydrogen evolution 27" (p. 2, Fig. 2)

**Internal evidence.** Fig. 2 plots cathodic current as negative. On the return sweep the current crosses zero and peaks at about +0.8 mA near −0.45 V. Hydrogen evolution consumes electrons (cathodic, negative current), so a positive peak cannot be hydrogen being evolved.

**Literature.** [27] was not opened; the finding rests on the sign of the current in the paper's figure.

**Alternatives.** Oxidation of hydrogen formed or adsorbed on the fresh Pt deposit during the negative sweep gives an anodic peak at this place. With Ag/AgCl reference and a mildly acidic borate bath, the hydrogen equilibrium potential is near −0.45 to −0.5 V (calculation: −0.197 V − 0.059 V × pH, pH 4 to 5 assumed; the paper gives no pH).

**Standard practice.** A scan rate and pH would be needed to assign it (P-2).

**Strongest reading.** A hydrogen-related anodic feature appears on the return sweep. The wording "associated with hydrogen evolution" (p. 2) can mean re-oxidation of hydrogen evolved earlier in the sweep, so the figure does not contradict the sentence; it rules out only the narrower reading that the peak is the evolution current itself.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Say whether the peak is hydrogen oxidation or desorption; a voltammogram with a more positive cathodic limit would show it vanish.
- **Summary:** The peak is a positive (anodic) current: it may follow from hydrogen evolution but is not the evolution current.

### A-03: Current rise and overgrowth

**Check.** Fig. 3a shows |I| rising from about 0.05 mA after 13 s, and the 60 s SEM (Fig. 3c) shows overgrown caps. The paper words the cause as possible, which the data allow.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Current rise in Fig. 3a and overfilled structures in Fig. 3c agree with the hedged reading.

### A-04: Vias fill from the underlayer

**Claim (verbatim).** "These initial trials show that we can fill nano-vias defined by EBL from the bottom exposed conductive layer." (p. 3, Fig. 3)

**Internal evidence.** Fig. 3c,d show periodic deposits and filled trenches; Fig. 4b-d show pillar arrays on the MTJ stack after resist removal, with pillar height increasing from 5 s to 7 s.

**Literature.** Filling of resist templates by electrodeposition is established practice (not separately verified).

**Alternatives.** Residue or lift-off debris would not sit on the lithographic lattice; the periodicity and the time dependence exclude it.

**Standard practice.** Cross-sections would show voids, and elemental analysis would confirm Pt; neither is needed for the claim as written (P-11).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** SEM after resist removal shows periodic deposits at the via positions.

### A-05: Resist thickness

**Check.** Table 1 values add up consistently (70+70=140, 100+70=170, 150+70=220 nm) and Fig. 6 shows the 150 nm single coat. The stated instability of the rate is not shown separately, but Fig. 3 and 4d show overgrowth.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table 1 gives the double-coat recipes; the choice of 220 nm is a design decision.

### A-06: 6 s filling

**Check.** Fig. 4c shows upright pillars at every lattice site in view; Fig. 4b and 4d bracket it with under- and over-deposition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4c shows straight, narrow pillars.

### A-07: Yield at 6 s against 7 s

**Claim (verbatim).** "Although the structures electrodeposited for 6 s show a higher yield, we considered the 7 s the best for the electrical contact." (p. 4)

**Internal evidence.** Fig. 4c and 4d show one field each; 4d has three mushroom-headed structures. No counts.

**Literature.** Not applicable.

**Alternatives.** Field-to-field variation across the wafer could reverse a comparison of two images.

**Standard practice.** Counts of intact pillars over many fields for each time (P-21).

**Strongest reading.** The 6 s field shown has fewer defects than the 7 s field.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** Pillar counts (intact, mushroomed, missing) for each deposition time.
- **Summary:** No pillar counts are given for either time.

### A-08: Resist residues

**Check.** Fig. 6b shows spikes of up to about 20 nm on the trench floor. They are identified as PMMA without a chemical measurement; a trench is not a 30 nm via, which the paper's wording respects.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** AFM profile shows bumps of up to about 20 nm in the trench.

### A-09: Blanket R·A

**Check.** Value and uncertainty are given; the measurement method (for example current-in-plane tunnelling) and the film state (before or after anneal and electrolyte) are not. Its use for patterned devices is judged in C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine film measurement, reported with an uncertainty; method not named.

## Group A summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-09
- Registry changes made in this phase: none
