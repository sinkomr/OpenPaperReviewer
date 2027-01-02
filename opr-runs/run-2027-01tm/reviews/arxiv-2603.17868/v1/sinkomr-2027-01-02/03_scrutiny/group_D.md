# Phase 3: Group D, Electronic transport

### D-01: n-type conduction

**Check.** Hall voltage measured in van der Pauw geometry with current reversal. The Hall traces are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, Sec. 3.3
- **Summary:** Reported Hall result; raw traces not shown.

### D-02: Carrier density range

**Claim (verbatim).** "Transport measurements reveal n-type conduction with carrier densities of 1019–1020 cm−3" (Abstract; Table 2)

**Internal evidence.** Table 2 runs from 4.4e19 to 1.54e20. With n, sigma and mu, mu = sigma/(n e) reproduces all four mobilities (83.8, 21.7, 26.7, 3.55 cm2/Vs). No uncertainties; thickness from XRR enters n directly.

**Literature.** None needed beyond the paper.

**Strongest reading.** As written, to order of magnitude.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2
- **Summary:** Table values are internally consistent and span the stated range.

### D-03: Te vacancies as the donors

**Claim (verbatim).** "This behavior is consistent with slight Te deficiency, where tellurium vacancies act as donor-like defects and dominate the bulk charge transport" (Sec. 3.3, p. 8; Sec. 4)

**Internal evidence.** Degenerate n-type density implies donors. No composition or defect measurement identifies them. The paper's Te-deficiency evidence concerns 10-pulse films on SrTiO3 only (A-06), while transport is on 50-pulse films on all four.

**Literature.** In Bi2Te3, antisites are the dominant native defects: Bi-rich (Te-poor) growth favours the acceptor Bi_Te and p-type conduction, Te-rich growth the donor Te_Bi and n-type [C-001]. The paper's own reference [31] states the same [C-002].

**Alternatives.** Te_Bi antisites (which would mean Te excess), V_Te under non-equilibrium PLD, unintentional impurities, interface doping. None is excluded.

**Standard practice.** Composition measurement and, if possible, defect imaging.

**Strongest reading.** The films are degenerately n-doped by unidentified donors, plausibly native defects.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3; C-001; C-002
- **Would settle it:** Composition of the 50-pulse films by XPS, RBS or EDS.
- **Summary:** Donor doping stands; Te deficiency as its source runs against Bi2Te3 defect chemistry and is unmeasured.

### D-04: Bulk-conducting regime

**Check.** Densities of 4e19 to 1.5e20 cm-3 put the Fermi level in a bulk band for Bi2Te3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2
- **Summary:** Follows from the densities.

### D-05: Typical PLD transport values

**Claim (verbatim).** "The measured mobility and resistivity values fall within the range typically reported for Bi2Te3 films grown by PLD and measured in the van der Pauw geometry" (Sec. 3.3, p. 8)

**Internal evidence.** No range is quoted.

**Literature.** [13] could not be opened (publisher refused the request) [C-014].

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3.3
- **Would settle it:** Quote the range with its sources.
- **Summary:** The cited review could not be read and no range is given.

### D-06: Mica has the lowest resistivity

**Claim (verbatim).** "The film grown on mica exhibits the lowest resistivity (1.693×10−5 Ωm), the highest mobility (83.76 cm2/Vs), and the lowest carrier density" (Sec. 3.3, p. 8)

**Internal evidence.** Table 2 lists SrTiO3 at 1.520e-5 ohm m, below mica's 1.693e-5. Mobility and density statements agree with the table.

**Literature.** None needed beyond the paper.

**Strongest reading.** Mica has the highest mobility and lowest density.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2
- **Would settle it:** Correct the sentence.
- **Summary:** SrTiO3, not mica, has the lowest resistivity in Table 2.

### D-07: SrTiO3 and BaF2 numbers

**Claim (verbatim).** "Films grown on SrTiO3 and BaF2 display similar resistivity values of 1.5×10−5 Ωm and 2.4 Ωm, but substantially reduced mobility of 21.7 cm2/Vs and 16.7 cm2/Vs" (Sec. 3.3, p. 8)

