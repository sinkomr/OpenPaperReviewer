# Group C: Macroscopic edge and bulk transport

### C-01: Coincident local and nonlocal maxima

**Claim (verbatim).** "the positions of local and non-local maxima occur at identical gate voltages, confirming a consistent transport regime." (Sec. III, p. 8)

Fig. 3a plots the peak resistances against VBG, not the VTG at which each peak occurs, and no trace pair is shown for bar 1. For the second bar, Fig. S5 plots all 45 configurations, local and nonlocal, against top-gate voltage at VBG = 12 V, and their extrema line up. Earlier work on a similar device also shows coincidence [C-001]. Narrower statement: coincidence is visible for the second bar at one back-gate voltage; it is not shown for bar 1 across VBG.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Fig. S5; C-001
- **Would settle it:** Overlaid R03,12 and R15,24 versus VTG at several VBG.
- **Summary:** Coincidence is visible only for the second bar at 12 V, not for bar 1.

### C-02: Insulating bulk

**Claim (verbatim).** "Over the full investigated range, the bulk resistivity remains in the MΩ regime and increases further toward negative VBG, demonstrating a highly insulating bulk" (Sec. III, pp. 8-9; abstract; Fig. 3b, S6, S7)

Bar 1 gives ρbulk ≥ 0.75 MΩ (Fig. 3b); bar 2 gives at least 5 MΩ from a fit to 45 geometries (Figs. S5, S7), with the method published [C-006]. The qualitative conclusion is robust: the nonlocal signal, which bulk conduction suppresses, stays finite, and the local peak equals the edge-only value ρedge·L/2.

Limits: bar 1 fits two parameters to two maxima, so there is no goodness of fit; no uncertainties are given; bar 1 gives mostly 1-2 MΩ at 0 V and above, while bar 2 is quoted as at least 5 MΩ. None changes 'MΩ, insulating'.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; Figs. S5-S7; C-006
- **Summary:** Two devices give bulk sheet resistance of order a MΩ or more against a few kΩ/µm edges.

### C-03: Constant edge resistivity

**Claim (verbatim).** "the edge resistivity remains constant at approximately 9 kΩ/µm over a broad gate range from VBG = −10 V to +2 V" (Sec. III, p. 9; abstract; Fig. 3b)

Fig. 3b gives 8.7-9.6 kΩ/µm from -10 to +2 V. Independent check (calculation): for edge-dominated symmetric local current, ρedge ≈ 2·R03,12/L with L = 70 µm; Fig. 3a's 305-320 kΩ gives 8.7-9.1 kΩ/µm, and 240 kΩ at +10 V gives 6.9 against 7.0 plotted. So the extraction is close to a rescaled raw measurement at most voltages. Near +1 to +2 V it is not: the raw local resistance falls from about 310 to 280 kΩ (8.0 kΩ/µm by 2·R/L at +2 V) and the fit, with its smallest ρbulk there, assigns the difference to bulk shunting and keeps ρedge at 9.0. The upper end of the constant range therefore rests on the two-point bulk fit. No uncertainties are given; the flatness is clear without them. Constancy is an observation about the edges and does not by itself identify them as helical.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** Fig. 3b is flat within about ±5 %; the raw local resistance agrees except near +1 to +2 V.

### C-04: Compatible with helical edges, λ ≈ 3 µm

**Claim (verbatim).** "compatible with helical edge transport with a backscattering length 𝜆 ≃3 µm" (Sec. III, p. 9)

(25.8 kΩ)/(9 kΩ/µm) = 2.9 µm (calculation). The statement is one of compatibility, which holds; resistive trivial edges would also be compatible (see D-02). This λ bears directly on D-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** h/e² divided by 9 kΩ/µm is 2.9 µm; the wording claims only compatibility.

### C-05: λ previously observed

**Claim (verbatim).** "a backscattering length 𝜆 ≃3 µm as previously observed [9, 37]" (Sec. III, p. 9)

Ref. [9] is a magnetotransport study of coexisting electrons and holes in Mn-doped InAs/GaSb; its abstract reports no edge transport [C-002]. Ref. [37] is a density-functional study of point defects in GaSb and InSb; the preprint full text gives no edge backscattering length [C-003]. Similar lengths do exist elsewhere: about 5 µm in [59] and 4.7 µm in [21] [C-006, C-001], so the numbering is probably wrong. The Crossref reference list of the published version has the same two works as entries 9 and 37; its text was not read.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Would settle it:** Replace with the works that measured λ, and state their values.
- **Summary:** Neither cited work reports an edge backscattering length.

### C-06: Decrease is not bulk or loss of phase

**Claim (verbatim).** "this reduction cannot originate from bulk conduction or a collapse of the topological phase." (Sec. III, p. 9)

Bulk conduction is excluded: ρbulk stays near 1 MΩ and the symmetric local signal is insensitive to it. The second half rests on Fig. 2, where a finite activation gap persists; an activation gap does not distinguish inverted from normal ordering. The calculation and the van Hove features make persistence of inversion plausible. Narrower statement: the reduction is not from bulk conduction and the gap does not close.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Fig. 2c
- **Would settle it:** Band calculation at the fields of each VBG, or an in-plane-field test across the range.
- **Summary:** Bulk is excluded; a finite gap does not by itself show the phase stays topological.

