# Phase 3: Group A, Structure and magnetism

### A-01: (3×1) reconstruction

**Check.** Atomic-resolution STM and LEED superstructure spots along [001] agree. Two independent methods.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e,g
- **Summary:** STM and LEED independently show the threefold superstructure along [001].

### A-02: DFT lowest-energy structure

**Claim (verbatim).** "First-principles density-functional theory (DFT) calculations confirm a reconstructed (3 × 1) Co monolayer on the Nb(110) surface as the energetically most favorable structural configuration" (Sec. 1, App. A)

**Internal evidence.** Sec. 2.1 says a (3×1) cell with 8 Co on 6 Nb "was considered based on the experimental data"; App. A relaxes that cell. No energies of other periodicities, coverages or pseudomorphic Co are reported.

**Literature.** No outside source is needed for this point.

**Alternatives.** Another registry or periodicity could be lower in energy in DFT; nothing reported excludes it, though STM and LEED fix the periodicity experimentally.

**Standard practice.** "Most favorable" needs a comparison of formation energies (P-2). The structure itself does not depend on it.

**Strongest reading.** The experimentally indicated (3×1) cell relaxes to a geometry whose simulated image resembles the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. A; paper: Sec. 2.1
- **Would settle it:** Formation energies per area of competing Co arrangements.
- **Summary:** Only the experimentally suggested cell was relaxed; no energy comparison with alternatives is reported.

### A-03: Simulated STM image

**Check.** The inset shows a rectangular pattern with the (3×1) period, matching the measured periodicity. The comparison is visual; the simulation bias is not stated, and the Fig. 2 caption names Fig. 1e where the text names Fig. 1c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Periodicity and symmetry of the simulated image match; the comparison is qualitative.

### A-04: Twofold symmetry preserved

**Check.** App. A gives pmg symmetry with a twofold axis for the relaxed cell. This holds for the ideal island interior; Figs. 1a and 5a show holes, dislocation lines and irregular edges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. A, pmg symmetry
- **Summary:** The relaxed cell has pmg symmetry including a twofold axis.

### A-05: Calculated magnetic ground state

**Check.** Stated as a prediction of the SKKR spin model: [001] preferred by 0.013 meV/atom over [1-10] and 0.304 meV/atom over out-of-plane. The in-plane axis preference is very small and no convergence test is given, so the [001] choice is the less secure part; the model's nodal argument needs only an in-plane direction (with C2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1; paper: App. A
- **Summary:** Correctly worded as a calculated prediction; the in-plane axis choice rests on a very small energy.

### A-06: Island magnetization as fact

**Claim (verbatim).** "The presence of an in-plane ferromagnetic ground state in the Co monolayer on Nb(110) provides an opportunity to experimentally test the above model" (Sec. 2.3; Abstract)

**Internal evidence.** The abstract calls the system a "one-atom-thick in-plane ferromagnet" and Sec. 2.3 speaks of the presence of the ground state. The only support is the calculation of Sec. 2.1 and, indirectly, the dense in-gap states (magnetic pair breaking). No spin-resolved STS, XMCD, MOKE or other magnetic measurement is reported, although a bulk Cr tip was used at 4.2 K.

**Literature.** Spin-resolved STS has been used on the related system Fe/Nb(110) to establish the magnetic state of monolayer islands [C-005], including the difficulty that reconstructions change it.

**Alternatives.** Out-of-plane, canted, non-collinear or multi-domain order, or a reduced moment, would change the symmetry argument: any out-of-plane component gaps the nodes (Fig. 3e, Sec. 2.2). The calculation disfavours them (out-of-plane lies 0.304 meV/atom higher; the small 0.013 meV/atom in-plane preference does not matter for the nodes, since dx vanishes for any in-plane angle); nothing measured excludes them.

**Standard practice.** A paper whose title rests on in-plane ferromagnetism would normally show the direction by measurement (P-24), or word it as calculated.

**Strongest reading.** The Co islands are calculated to be in-plane ferromagnets; measurements show they are pair breaking.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.1; paper: Methods 4.1
- **Would settle it:** Spin-resolved STS or XMCD on the same Co/Nb(110) preparation.
- **Summary:** In-plane ferromagnetism is calculated, not measured, yet the abstract and Sec. 2.3 state it as a property of the sample.

### A-07: Magnetic moments from in-gap states

**Check.** States filling the Nb gap on the islands but not on bare Nb indicate pair breaking; the DFT moment is 1.3 µB. A non-magnetic metal monolayer would not be expected to fill the gap down to zero (reviewer's judgement). Single Co adatoms show no YSR states [C-002], so the monolayer differs from the adatom.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Dense in-gap states on the islands indicate magnetic pair breaking, consistent with the calculated moment.

### A-08: Very strong exchange coupling

**Claim (verbatim).** "Our experimental investigation shows a very strong exchange coupling between the Co in-plane magnetic layer and the Nb(110) superconducting substrate." (Sec. 3)

**Internal evidence.** No exchange energy is extracted from the spectra or computed from first principles between Co and Nb. Dense in-gap states show that the coupling is appreciable, not how strong it is. The model's J = 1000 µeV is a fit parameter in a model with Δ = 100 µeV.

**Alternatives.** Gap filling can also come from band broadening and disorder at moderate coupling.

**Standard practice.** A strength claim needs a number or a comparison. (P-3)

**Strongest reading.** The Co layer couples to Nb strongly enough to fill the gap with states.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3
- **Would settle it:** An estimate of the exchange splitting or coupling from calculation or from the spectra, compared with other systems.
- **Summary:** No value or comparison for the coupling strength is given.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: splits or merges, or none: none