**Internal evidence.** Table 2: SrTiO3 mobility 26.66 and BaF2 21.70 cm2/Vs; BaF2 resistivity 2.428e-5 ohm m (the factor 1e-5 is missing). 1.5 and 2.4 differ by 60 %. sigma/(n e) confirms the table values.

**Literature.** None needed beyond the paper.

**Strongest reading.** Both have mobilities three to four times below mica.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2
- **Would settle it:** Correct the sentence.
- **Summary:** Both mobilities and one unit factor in the text disagree with Table 2.

### D-08: Si3N4 transport

**Claim (verbatim).** "with both resistivity and mobility differing by approximately an order of magnitude from those measured for the mica sample" (Sec. 3.3, p. 8)

**Internal evidence.** Resistivity ratio 17.2/1.693 = 10; mobility ratio 83.76/3.55 = 24.

**Literature.** None needed beyond the paper.

**Strongest reading.** Resistivity differs tenfold, mobility more than twentyfold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2
- **Would settle it:** Correct the sentence.
- **Summary:** Mobility differs by a factor of 24.

### D-09: Mobility follows structure

**Claim (verbatim).** "mobility correlates with structural coherence and terrace formation" (Abstract; Secs. 3.3, 4)

**Internal evidence.** Mica (best terraces) has 84 and Si3N4 (porous) 3.6 cm2/Vs. The middle two, SrTiO3 26.7 and BaF2 21.7, differ by 23 % with no uncertainty. One film each; thickness varies from 8 to 16 nm; no numerical measure of coherence.

**Literature.** None needed beyond the paper.

**Alternatives.** Thickness, carrier density, interface scattering and contact or shape errors in porous films also change the apparent mobility.

**Standard practice.** Replicates and a quantitative structural metric (P-8).

**Strongest reading.** The smoothest film has the highest mobility and the most porous the lowest.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2, Fig. 3
- **Would settle it:** Several films per substrate with equal thickness and XRD rocking widths.
- **Summary:** Rank order of four single films, with the middle two not resolved.

### D-10: Grain boundaries limit mobility

**Claim (verbatim).** "These results suggest that grain boundaries and structural disorder play a dominant role in limiting carrier mobility" (Sec. 3.3, p. 9)

**Internal evidence.** The paper's grain sizes are 50-80 nm (SrTiO3), about 100 nm (mica) and 100-200 nm (BaF2, Si3N4). Si3N4, with the largest grains, has 7.5 times lower mobility than SrTiO3 with the smallest.

**Literature.** None needed beyond the paper.

**Alternatives.** Porosity and percolation, thickness, and point-defect scattering.

**Strongest reading.** Porosity or disorder plausibly lowers the Si3N4 value; grain size does not order the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1.3, Table 2
- **Would settle it:** Temperature- and thickness-dependent mobility on films with controlled grain size.
- **Summary:** Grain size does not order the mobilities, so grain boundaries are not shown to dominate.

### D-11: Highest density on SrTiO3 from nucleation defects

**Claim (verbatim).** "The highest carrier density occurs for films on SrTiO3, consistent with defect formation during high-density nucleation" (Abstract; Sec. 3.3)

**Internal evidence.** SrTiO3 has 1.54e20 against 1.18e20 (BaF2) and 1.02e20 (Si3N4): 30-50 % between single films with no uncertainty. Nucleation was not measured on BaF2 or Si3N4, and the normalised density on SrTiO3 is not above mica's (C-06).

**Literature.** None needed beyond the paper.

**Alternatives.** Interface doping from oxygen vacancies or band bending at SrTiO3, thickness error in n, sample-to-sample scatter.

**Strongest reading.** The SrTiO3 film has the largest measured density of the four.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-06
- **Basis:** paper: Table 2, Table 1
- **Would settle it:** Replicate films and density against thickness on each substrate.
- **Summary:** The ranking is measured; the link to nucleation defects is not.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-09
- Registry changes made in this phase: none
