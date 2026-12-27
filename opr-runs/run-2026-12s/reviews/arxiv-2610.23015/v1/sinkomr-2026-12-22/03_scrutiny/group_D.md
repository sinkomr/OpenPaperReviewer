# Phase 3: Group D: Calculations

### D-01: DFT procedure

**Check.** Routine. The supercell, magnetic configuration, treatment of the Er 4f electrons and the temperature of the Fig. 5 simulation are needed to repeat it (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §II, Fig. 5
- **Summary:** Routine method; supercell, magnetic order and 4f treatment are not stated.

### D-02: DFT supports coupling

**Claim (verbatim).** "Density-functional-theory-based phonon calculations further support the interpretation of CF-phonon coupling in ErFeO3." (Abstract, p. 1)

**Internal evidence.** The calculated TA branch is 5.3, 8.7, 8.9 meV at q = 0.1-0.3 against measured 3.25, 5.75, 7.7 at 300 K (Fig. 2a), differences of 2.1, 3.0 and 1.2 meV; agreement is better at q = 0.4-0.5. The calculated shape has a maximum and dip that the data do not show. Longitudinally, 6.9 meV is calculated where 3.75 is assigned (C-01). A phonon-only calculation supplies uncoupled phonon energies; it can show where crossings might occur, but agreement or disagreement with a CF peak says nothing about a coupling it does not contain.

**Literature.** Demonstrations compare data with a model that includes the magnetoelastic term [C-005].

**Alternatives.** Not applicable.

**Standard practice.** P-17: reproduce the measured phonons first.

**Defence pass.** The paper says only that DFT 'further support[s] the interpretation', and the calculation does place phonons where the CF levels are. That overlap is needed for coupling but is already shown by the measured phonon, and it holds equally with zero coupling, so it adds no support for the interpretation.

**Strongest reading.** DFT indicates that acoustic and optical phonons lie in the 5-14 meV range where the CF levels are.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 4a, 5
- **Would settle it:** A calculation or phenomenological model of the coupled CF-phonon response, with phonon energies matched to the data.
- **Summary:** The calculation contains no CF-phonon coupling and misses measured phonon energies by up to 3 meV.

### D-03: LA intensity falls

**Check.** Fig. 5b shows the acoustic branch saturating the scale at small q and at a few units near |q| = 0.5. Its x axis reads (2+q,0,4+2q) while the text gives (2-q,0,4-2q); the two sides are not equivalent in the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** The simulation shows the lower branch fading strongly toward q = 0.5.

### D-04: 11 meV is the second CF

**Claim (verbatim).** "The excitation observed near 11 meV is therefore most naturally assigned to the second CF transition." (§III.B, p. 9)

**Internal evidence.** The argument is that the LA mode is weak there. Fig. 5b also shows other branches between about 9 and 13.5 meV, including on the negative-q side that matches the text's (2-q,0,4-2q).

**Literature.** A CF level at 13.4 meV at low temperature [C-001] makes a CF contribution near 11-12.5 meV likely.

**Alternatives.** Optical or folded phonon branches. Not excluded by a |Q| or zone comparison.

**Standard practice.** P-14.

**Defence pass.** The claim is already hedged ('most naturally', §III.B, p. 9) and the peak connects to the 300 K CF feature (Fig. 3a). The open branch calls for a caveat; the assignment stands as worded.

**Strongest reading.** The 11 meV peak probably contains the second CF transition; its purity is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; C-001
- **Would settle it:** The |Q| dependence of the 11 meV peak.
- **Summary:** The assignment is plausible from the CF scheme but other calculated phonon intensity near this energy is not excluded.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
