# Phase 3: group D, Electronic structure calculations and Fermi level

### D-01: f in valence leaves bands near E_F unchanged

**Check.** Blue and pink bands in Fig. 4b follow each other near E_F, with small offsets of the conduction bands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Fig. 4b shows the two sets of bands nearly coinciding near E_F.

### D-02: Eu 4f position reproduced

**Check.** Read from a 600 dpi crop, the Eu 4f peak in Fig. 4a is at 0.85 ± 0.3 eV below zero. The calculated f bands in Fig. 4b span about 1.5 to 2.1 eV, and the text quotes both 1.5 and 1.75 eV. The energy calibration of the core-level scan is not described, so the reading carries that caveat. The states near E_F are little affected (D-01).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 4b; paper: Sec. IV
- **Would settle it:** A calibrated valence-band spectrum with the 4f peak position, compared with the calculation.
- **Summary:** The measured 4f peak sits near 0.85 eV binding energy, while the calculated f bands lie at about 1.5 to 2.1 eV.

### D-03: Bi p spin-orbit strength

**Check.** The paper gives 165 meV for Bi p states. The standard bulk Bi 6p spin-orbit parameter is 1.5 eV [C-011]. The number appears not to enter the DFT calculation, which treats spin-orbit coupling self-consistently, so results are unaffected; how it was obtained is not said.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-011
- **Would settle it:** Say how the values were obtained, or correct them.
- **Summary:** The Bi 6p spin-orbit constant is about 1.5 eV, roughly nine times the value stated.

### D-04: Gap survives spin-orbit coupling

**Claim (verbatim).** "precise calculations show that the gap does not close [see inset in Fig. 7(b)]; instead, it decreases from 316 meV to 13 meV" (Sec. IV B, p. 7)

**Internal evidence.** Fig. S1 and Fig. 4b show the gap shrinking to nearly zero with SOC, and the Fig. 7 inset shows about 13 meV. No k-mesh or cutoff convergence is reported at the meV scale.

**Literature.** Ref. 17, with GGA+U and U = 6 eV, finds that the gap disappears with SOC [C-005]. HSE06 gives a gap of about 0.5 eV [C-001], and a later preprint about 0.24 eV [C-007].

**Alternatives.** The size and sign of a meV-scale gap depend on functional, U, lattice constant (here 1.6% expanded) and numerics.

**Standard practice.** Convergence and functional tests (P-18).

**Strongest reading.** In the PBE+U calculation described, a direct gap of about 13 meV remains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 inset; paper: Fig. S1; C-005; C-001; C-007
- **Would settle it:** Convergence data and a hybrid-functional calculation.
- **Summary:** This holds within PBE+U with these settings; no convergence or functional test shows that a 13 meV gap is robust.

### D-05: SOC labels in Fig. 7

**Check.** Fig. 7's panel labelled 'w/ SOC' has a gap of about 0.32 eV at Γ; the panel labelled 'w/o SOC' nearly closes (13 meV inset) and has Bi p weight at the conduction-band bottom. Fig. S1 and Fig. 4b show the opposite: the calculation with SOC nearly closes. The labels in Fig. 7 appear swapped. The text also points to an inset in 'Fig. 7(b)', a panel letter the figure lacks.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7; paper: Fig. S1; paper: Fig. 4b
- **Would settle it:** Swap the labels.
- **Summary:** The panel labels are reversed relative to Figs. 4b and S1 and to the 316 to 13 meV statement.

### D-06: SOC-induced band inversion

**Claim (verbatim).** "associated with SOC-induced band inversion at the Γ point, visible in Fig. 7" (Sec. V, p. 7)

**Internal evidence.** With the labels corrected (D-05), Bi p weight appears at the conduction-band bottom when SOC is on. This is a property of the PBE+U calculation only.

**Literature.** Ref. 23, cited by the paper for its Hall data, used HSE06+U and found a direct gap of about 0.5 eV in the A-type antiferromagnetic state, describing a simple semiconducting structure; it reports no topological invariant [C-001]. A later preprint finds GGA non-trivial but HSE trivial for this compound [C-007]. In the related EuCd2As2 a predicted semimetal proved to be a semiconductor [C-012].

**Alternatives.** The inversion may be the known GGA tendency to close gaps. Nothing in the paper excludes this.

**Standard practice.** A beyond-GGA check where the gap is meV-scale (P-18).

**Strongest reading.** PBE+U with the stated U predicts Bi p weight in the lowest conduction state at Γ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-001; C-007; C-012
- **Would settle it:** HSE or GW calculation for this structure, or ARPES of the unoccupied states after electron doping.
- **Summary:** The inversion is shown only within PBE+U; Ref. 23's hybrid calculation gives a 0.5 eV gap, and a later preprint finds HSE trivial.

### D-07: Experimental E_F shift

**Claim (verbatim).** "the experimental Fermi level is shifted by approximately 0.1 eV relative to the theoretical value" (Sec. IV B, p. 7)

**Internal evidence.** The calculated map at E_F is a point while the measured ring has a radius near 0.12 1/Å; calculated contours reach that size around 0.1 to 0.2 eV below the calculated E_F (Fig. 5). No uncertainty or fit is given.

**Literature.** Quantum oscillations place E_F about 0.1 eV below the top of the calculated HSE06 valence band (about 60 meV below the Dirac-like crossing in the antiferromagnetic state) [C-001].

**Alternatives.** Surface band bending could add to the bulk hole doping; the agreement with a bulk probe argues it is not the main effect.

**Standard practice.** A quantitative fit of the dispersion would sharpen the value. (P-14)

**Strongest reading.** The claim as written, as an estimate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-001
- **Summary:** The measured hole pocket needs a shift of this order, and quantum oscillations give a similar value.

### D-08: Same discrepancy in EuCd2As2 and EuZn2As2

**Check.** Refs. 6, 10 and 53 were opened and study EuCd2As2 without mentioning EuZn2As2 [C-016], [C-017], [C-018]; Ref. 9's title likewise names EuCd2As2, and only its record was confirmed [C-019].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-016; C-017; C-018
- **Would settle it:** Add a source for EuZn2As2 or remove it.
- **Summary:** The four cited works concern EuCd2As2; none is about EuZn2As2.

### D-09: Orbital character of band edges

**Check.** Fig. 7 shows Bi p in the valence bands and Eu d with Mg s in most of the conduction bands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** The orbital projections show this away from the inverted region.

### D-10: Earlier study says gap closes

**Check.** The publisher's page was refused by this session's network and no open copy was found [C-015]. A search-result summary describes a semimetal transition driven by SOC, which is not a verification.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-015
- **Would settle it:** The full text of Ref. 22.
- **Summary:** The cited article could not be opened in this run.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
