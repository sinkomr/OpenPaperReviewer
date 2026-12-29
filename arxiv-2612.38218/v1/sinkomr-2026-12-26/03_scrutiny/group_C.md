# Phase 3, group C: band picture and exciton estimate

### C-01: Landau band reentrance accompanies the insulator

**Claim (verbatim).** "accompanied by Landau band reentrant behaviors." (Abstract)

**Internal evidence.** Figs. 2g and 4c are schematics. No Landau-level fit, index analysis or computed spectrum for the interlayer data is given.

**Literature.** Reentrant Landau levels in ZrTe5 have been modelled for in-plane data with field along b [C-006; C-007].

**Alternatives.** The interlayer features could have another origin (see D-06).

**Standard practice.** A level spectrum with fitted parameters compared with the measured extrema (P-26).

**Strongest reading.** Reentrance is known in this material and may affect interlayer transport.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2g, 4c; C-006; C-007
- **Would settle it:** A computed level spectrum that reproduces the interlayer extrema.
- **Summary:** Asserted and sketched, not demonstrated on these data.

### C-02: parabolic dispersion along kz

**Check.** Ref 17 reports conical dispersion in the a-c plane and parabolic dispersion along b, the stacking axis [C-010], matching the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-010
- **Summary:** The cited work says this.

### C-03: Zeeman-driven band crossing

**Claim (verbatim).** "We first turn on the Zeeman energy, which causes the crossing of spin-down conduction and spin-up valence bands" (p. 5)

**Internal evidence.** Schematic only; no gap, g-factor or crossing field is given.

**Literature.** Large g-factors are reported [C-002; C-006]. With a zero-field gap of about 6 meV and g near 27 (published values, not measured here) the crossing field is about 4 T.

**Alternatives.** The reported activation gap is present and grows from 0.4 to 1 T, well below that estimate. This depends on the assumed gap and g.

**Standard practice.** State the parameters and the crossing field.

**Strongest reading.** A crossing is expected in a sufficiently high field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; Fig. 2e; C-002; C-006
- **Would settle it:** The crossing field computed from parameters measured on these crystals.
- **Summary:** Plausible mechanism, not quantified; the gap appears below the estimated crossing.

### C-04: excitonic instability opens a gap

**Claim (verbatim).** "nonlinear interlayer transport suggests that a field-induced excitonic instability opens a gap at the crossings of inverted Landau bands." (Abstract)

**Internal evidence.** The support is a smooth nonlinearity (Fig. 2), an activation gap, and a hydrogen-model estimate (claims C-05, C-06). No sharp threshold, noise, thermodynamic or spectroscopic signature of an excitonic condensate is shown, and no band crossing is located.

**Literature.** Field-induced insulating behaviour in ZrTe5 has been explained by magnetic freeze-out [C-002], and in HfTe5 the high-field nonlinearity has been read as freeze-out and the lower-field one as a density wave [C-004]; thermodynamic and spectroscopic probes on ZrTe5 found no instability [C-008]. The excitonic proposal for HfTe5 rests on a different data set [C-003].

**Alternatives.** Impurity freeze-out with field-assisted carrier release; a density wave; hot-electron heating. The paper discusses only heating, in the SI. None is excluded by what is shown.

**Standard practice.** Nonlinear transport is not specific to an excitonic state. A demonstration would exclude freeze-out (carrier density against field and temperature) and show an order parameter or collective response (P-12, P-13, P-25, P-27).

**Strongest reading.** A field-induced activated interlayer state with nonlinear conduction, of unidentified origin. Even "suggests" asks more of the data: nothing distinguishes the excitonic reading from freeze-out.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2; p. 6; C-002; C-004; C-008
- **Would settle it:** A measurement that separates excitonic order from magnetic freeze-out, for example Hall-derived carrier density on the same crystal.
- **Summary:** The observations do not discriminate an excitonic gap from ordinary mechanisms, and the energy estimate fails.

### C-05: exciton Bohr radius 1 to 3 µm

**Check.** 0.0529 nm x 400 / 0.02 = 1.06 µm and / 0.006 = 3.53 µm, so the arithmetic agrees for the stated reduced mass and dielectric constant. The hydrogen model is applied at zero field although the state discussed is in a strong field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5
- **Summary:** Arithmetic correct for the stated inputs.

### C-06: threshold field energy matches the excitonic gap

**Claim (verbatim).** "the threshold electric field ~1 V/cm corresponds to 0.1~0.3 meV (Fig. 2e), which is roughly consistent with the excitonic gap derived from activation fittings." (p. 6)

**Internal evidence.** 0.1 to 0.3 meV is e x (measured threshold) x (Bohr radius), so it is not an independent binding energy. Using Fig. 2e: at 9 T, 181 V/m x 1.06 to 3.5 µm gives 0.19 to 0.63 meV, against an activation gap of 2.67 meV; at 1 T, 7 V/m gives 0.007 to 0.025 meV against 0.33 meV. The mismatch is a factor of 4 to 50.

**Literature.** The hydrogenic binding energy implied by the paper's own inputs, 13.6 eV x (mu/m0)/400², is 0.5 to 1.7 µeV. A magnetic field raises it; a variational estimate by the reviewer (hydrogen in a strong field, the problem of ref 20, not opened) gives 0.015 to 0.07 meV for 1 to 55 T, still 10 to 100 times below the gaps and below kT at the measurement temperatures. This estimate is a one-body lower bound; a collective excitonic gap is a different quantity, which the paper does not calculate.

**Alternatives.** The order-of-magnitude proximity at one field can arise for any field scale near 1 V/cm.

**Standard practice.** Compute the binding energy independently and compare at each field.

**Strongest reading.** e E a_B reaches a few tenths of meV at the highest field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e; pp. 5-6
- **Would settle it:** An independent binding-energy calculation in field, compared with the gap at each field.
- **Summary:** The paper's own numbers differ by factors of 4 to 50.

### C-07: HfTe5 interlayer transport is metallic

**Claim (verbatim).** "a possible spin-triplet excitonic insulating phase has been reported in HfTe5, however, the interlayer transport exhibits metallic behavior with strong negative magnetoresistance, which differs from the data presented here" (p. 6)

**Internal evidence.** Citation claim for ref 6.

**Literature.** Ref 6 reports negative interlayer magnetoresistance, but states: "the temperature dependence of ρzz reveals the sample is insulating for 𝑇 < 10 K at all measured fields." [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Report the cited result as stated.

**Strongest reading.** The HfTe5 work reports strong negative interlayer magnetoresistance.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; C-003
- **Would settle it:** Correcting the sentence and comparing the two insulating data sets.
- **Summary:** The cited paper reports insulating, not metallic, interlayer resistivity below 10 K.

## Group C summary

Verdicts: Supported 2, Partially Supported 1, Unsupported 2, Contradicted 2. C-04 is used by D-07, E-07, F-01, F-02. No registry changes.
