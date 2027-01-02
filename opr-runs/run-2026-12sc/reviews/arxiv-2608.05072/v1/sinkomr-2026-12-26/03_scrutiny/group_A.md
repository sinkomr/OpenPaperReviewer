# Group A

### A-01: most submillimeter MKIDs in one module

**Claim (verbatim).** "the 850 GHz module will have the most submillimeter MKIDs in a single instrument module to date" (Abstract)

**Internal evidence.** A design count of about 38,000; the module is not yet built. The statement is about a planned instrument.

**Literature.** The as-built AMKID camera on APEX has 13,952 detectors at 850 GHz and 3,520 at 350 GHz [C-008]. A later paper of the same collaboration gives 38,088 for the module [C-001].

**Alternatives.** A larger planned or built submillimeter KID module elsewhere; no exhaustive survey was made.

**Standard practice.** A comparison with the closest existing instrument would support the claim; the paper gives none (P-7).

**Strongest reading.** The planned count exceeds the largest comparable KID camera opened in this review.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; C-008; C-001
- **Summary:** Planned count exceeds the AMKID camera; survey not exhaustive.

### A-02: two-octave design adopted

**Check.** Secs. 2.2–2.3 describe coarse tuning by shorted inductor lines and fine tuning by capacitors; the authors' earlier papers describe the same plan [C-005, C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Design is described and has published precursors.

### A-03: absorber unchanged, performance preserved

**Claim (verbatim).** "Since the absorber geometry remains largely unchanged across all pixels, the method preserves consistency in detector optical performance" (Sec. 2.2)

**Internal evidence.** A design argument. No simulation or measurement of absorption for shorted against non-shorted absorbers is shown. The NEP points of Res 3 and Res 4, which appear to be the shorted pair (see C-04), are mostly lower than those of Res 1 and 2 (Fig. 7).

**Literature.** Ref. 13's abstract says the shorting feature is intended to have minimal impact on responsivity and reports preliminary comparisons with simulation [C-006].

**Alternatives.** Shorting changes the current path and kinetic-inductance volume, which can change responsivity and coupling even with the same metal outline. Nothing shown excludes this.

**Standard practice.** A simulated absorption for both variants, or a matched measurement over several detectors of each (P-5).

**Strongest reading.** The design is intended to leave optical coupling unchanged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2; C-006
- **Would settle it:** Simulated and measured optical efficiency of matched shorted and non-shorted detectors.
- **Summary:** Design intent is clear; equality of performance is not shown by it.

### A-04: multilayer process on a 6-inch wafer

**Check.** Stated as a fabrication fact. The cited work demonstrates TiN/Ti/TiN trilayers and superlattices with tunable Tc on 75 mm wafers [C-007]; it predates the 850 GHz programme, so it supports the technique and not the specific seven-layer recipe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine process statement; cited work covers the technique.

### A-05: representative sample

**Claim (verbatim).** "These regions were selected to provide a representative sample of the detectors across as many networks as possible" (Sec. 3)

**Internal evidence.** Fig. 4 shows that three positions of the blackbody are possible. The paper does not say how many positions, networks or resonators were measured optically, or how the four plotted resonators were chosen.

**Literature.** Not applicable.

**Alternatives.** The plotted resonators may be the best behaved; nothing states the selection rule.

**Standard practice.** Number measured, number excluded and selection rule (P-11).

**Strongest reading.** Some regions of the array were illuminated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3, Figs. 4, 6–8
- **Would settle it:** A count of optically measured resonators per network and the rule for choosing those shown.
- **Summary:** Representativeness is asserted with no counts or selection rule.

### A-06: loading reached the expected 70 pW

**Claim (verbatim).** "until we reached our expected loading level, which for 850 GHz is 70 pW on our best observing days" (Sec. 4.2)

**Internal evidence.** Plotted maxima are 66.9 pW for two resonators, 47.5 pW for one and 86.8 pW for one (Figs. 6, 8). Fig. 8 shades 71–110 pW as expected loading; only Res 3 has a point inside it.

**Literature.** The cited Ref. 8 (opened as arXiv:2107.10364v3) gives sensitivities by weather quartile, but its text has no loading in pW [C-003]. Ref. 11 states 70 to 110 pW [C-002].

**Alternatives.** The 70 pW may come from a figure or calculation not found by a text search of Ref. 8.

**Standard practice.** The loading should be sourced or derived (P-3).

**Strongest reading.** Loading reached about 67 pW for some resonators, close to the low end of the expected 70–110 pW.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 8; C-002; C-003
- **Would settle it:** The loading calculation, or the correct reference.
- **Summary:** Most data stop just below the expected range; cited source lacks the number in its text.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
