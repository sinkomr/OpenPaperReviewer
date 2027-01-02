# Group A: Device, motivation and basic parameters

### A-01: Al critical field

**Check.** 10 mT is the bulk thermodynamic critical field of Al, an established value. The cited review [C-008] discusses Al and Nb; the number is not controversial. The value rests on general knowledge: a text search of [C-008] as read did not find it. In thin films in perpendicular field the practical limit is set much lower by vortices (A-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Standard value for bulk Al.

### A-02: Al resonators below about 100 µT

**Check.** [C-011] characterised Al and Re resonators cooled in fields of order 100 µT and below, and [C-012] studies vortices trapped in thin-film resonators; both support that conventional wide resonators are run in small fields. The figure is a typical operating range, not a hard limit, as the word 'typically' says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cited work covers this field range.

### A-03: Nb bulk critical field as motivation

**Check.** Nb's bulk upper critical field is about 0.4 T and its thermodynamic field about 0.2 T ([C-008] quotes 0.2 T), so the number holds as an upper critical field. It does not set the perpendicular-field tolerance of a thin-film CPW resonator, where vortex entry at much lower fields does; the paper's own jumps above 2.48 mT, which it attributes to vortices, show this. Nb is still better than Al here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1; C-008
- **Would settle it:** Quote a vortex-entry field for the CPW geometry used.
- **Summary:** Bulk critical field is not what limits a thin-film resonator in perpendicular field.

### A-04: In-plane field tolerance from nanobridges

**Claim (verbatim).** "The use of nanobridges rather than tunnel junctions minimises the effective area presented to in-plane magnetic fields and thus maximises the device’s in-plane field tolerance" (Sec. 1)

**Internal evidence.** No in-plane field is applied anywhere; all field data are perpendicular (Secs. 1, 4). The statement is a design argument.

**Literature.** [C-007] measured a junction-based travelling-wave amplifier and found that the in-plane direction matters through the Fraunhofer effect in the junction area. It concerns tunnel junctions and contains no nanobridge measurement, so it supports the premise (small junction area helps) and not the word 'maximises' for this device.

**Alternatives.** In-plane tolerance of the whole circuit can also be limited by film vortices and by flux through the SQUID loop from misalignment; nothing here tests them.

**Standard practice.** A tolerance claim would normally come with an in-plane sweep. It is optional for the rest of the paper.

**Strongest reading.** Small-area junctions are expected to be less sensitive to in-plane field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1; C-007
- **Would settle it:** f0, Q and gain versus in-plane field.
- **Summary:** Plausible design argument; no in-plane data and the cited work is on tunnel junctions.

### A-05: Bridges short against the coherence length

**Claim (verbatim).** "The use of Ne FIB ensures that the Nb nanobridges are sufficiently short (∼50 nm) compared with the Ginzburg–Landau coherence length at mK temperatures to exhibit a Josephson-like current–phase relation" (Sec. 1)

**Internal evidence.** The length (~50 nm) is stated, not measured or shown with a dimensioned image; Fig. 1(b) has a 200 nm bar and cannot resolve it well. No coherence length is given.

**Literature.** The group's earlier paper [C-003], which this one cites for this sentence as [29], estimates the Nb coherence length at 20 mK as about 30 nm, gives the Josephson-like criterion as length below about 3.5 ξ (about 105 nm), and says the effective length exceeds the geometric one. So a 50 nm bridge is not short compared with ξ (it is longer), though it is inside the criterion for a single-valued current–phase relation.

**Alternatives.** A skewed current–phase relation (series linear inductance plus junction), as reported for Nb constrictions [C-004], is the ordinary expectation.

**Standard practice.** The current–phase relation is normally inferred from flux tuning; not done here (P-19).

**Strongest reading.** The nominal length meets the l ≲ 3.5 ξ criterion, so Josephson-like behaviour is expected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 1; C-003
- **Would settle it:** Measured bridge dimensions and an f0-versus-flux fit giving the current–phase relation.
- **Summary:** The criterion is met, but 50 nm is not short compared with a coherence length of about 30 nm.

### A-06: Resonator parameters

**Check.** Fig. 1(d) shows data and a circle fit [32] that agree closely. No uncertainties are given (P-14). The values give κint/2π ≈ 76 kHz and κext/2π ≈ 125 kHz at −105 dBm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Circle fit shown and consistent.

### A-07: Internal linewidth unchanged with pump power

**Claim (verbatim).** "In this measurement no systematic variation in the internal linewidth was observed." (Sec. 3.1)

**Internal evidence.** Asserted; no κint-versus-power plot or table. Elsewhere the model uses κint/2π = 38 kHz, obtained at Ppr = −125 dBm (Fig. 4 caption), while Fig. 1(d) at the higher power −105 dBm gives Qint = 7.4 × 10^4, i.e. κint/2π ≈ 76 kHz. The paper does not reconcile the two.

**Literature.** Two-level-system loss normally falls as power rises, as [C-002] observed in its own Josephson cavity; the two values here go the other way.

**Alternatives.** The difference could be fit uncertainty at low power, a different cooldown or field, or real power-dependent loss. None is excluded.

**Standard practice.** κint versus nc is normally plotted (P-3, P-14).

**Strongest reading.** The claim refers to the pump sweep only and may be true there; it has not been shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1; Fig. 1 caption; Fig. 4 caption
- **Would settle it:** A plot of κint and κext versus pump and probe power with uncertainties.
- **Summary:** No data shown, and two quoted κint values differ by a factor of two.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
