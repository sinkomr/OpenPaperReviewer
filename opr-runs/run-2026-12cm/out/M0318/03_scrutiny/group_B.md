# Phase 3: Group B: Biexciton binding energies

### B-01: Zero crossing gives the biexciton energy

**Check.** All four curves in Fig. 1(e) change sign. The method is the one of ref. [36], which also reports the crossing to be independent of pump intensity [C-001]. The pump bandwidth of 0.8-3 nm (p. 10) is several meV wide at these wavelengths and how the crossing and its error are computed is not stated; this is noted under Methods.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Sign change is seen and the method follows the group's earlier work and standard theory.

### B-02: WS2 1s-1s biexciton

**Claim (verbatim).** "For WS2 we extract a 1s-1s BX binding energy of (18.6±0.6) meV." (p. 2)

**Internal evidence and literature.** Interpolating between the points at about (17.5 meV, +63) and (19.6 meV, -55) meV/(GW/cm2) gives 18.6 meV, as quoted. The procedure behind the 0.6 meV is not stated. It is one device.

**Alternatives.** A sign change from competing terms would not sit exactly at the biexciton energy; the model used in [36] places it there.

**Standard practice.** Checklist items P-2, P-9, P-11, P-13; answers are in 05_methods.md.

**Strongest reading.** The crossing is at 18.6 meV to within about the quoted error for this device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Linear interpolation of Fig. 1(e) reproduces 18.6 meV.

### B-03: MoS2 1s-1s biexciton

**Claim (verbatim).** "For MoS2 we measure a 1s-1s BX binding energy of (21.9 ± 1.4) meV." (p. 2)

**Internal evidence and literature.** In D1 the signal is close to zero from about 22 to 23.5 meV and the point at 21.9 meV has a large error bar. D2 (Fig. S10) crosses at about 22.8 meV by linear interpolation. The difference of 0.9 meV is within the quoted 1.4 meV. Table I takes D1 only, as SM VII B states.

**Alternatives.** Slow redshift from the incoherent signal could move the crossing; agreement of two devices limits this to about 1 meV.

**Standard practice.** Checklist items P-9, P-11, P-13; answers are in 05_methods.md.

**Strongest reading.** The crossing is at 22 meV within 1.4 meV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** D1 value is reproduced, and the second device crosses zero near 22.8 meV.

### B-04: WS2 2s-1s biexciton

**Claim (verbatim).** "Notably, WS2 also hosts a 2s-1s BX with a binding energy of (25.1 ± 0.5) meV." (p. 2)

**Internal evidence and literature.** Interpolation between about (24.6 meV, +44) and (25.4 meV, -21) gives 25.1 meV. The identification as a bound state rests on the sign change, the same signature used for 1s-1s and in [36] [C-001]. One device.

**Alternatives.** A second resonance in the pump-driven transition would give the same signature; the paper offers no other probe of the state.

**Standard practice.** Checklist items P-9, P-11, P-13; answers are in 05_methods.md.

**Strongest reading.** A sign change of the 2s shift at 25.1 meV, consistent with a 2s-1s biexciton.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Sign change between 24.6 and 25.4 meV reproduces the value.

### B-05: MoS2 2s-1s biexciton

**Claim (verbatim).** "For the 2s-1s BX, we obtain a binding energy of (29.7 ± 1.0) meV" (p. 2)

**Internal evidence and literature.** D1 changes sign near 29.6 meV; the central point has an error of about 7 meV/(GW/cm2) but its neighbours are clearly of opposite sign. D2 (Fig. S10) crosses near 28.5 meV, 1.2 meV lower, comparable to the quoted error of 1.0 meV.

**Alternatives.** Model-dependent separation of the incoherent signal; the D1-D2 spread bounds its effect at about 1 meV.

**Standard practice.** Checklist items P-9, P-11, P-13; answers are in 05_methods.md.

**Strongest reading.** The crossing lies at about 28.5-30 meV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** D1 crossing reproduces 29.7 meV; D2 gives about 28.5 meV.

### B-06: Drift does not spoil the MoS2 crossing

**Claim (verbatim).** "Fortunately, this gradual redshift can be easily separated during data analysis (see SM), so that the determination of the BX binding energy remains reliable." (p. 2)

**Internal evidence and literature.** SM VI C gives the model (coherent Gaussian, step and heating ramp). The only fits shown (Fig. S8) are co-circular by the captions of the main examples; no fit is shown for a cross-circular trace near the crossing, where the coherent amplitude is near zero and the drift dominates (Fig. 1(d)). The two devices agree to about 1 meV.

**Alternatives.** The extracted zero could depend on the background form.

**Standard practice.** Checklist items P-7; answers are in 05_methods.md.

**Strongest reading.** The crossing is reproducible to about 1 meV between two devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d); SM VI C; Fig. S10
- **Would settle it:** Show cross-circular fits next to the crossing and the crossing obtained with an alternative background model.
- **Summary:** Reliable at about the 1 meV level shown by the two devices; no cross-circular fit is shown.

### B-07: Two MoS2 devices agree in cross-circular

**Claim (verbatim).** "Comparing the cross-circular detuning dependence of MoS2 D1 and D2 we observe an excellent agreement between both devices [Fig. S10]." (SM VII B)

**Internal evidence and literature.** Read from Fig. S10: D2 crosses at about 22.8 meV (1s) and 28.5 meV (2s), against 21.9 and 29.7 for D1; the D2 2s point at 32.5 meV rises back above the one at 30.7 meV. The differences are of the size of the quoted uncertainties.

**Alternatives.** Sparser detuning steps in D2.

**Standard practice.** Checklist items P-9, P-10; answers are in 05_methods.md.

**Strongest reading.** The devices agree to about 1 meV in both crossings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S10
- **Would settle it:** Quote binding energies and uncertainties for D2 as for D1.
- **Summary:** Curves agree closely over most points but crossings differ by about 1 meV.

### B-08: Bright-bright intervalley biexciton

**Check.** Pump and probe are cross-circular and couple only to bright excitons in opposite valleys (p. 1-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from valley selection rules with circular pump and probe.

### B-09: First WS2 1s-1s value in a gated encapsulated device

**Claim (verbatim).** "To our knowledge this is the first report of the 1s-1s BX binding energy in a charge-controlled and h-BN encapsulated device." (p. 2)

**Internal evidence and literature.** One web search on 2026-12-26 returned no earlier such value; ref. [44] used WS2 on SiO2 [C-003]. A search cannot establish absence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** One search found no earlier report; absence cannot be shown.

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
