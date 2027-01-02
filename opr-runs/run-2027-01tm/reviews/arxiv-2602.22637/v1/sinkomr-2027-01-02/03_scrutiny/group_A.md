# Group A: Samples, structure and context

### A-01: Lattice constants

**Check.** Standard lattice constants. Ref. 41 (preprint) tabulates a = 3.81-3.84 Å for Fe1+yTe [C-009]; ref. 42 was not reached [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-009
- **Summary:** Standard values; FeTe value checked in ref. 41 preprint, Sb2Te3 value not opened.

### A-02: Moiré superlattice observed

**Claim (verbatim).** "Scanning tunneling microscopy and spectroscopy (STM/S) measurements reveal a moiré superlattice formed between the hexagonal Te lattice of Sb2Te3 and the square Te lattice of FeTe" (Abstract; Fig. 1e-h)

**Internal evidence.** Fig. 1f shows four peaks inside the six Te Bragg peaks. In the deposited gap maps (Fig. 2h,i data [C-013]) the two non-Bragg wavevectors are at FFT pixels (11,15) and (15,11), and they sum exactly to the Bragg vector (26,26). A difference G_hex − G_square between the two lattices with a 30° relative orientation gives a vector near half the Te Bragg magnitude, which matches.

**Literature.** A long-period structure between FeTe and a (Bi,Sb)2Te3 layer is reported elsewhere [C-002], [C-011].

**Alternatives.** A reconstruction or strain wave inside one layer would give similar STM peaks. The FeTe lattice is not imaged under the same area, so the assignment to the buried square lattice rests on geometry.

**Standard practice.** Registry of the two lattices from measured orientations would be the direct check (P-9). Optional here.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e-h, Fig. 2k,l; C-013
- **Summary:** Non-Bragg peaks are seen and two of them sum to a Bragg vector, as a hexagonal/square difference-vector moiré requires.

### A-03: Sb moiré period

**Check.** From the gap-map peaks (11,15), (15,11) on a 14 nm field, half their difference gives a beat period of 14/2.83 = 4.95 nm (about ±20% at this pixel resolution); 11 × 0.427 = 4.70 nm. √3 × 0.427 = 0.740 nm; the Fig. 2e height profile repeats every 0.76-0.77 nm, a 3-4% scale difference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f; C-013
- **Summary:** Peak positions in the deposited maps give a long period near 4.8 nm, matching 11a2 = 4.7 nm.

### A-04: Gap closes near 12 K

**Claim (verbatim).** "The temperature dependence of the average tunneling spectra g=dI/dV on 1QL Sb2Te3 shows that the superconducting gap closes at T~12K (Fig. 1i), corresponding to the superconducting transition temperature Tc, consistent with the previously reported Tc values" (p. 4)

**Internal evidence.** Fig. 1i shows spectra at 0.3, 4, 8, 12 and 16 K; coherence features are gone at 12 K. The sampling step is 4 K, so closure is located only between 8 and about 12 K.

**Literature.** Ref. 43 reports an onset of 12.3 K but zero resistance at 3.1 K for Sb2Te3/Fe1+yTe [C-004]; ref. 44 reports onset 12.5 K and zero 11.3 K [C-005]. Both were read as preprints.

**Alternatives.** A gap closing locally above the long-range transition (fluctuating pairs) would look the same; the two cited transport values bracket this.

**Standard practice.** Finer temperature steps would be optional.

**Strongest reading.** The claim, with ~12 K read as the gap-closing or onset temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1i; C-004; C-005
- **Summary:** Gap features are gone at 12 K and transport onsets near 12 K are reported; the zero-resistance value can be lower.

### A-05: Different-symmetry moiré called unexplored

**Claim (verbatim).** "Moiré patterns formed between layers of different crystal symmetries … remain unexplored." (Introduction, p. 3)

**Internal evidence.** The sentence is asserted; no search or comparison supports it.

**Literature.** Qin et al. (Nano Lett. 2021) grew single-layer FeTe on Bi2Te3, reported an 8 × 2 superlattice and superconductivity, and called it moiré pattern engineering in a heterostructure [C-002, abstract]. A later study by some of the same group discusses the 8 × 2 moiré of that system [C-014]. This is the same pair of lattice symmetries with the stacking order reversed. The paper does not cite either.

**Alternatives.** The authors may mean moiré patterns that modulate a superconducting order parameter; that narrower statement is not contradicted by these two sources, which report no such modulation.

**Standard practice.** A novelty statement should cite the nearest earlier work (P-13).

**Effect.** The sentence is an introductory novelty statement. No result depends on it, and the abstract claims a demonstration, not priority; correcting it and citing the earlier work leaves every conclusion standing.

**Strongest reading.** Moiré-periodic Cooper-pair modulation between different-symmetry layers had not, as far as this review found, been reported before. The general statement about moiré patterns does not hold.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-014
- **Would settle it:** Citing and distinguishing the FeTe/Bi2Te3 moiré work.
- **Summary:** A 2021 study already reported a moiré pattern with superconductivity between square FeTe and hexagonal Bi2Te3.

### A-06: Epitaxial route to mixed-symmetry moiré

**Claim (verbatim).** "Our work demonstrates an epitaxial strategy for synthesizing moiré superlattices from materials with different crystal symmetries" (Abstract)

**Internal evidence.** Growth conditions are given and both bilayers show the superstructure (Figs. 1e,f, 4a,b).

**Literature.** The same approach appears in earlier FeTe/Bi2Te3 work [C-002]; the sentence claims a demonstration, not priority.

**Alternatives.** None that changes the statement.

**Standard practice.** Reproducibility across growths is not reported (P-10); optional for this sentence.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods, Fig. 1, Fig. 4a,b
- **Summary:** Both bilayers are grown by MBE and show superstructure peaks; that the route is not new is judged under A-05.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
