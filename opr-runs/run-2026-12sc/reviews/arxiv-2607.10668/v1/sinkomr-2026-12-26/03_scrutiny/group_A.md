# Group A: Cell design and measurement

### A-01: multiple junctions to 15 GPa

**Claim (verbatim).** "This design enables the stable formation of multiple point-contact junctions under hydrostatic pressures up to 15 GPa." (Abstract)

**Internal evidence.** The highest pressure in any panel is 13.5 GPa (Fig. 4c); CsCr3Sb5 is at 5 GPa and Nb at 2 GPa. Fig. 4b,c are labelled J1; no J2 spectrum appears anywhere. Survival of several junctions is asserted.

**Literature.** The cell type is reported to exceed 16 GPa [C-014], so 15 GPa is within the reach of the press. That says nothing about junction survival.

**Alternatives.** A spectrum at 13.5 GPa can come from a single surviving contact, which the design claim does not distinguish from stable multiple contacts.

**Standard practice.** A technique paper would show junction yield against pressure (P-17).

**Strongest reading.** At least one junction gives spectra in the cell up to 13.5 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a-c
- **Would settle it:** A table of runs: pressure reached, junctions prepared, junctions surviving, with spectra from at least two junctions in one run at the highest pressure.
- **Summary:** Spectra are shown up to 13.5 GPa and from one labelled junction; no data at 15 GPa and no count of junctions per run.

### A-02: success rate

**Claim (verbatim).** "Our experimental design achieves a nearly 100% success rate" (Introduction, p. 3)

**Internal evidence.** The sentence is the only mention of a success rate. No denominator, definition or per-run count appears.

**Literature.** No citation is offered.

**Alternatives.** A rate near 100% could describe electrical continuity, spectra with any structure, or spectra usable for fitting; these differ.

**Standard practice.** P-17 and P-19 are not met.

**Strongest reading.** Some junctions worked.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Numbers of junctions attempted and successful, with the definition of success, per material and pressure.
- **Summary:** No number of attempts, junctions or failures is given anywhere.

### A-03: substrate anchoring

**Check.** The geometry in Fig. 1b,c supports the mechanical argument for loads applied through the wires. It does not address stress from the pressure medium itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Gluing the wires to a substrate larger than the sample plainly removes the wire tension from the contact; Fig. 1 shows the arrangement.

### A-04: wire splitting

**Claim (verbatim).** "Each primary feed-through wire is branched outside the anvil body to create multiple independent measurement circuits" (Experimental Methods, p. 3)

**Internal evidence.** Fig. 1b shows four side anvils, each with one gold foil (1-4); the eight terminals are pairs tied to these four. Fig. 1c shows that the dI/dV circuit shares the junction lead between current and voltage.

**Literature.** No citation is involved.

**Authors' reply.** "Independent" could mean separate bench terminals, and Fig. 1c shows two junctions on one sample sharing the two end contacts, so more than one junction per loading is possible. That arrangement uses four conductors and does not depend on the splitting.

**Alternatives.** Kirchhoff: two wires joined outside an anvil are at the same potential and carry one current into the cell. The splitting adds bench terminals, not conductors through the cell. Several junctions can still be measured one at a time by assigning junctions to different anvils, with shared return and sense leads.

**Standard practice.** P-28: the shared segment is in series with every junction.

**Strongest reading.** Four conductors through the cell can be re-assigned among several junctions with shared terminals; the channels are not independent and their number through the cell is unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; p. 3
- **Would settle it:** A wiring diagram naming the through-cell conductor used by every terminal, and two junctions measured independently in one run.
- **Summary:** As drawn, the two branches of each lead join the same anvil and foil, so they are one electrical node and not independent circuits.

### A-05: series resistance

**Claim (verbatim).** "the contribution is negligible (< 0.1 Ω) compared with the typical junction resistance (several to tens of ohms) and can be disregarded." (Experimental Methods, p. 4)

**Internal evidence.** Fig. 3b: dI/dV = 0.55-0.73 S, so R = 1/(dI/dV) = 1.4-1.8 ohm. Fig. 2b,c: the axis is in Ω⁻¹ with high-bias value 1.000, so R = 1.0 ohm if the axis is not actually normalized. Series fraction 0.1/1.0 = 10%, 0.1/1.7 = 6%. Fig. 4b is labelled mΩ⁻¹, which read literally gives R = 1/(2.3-3.4 per mΩ) = 0.3-0.4 mΩ, not credible for a silver-paste contact; the unit is probably wrong.

**Literature.** Series and spreading resistances shift the voltage scale of point-contact spectra [C-011].

**Alternatives.** The Nb axis may be normalized and mislabelled; the CsCr3Sb5 values are not normalized (Fig. 3c is the normalized panel).

**Standard practice.** P-28: the voltage lead is shared (Fig. 1c), so the series part adds to V. V_measured = V_junction (1 + Rs/Rj), so features appear up to 6-10% wider and weaker.

**Authors' reply.** The paper itself names lead resistances from multiple electrodes and voltage division as limitations (p. 7). A 6-10% rescaling changes no conclusion of the paper.

**Strongest reading.** The series resistance is below 0.1 ohm, but it is up to about 10% of the junction resistances visible in the figures.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; Fig. 3b
- **Would settle it:** The measured normal-state resistance of each junction and the series resistance measured with the junction shorted.
- **Summary:** The conductance axes imply junctions of about 1 to 2 ohm, where 0.1 ohm is 6 to 10%, not negligible.

### A-06: lock-in dI/dV

**Check.** With a 1 MΩ series resistor the AC current is fixed to better than 0.01% for ohm-scale loads, and dI/dV = δI/δV is the standard small-signal result. The modulation amplitude is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard current-biased lock-in measurement.

### A-07: first in CAC

**Check.** An OpenAlex search for point-contact spectroscopy with cubic-anvil cells returned no earlier implementation. This is a limited search, so confidence is low.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** A title and abstract search in this review found no earlier report; the search was not exhaustive.

### A-08: CAC pressure range

**Check.** Cheng et al. report over 16 GPa with this apparatus type and a liquid-filled Teflon capsule [C-014]. Homogeneity depends on the medium, which this paper does not name.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A published palm cubic-anvil study reports pressures above 16 GPa with a liquid medium.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
