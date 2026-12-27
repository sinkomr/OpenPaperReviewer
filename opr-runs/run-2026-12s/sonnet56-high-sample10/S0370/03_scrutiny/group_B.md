# Group B: Electronic structure and exchange (DFT)

### B-01: YI is the ordered ground state

**Check.** Table S1 gives YI lowest by 1.1 eV per cell. The Supplement's prose pairs YI with X′ on 4c while Table S1 puts Y on 4c, a labelling slip that does not touch the main text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** Table S1 shows YI lowest in energy.

### B-02: ordered phase nearly half-metallic with a semiconducting spin-down channel

**Claim (verbatim).** See registry (Fig. 2(a-c)).

**Internal evidence.** The spin-down DOS at E_F is close to zero (Fig. 2(c)), and the moment 2.96 µB is near the Slater-Pauling value NV − 24 = 3 (P-25) [C-001]. But Fig. 2(b) shows spin-down bands crossing E_F, with hole pockets at Γ reaching about +0.3 eV. That channel is weakly metallic, not semiconducting.

**Alternatives.** None needed; this is a reading of the computed bands.

**Strongest reading.** Nearly half-metallic, with a small spin-down hole pocket.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b,c)
- **Would settle it:** the band edges quoted numerically.
- **Summary:** Spin-down bands cross E_F, so the channel is not semiconducting.

### B-03: disorder destroys half-metallicity

**Claim (verbatim).** See registry (§III.B.1; abstract).

**Internal evidence.** Fig. 2(d-f) shows both spin channels with finite DOS at E_F in the 50% Fe-Ru and Mn-Ge cell. Fig. S3 shows metallic behaviour for 50% Fe-Ru and Fe-Mn cells too. The starting point is "nearly" half-metallic (B-02), a qualification the abstract drops.

**Literature.** Loss of half-metallicity by antisite disorder is a known possibility in Heusler alloys; no source is needed for the computed result itself.

**Alternatives.** The result could depend on the particular periodic arrangement in a 16-atom cell or on the functional. All three disordered cells shown at 50% are metallic, which argues against a single accidental arrangement.

**Standard practice.** An SQS or CPA treatment of random occupation (P-24) [C-004]; optional for this qualitative result.

**Strongest reading.** The claim as written, for the computed cells.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d-f), Fig. S3
- **Summary:** Every 50% cell shown is metallic in both spin channels.

### B-04: Mn-d and Fe-d dominate at E_F

**Claim (verbatim).** See registry (§III.B.1).

**Internal evidence.** Fig. S5 plots only Fe-d and Mn-d. Ru-d and Ge states are not projected, so "predominantly" cannot be judged. For the disordered cells only Fe at 25% and Mn at 50% are shown. The text says PDOS is discussed in the Supplement; it is plotted there and not discussed.

**Alternatives.** Ru 4d states could contribute comparably; nothing shown rules it out.

**Strongest reading.** Fe-d and Mn-d states are present at E_F.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Would settle it:** the Ru-d and Ge projections on the same scale.
- **Summary:** Only Fe and Mn are projected, so dominance over Ru is not shown.

### B-05: gradual transition with disorder

**Check.** Fig. S3 shows the spin-down DOS at E_F growing from 25% to 50% Fe-Ru exchange; for Fe-Mn it is already large at 25%, as the Supplement says. Mn-Ge exchange alone is not tested. The trend holds for the cells shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Summary:** DOS plots show metallicity rising with exchange fraction.

### B-06: couplings used for spin dynamics

**Check.** No spin-dynamics, Monte Carlo or magnon result appears anywhere in the paper or Supplement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §II; Fig. 3; Supplement
- **Would settle it:** the spin-dynamics results, or removal of the sentence.
- **Summary:** The stated spin-dynamics analysis is not reported.

### B-07: FM contributions dominate in the ordered cell

**Claim (verbatim).** See registry (Fig. 3(a)).

**Internal evidence.** Fig. 3(a) shows couplings from about −42 to +53 meV at short range. No neighbour-weighted sum, mean-field TC or Monte Carlo result is given, so dominance cannot be read from a scatter plot. The computed spin-polarised ground state with 2.96 µB shows a net moment, not the sign of the coupling sum.

**Alternatives.** A net moment from ferrimagnetic alignment driven by AFM pairs.

**Standard practice.** Quote J0 per sublattice or a mean-field TC (P-2).

**Strongest reading.** Both signs occur; the largest single values are FM.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** the summed couplings J0 with neighbour multiplicities.
- **Summary:** No weighted sum or TC is given to show FM dominance.

### B-08: Fe-Fe couplings FM and strong

**Claim (verbatim).** See registry (Fig. 3(b)).

**Internal evidence.** The nearest Fe-Fe pairs in the ordered cell are 4.16 Å apart (a/√2), and Fig. 3(b) shows values from about −0.7 to +1.4 meV there. More are positive than negative at the top of the range, but these are small beside the ±50 meV of the total panel, and 4.16 Å is not a direct-exchange distance.

**Alternatives.** Weak indirect exchange of either sign.

