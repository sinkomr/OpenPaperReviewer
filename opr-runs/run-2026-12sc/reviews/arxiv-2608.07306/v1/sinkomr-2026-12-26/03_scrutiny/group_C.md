# Group C

### C-01: Step 1 in expected range

**Check.** Median 5.3e5 (range 3.4e4 to 1.2e6). Barends et al. report about 2.5e5 to 5e5 at single-photon level for NbTiN on Si [C-007]; Kroll et al. cite demonstrations above 1e6 [C-008]. The 35-fold range in Step 1 is not discussed and weakens it as a baseline (see C-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; C-007
- **Summary:** A median of 5e5 is within reported NbTiN values, although the spread is very wide.

### C-02: Au lowers Q

**Check.** Medians 5.3e5 to 2.0e5. The Step 2 box (1.45e5 to 2.2e5) lies almost wholly within Step 1's (1.55e5 to 9.7e5); only its lower edge is slightly below, so 'clear' rests on the medians. The much larger jump on Au removal (C-07) is the clearer evidence that the Au stack is lossy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Would settle it:** Same-wafer split with and without Au, with per-chip values.
- **Summary:** The median falls by about 2.7, but the Step 2 interquartile range lies almost wholly within that of Step 1.

### C-03: cited report on in-situ Au

**Claim (verbatim).** "Recent works have demonstrated that Au-encapsulated superconducting resonators may improve the quality factors when deposition in-situ with the base layer" (Sec. III, p. 4)

**Internal evidence.** The sentence cites [30] only.

**Literature.** Chang et al. report that they 'do not observe an improvement in the surface TLS loss' with Au encapsulation and find a slightly higher loss tangent than bare Ta [C-003, arXiv v1 read]. Bal et al. report longer qubit T1 with Au-capped Nb [C-004], but their Au was deposited ex situ, after Ar-ion milling in a separate evaporator, so it does not show a benefit of in-situ Au either.

**Alternatives.** Not applicable to a citation claim.

**Standard practice.** P-6.

**Strongest reading.** Noble-metal capping has improved Nb qubit T1 in other work (not with in-situ Au); the cited resonator study found encapsulation preserves high Q but does not improve on bare Ta.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004
- **Would settle it:** Cite a source that reports an improvement in resonators, or restate.
- **Summary:** The only cited paper found no improvement from in-situ Au; the gain a neighbouring reference reports for qubits used ex-situ Au.

### C-04: Step 3 comparable to Step 2

**Check.** Read from the 400 dpi crop; the boxes overlap almost completely (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3f
- **Summary:** Medians of Steps 2, 3 lower and 3 upper are 2.0, 1.7 and 1.85 times 1e5 with overlapping boxes.

### C-05: no added resistive loss

**Claim (verbatim).** "the electroplating process does not cause additional resistive losses at this level, in contrast to prior work on evaporated indium bumps" (Sec. III, p. 4)

**Internal evidence.** Step 3 upper resonators carry their current through a bump at the shorted end. For a quarter-wave resonator with series resistance R at the short, Q = pi Z0/(4R). The medians differ by about 4e-7 in 1/Q, within the spread; taking 3e-6 as a conservative detectable change and Z0 = 50 ohm (assumed) gives R below about 1e-4 ohm (calculation, order of magnitude). 'At this level' is the right qualifier: an added loss of 1e-6, the size of the qubit's total, would not be seen.

**Literature.** Rosenberg et al. measured 0.1 to 0.5 mohm for evaporated bumps with their under-bump metal [C-001]; Granel et al. suggest resistive loss at a single evaporated bump [C-002]. The contrast is fair as a statement about those results; neither attributes the loss to evaporation itself.

**Alternatives.** The Au loss could hide a smaller bump loss, which the qualifier covers.

**Standard practice.** P-11: no DC chain measurement of the plated bumps is reported.

**Strongest reading.** Plating and bumps add no loss detectable above the Au-limited floor of about 2e5.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; C-001
- **Summary:** Bump-shorted resonators match Step 2, which bounds added series resistance to roughly 0.1 milliohm at this floor.

### C-06: qubit-chip resonators comparable

**Check.** Matches Fig. 3f and the resonator mean line in Fig. 2 (about 1.5e5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3f
- **Summary:** Median 1.75e5 lies with Steps 2 and 3.

### C-07: Au removal raises Q

**Check.** All Au-removed values (1.55e6 to 3.1e6) lie far above all Step 2 values. The number of resonators and chips etched is not stated (P-7), which does not affect an effect of this size.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3f
- **Summary:** The median rises about 14-fold, from 2.0e5 to 2.8e6.

### C-08: Au-covered MA interface dominant

**Claim (verbatim).** "This improvement indicates that the Au-covered metal-air interface is the dominant limiting interface in the Step 2 devices." (Sec. III, p. 4)

**Internal evidence.** The Au etch changes three things at once. The Au was deposited after air exposure without cleaning (App. A), so a buried NbTiN oxide or weakly coupled interface is present. Fig. 3f shows that the Au stack dominates loss; it does not show which part.

**Literature.** Chang et al. note that an encapsulating normal metal can add loss if it is not fully proximitized [C-003]; their in-situ films were proximitized, unlike what an ex-situ interface may give.

**Alternatives.** (i) Ohmic loss from microwave current in a poorly proximitized Au film; (ii) loss in the NbTiN/Au interface oxide; (iii) contamination from resist and etch on the Au surface. Nothing in the paper separates these from a lossy metal-air layer. D-05 shows the metal-air picture needs a loss tangent near 1, which favours a conductive mechanism (speculation).

**Standard practice.** P-3, P-9: a geometry or thickness series and power or temperature dependence would discriminate.

**Strongest reading.** The ex-situ Au film, including its interfaces, is the dominant loss in the Step 2 resonators.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; App. A; C-003
- **Would settle it:** Vary Au thickness at fixed geometry, or vary gap width (electric participation) and centre-width (current participation) on Au-covered resonators; or compare in-situ with ex-situ Au.
- **Summary:** Removing Au removes the surface, the metal film and the buried NbTiN/Au interface together.

### C-09: loss at or near the exposed surface

**Check.** Same confound as C-08: the exposed surface is not separated from the bulk of the 5 nm film or its lower interface. The narrower statement, that depositing Au introduces the dominant loss, is shown (P-3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; App. A
- **Would settle it:** Au thickness series with fixed geometry.
- **Summary:** The data locate the loss in the Au stack, not at its exposed surface.

### C-10: impurities as cause

**Check.** The text offers no analysis of the Au film. 'Most likely' marks it as a guess; a weakly proximitized normal metal is at least as ordinary an explanation [C-003].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 4
- **Would settle it:** Compositional analysis (SIMS, XPS) of the film, or a high-purity in-situ comparison.
- **Summary:** No measurement of impurities is reported.

### C-11: Au protects the NbTiN

**Check.** Medians 2.8e6 against 5.3e5, and the Au-removed minimum (1.55e6) exceeds the Step 1 maximum (1.2e6). The Au-removed chips also see an extra iodide wet etch that could clean surfaces; the paper does not separate that from protection (P-3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Would settle it:** Side-by-side chips from one wafer with identical etching, with and without the Au deposit and strip.
- **Summary:** Au-removed resonators do exceed bare ones, but the two sets differ in process history and Step 1 is very scattered.

### C-12: photon range relevant to qubits

**Check.** Two-level-system loss can be partly saturated at these powers. With Au-covered Q near 2e5 the effect on the conclusions is probably small (speculation); the fit model is not given either (P-9).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 4; C-005
- **Would settle it:** Qi against photon number down to about one photon.
- **Summary:** 10 to 100 photons is above the single-photon level at which qubits operate, and no power sweep is shown.

### C-13: resonators below qubits

**Check.** Every qubit mean exceeds every Au-covered resonator value in Fig. 3f (maximum 3.2e5), although parts of the qubit histograms overlap the resonator range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3f, Table I
- **Summary:** Resonator median near 2e5 against qubit values of 0.56 to 1.40 million.

## Group C summary

- Verdicts: 6 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07, C-08
- Registry changes made in this phase: splits or merges, or none: none