### C-07: Consistent with trivial n-type edges

**Claim (verbatim).** "following Nguyen et al. [31], this behavior is consistent with the gradual population of trivial n-type edge channels" (Sec. III, p. 9)

Ref. [31] finds trivial edge conduction of n-type that rises with more positive gate bias [C-009]. The observed falling ρedge at positive VBG is consistent with that. Consistency does not select this over a gate-dependent λ (C-09).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-009; paper: Fig. 3b
- **Summary:** The cited work reports gate-dependent n-type trivial edge conduction; the wording is consistency only.

### C-08: Abrupt onset argues against λ change

**Claim (verbatim).** "The abrupt onset of this decrease further argues against an alternative explanation based on changes in the phase coherence length" (Sec. III, p. 9)

Fig. 3b reads 9.0, 8.5, 8.6, 8.35, 8.3, 8.0, 7.5, 7.0 kΩ/µm from +2 to +9 V. There is a change of slope at +2 V, which can fairly be called the onset, followed by a fall spread over 7 V; the preceding sentences say ρedge 'decreases continuously'. The raw resistance in Fig. 3a already starts to fall near +0.5 V, so the position and sharpness of the onset depend partly on the fit. The paper's contrast with a length that 'varies continuously' needs the shape to tell the two apart. A gate-dependent coherence length with a similar shape has been reported in InAs/GaInSb bilayers, rising from about 6 to 11 µm as the back gate goes from 4 to 0 V [C-005]. So the shape does not discriminate, and the argument is not established. Ref. [60]'s abstract, the only part read, concerns gate training and does not settle what it is cited for [C-008].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; p. 9 "decreases continuously"; C-005
- **Would settle it:** Length-dependent measurements at several VBG, separating λ(VBG) from an added channel.
- **Summary:** A change of slope followed by a gradual fall does not exclude a gate-dependent coherence length.

### C-09: Macroscopic decrease is from parasitic channels

**Claim (verbatim).** "the observed reduction of ρedge arises primarily from the activation of parasitic edge channels, while the helical channels remain mostly unaffected." (Sec. III, p. 9)

In a bar 70 µm long the edge resistance is set by ρedge = (h/e²)/λ_eff. A 22 % fall in ρedge is equally a 28 % longer λ or an added parallel channel (calculation). The only argument offered against the former is C-08, which does not hold; λ is known to be gate-tunable in a related system [C-005]. The microscopic bar does show an added channel above +7.5 V (D-05), but it is flat from +2 to +7 V, where ρedge of bar 1 has already fallen from 9 to 8 kΩ/µm. That is what a changing λ would do in a long device while a short one stays quantized, provided λ stays above its length; the onsets also differ between devices (E-02), so this is not decisive either way. **Defence.** The authors can reply that the microscopic bars fall below h/2e² at high VBG, which a change of coherence length cannot produce and added conduction can (Fig. 4, p. 10; SM p. 24), and that the fall in the second bar at 12 V would need an unlikely jump in λ (SM p. 23). This shows that parasitic conduction sets in at the highest VBG. Narrower statement: parasitic edge conduction is present at the highest back-gate voltages, and the fall in the large bar is consistent with it (C-07); that it is the primary cause of the fall from +2 V upward is not established. The paper's conclusion that parasitic contributions emerge beyond a threshold stands on Fig. 4, so the gap calls for a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Fig. 4; SM pp. 23-24; C-005
- **Would settle it:** ρedge versus VBG on two or more lengths on one chip, long and short, measured in the same cool-down.
- **Summary:** Added conduction is shown at high VBG in small bars; its primacy in the large bar is not.

### C-10: Second macroscopic bar reproduces

**Claim (verbatim).** "The same qualitative electric-field dependence is reproduced in a second macroscopic device (see Fig. S7 of the Supplemental Material [49])" (Sec. III, p. 9; SM pp. 22-24)

Fig. S7 has four points (-6, 0, 6, 12 V): ρedge 8.2, 7.4, 7.2, 3.7 kΩ/µm. A drop at 12 V is clear. The onset lies anywhere between 6 and 12 V (bar 1: about +2 V), and ρedge falls 13 % between -6 and 6 V. The caption says roughly constant at 7 kΩ/µm 'Between VBG = -10 V to +6 V' with no -10 V point. The text gives Ge about 200 µS·µm for -6 to 6 V and λ from 6 to 8 µm, while Fig. S7 implies 122-139 µS·µm, and λ = 3.6 µm rising to 7.0 µm (calculation). Narrower statement: a second bar also shows lower ρedge at the highest VBG.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S6, S7; SM pp. 22-23
- **Would settle it:** Reconciled values and fits at intermediate voltages.
- **Summary:** A drop at high VBG recurs, but from four voltages and with inconsistent quoted numbers.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