**Strongest reading.** Fe-Fe couplings are weak, with a slight FM bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a,b)
- **Would settle it:** the tabulated Fe-Fe couplings and their sum.
- **Summary:** Couplings are about 1 meV, not strong, and of both signs.

### B-09: disorder enhances the overall coupling magnitude

**Claim (verbatim).** See registry (Fig. 3(d-f)).

**Internal evidence.** In the disordered total panel one value near +95 meV (the Fe-Fe pair) stands out; the rest lie within about ±15 meV. The ordered total spans −42 to +53 meV with many points beyond ±15. Mn-Mn couplings do grow (−10.5 to +5.3 meV against ±2.4 meV).

**Alternatives.** The appearance of a short Fe-Fe neighbour after Fe moves to the Ru site, which raises the maximum without raising the typical value.

**Standard practice.** Compare |J| sums or J0 (P-12).

**Strongest reading.** Disorder creates one large Fe-Fe coupling and stronger Mn-Mn couplings; most total couplings shown are smaller than in the ordered cell.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(a,d,f)
- **Would settle it:** summed couplings for both cells.
- **Summary:** Only Mn-Mn and one Fe-Fe pair grow; the rest of the total shrinks.

### B-10: stronger ferromagnetic ordering in the disordered cell

**Claim (verbatim).** See registry (§III.B.2).

**Internal evidence.** "Predominantly positive" is judged by eye from Fig. 3(d). Ordering strength needs the multiplicity-weighted sum or a TC estimate, and neither is given for either cell. The visual excess rests largely on one Fe-Fe value in one periodic arrangement.

**Alternatives.** Stronger disorder-induced AFM Mn-Mn pairs could lower the net ordering scale.

**Standard practice.** Mean-field or Monte Carlo TC on random-alloy cells (P-24).

**Strongest reading.** One strong FM Fe-Fe coupling appears on disorder.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d-f)
- **Would settle it:** TC from Monte Carlo for both cells.
- **Summary:** No ordering temperature or coupling sum supports "stronger" ordering.

### B-11: disorder leads to competing FM and AFM couplings

**Claim (verbatim).** See registry (abstract).

**Internal evidence.** Fig. 3 shows that disorder changes the couplings. It does not create the competition: the text itself says the ordered phase "exhibit[s] competing ferromagnetic (FM) and antiferromagnetic (AFM) couplings", and Fig. 3(a-c) shows both signs. Disorder adds larger AFM Mn-Mn pairs and a large FM Fe-Fe pair. Fe-Mn couplings, which the methods single out, are never shown separately, and only one disordered arrangement is used (P-24).

**Literature.** An SQS treatment would represent random occupation better than a small swapped cell [C-004].

**Alternatives.** Competition intrinsic to the ordered compound.

**Standard practice.** Report per-pair sums for ordered and disordered cells and more than one disorder arrangement.

**Strongest reading.** Antisite disorder redistributes couplings and strengthens some AFM and FM pairs in a compound that already has both signs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §III.B.2, Fig. 3(a-f)
- **Would settle it:** a frustration measure (sum of AFM against FM weight) for both cells.
- **Summary:** Competition already exists in the ordered cell; disorder modifies it.

### B-12: disordered Mn-Mn couplings, AFM near and FM far

**Claim (verbatim).** See registry (Fig. 3(f)).

**Internal evidence.** At about 2.95 Å the values are AFM (to −10.5 meV), but at about 3.15 Å FM values reach +5.3 meV, and at about 4.5 Å AFM values reach −10 meV. Beyond 6 Å both signs occur with |J| below 2 meV.

**Alternatives.** Not applicable.

**Strongest reading.** The largest short-range Mn-Mn couplings are AFM; no clean near/far sign rule is seen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(f)
- **Would settle it:** shell-summed Mn-Mn couplings.
- **Summary:** Large AFM values also occur at 4.5 Å, so the range rule is oversimplified.

### B-13: Fe moment turns from antiparallel to ferromagnetic

**Claim (verbatim).** See registry (Fig. 7(a)).

**Internal evidence.** Fig. 7(a) draws the ordered Fe moment at about −0.07 µB. Table S2 gives +0.149 µB for the same ordered YI cell, parallel to Mn, and its four moments sum to 2.95, matching the quoted 2.96 within rounding. The disordered Fe moment (about 2.2 µB) is large in the figure either way (P-11).

**Alternatives.** A sign or normalisation slip in the figure or the table.

**Strongest reading.** The Fe moment is small in the ordered cell and large and positive in the disordered one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S2, Fig. 7(a)
- **Would settle it:** the atom-resolved output for the ordered cell.
- **Summary:** Table S2 has the ordered Fe moment parallel, not antiparallel.

### B-14: disorder raises the total moment

**Check.** Fig. 7(a) gives 2.96 (ordered), 3.02 (25%) and 5.77 µB/f.u. (50%). One arrangement per concentration (P-24); Fig. S4 shows the size depends on which pair is exchanged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a), Fig. S4
- **Summary:** Computed totals rise from 2.96 to 5.77 for the chosen cells.

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-11, B-14
- Registry changes made in this phase: none
