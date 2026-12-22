# Scrutiny, group C: Neutron diffraction

### C-01: Neutron pressure scale

**Claim (verbatim).** "The pressure uncertainty for each data point is smaller than 0.3 GPa" (Results, Persistence of long-range magnetic order, p. 2)

**Internal evidence.** Note 2 gives ±0.3, ±0.3, ±0.2, ±0.2 GPa (so two points equal 0.3). Recomputed volumes from Table S2: 493.3 (2 GPa), 468.3 (5.5), 447.8 (7.7), 429.8 Å3 (9.9). Table S1 (XRD, He) gives 495.16 (1.5), 450.99 (5.5), 431.09 (10). At 5.5 GPa the neutron cell is 17.3 Å3 (3.8 %) larger, 4.7 times the 3.6 Å3 uncertainty propagated from the Table S2 errors. Linear interpolation of the XRD volumes puts the neutron 5.5 GPa cell at 1.5 + (495.16-468.3)/((495.16-450.99)/4.0 GPa) = 3.9 GPa and the 7.7 GPa cell at 5.5 + (450.99-447.8)/((450.99-431.09)/4.5 GPa) = 6.2 GPa. Because V(P) is convex, linear interpolation does not reduce the 7.7 GPa gap. The end points (2 and 9.9 GPa) agree.

**Literature.** Methanol-ethanol and He differ in hydrostaticity; Klotz et al. map such limits [C-012].

**Alternatives.** Non-hydrostatic stress or poorly determined lattice constants at 2 and 5.5 GPa (errors 0.03-0.04 Å) could explain part of the gap; the 7.7 GPa constants are quoted to 0.0005 Å or better.

**Standard practice.** A common pressure marker or a cross-check of volumes between probes (P-25). (P-4, P-5, P-16, P-25)

**Strongest reading.** The Pb gauge is read to 0.2-0.3 GPa; agreement of the pressure scale across probes is not shown and may be off by 1-2 GPa at 5.5-7.7 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; paper: Table S2; paper: Supplementary Note 2
- **Would settle it:** Report the Pb lattice parameter at each point and compare neutron V(P) with the XRD equation of state.
- **Summary:** Neutron and x-ray cell volumes disagree at nominally equal pressures by an amount equivalent to about 1.5 GPa.

### C-02: Stripe order persists to 7.7 GPa

**Claim (verbatim).** "Our results show that the stripe-type AFM structure remains remarkably robust up to 7.7 GPa (Fig. 2)." (Results, p. 2; Abstract)

**Internal evidence.** The magnetic peak near 2θ = 30° is visible at three pressures in Fig. 2 and, without background subtraction, in Fig. S2. Its position matches d = 4.89 Å computed for (1/2,1/2,1) from the 2 GPa lattice constants. Structure identification rests on one reflection within the refined range, with Rmag 46 % at 2 GPa and 9-11 % at 5.5 and 7.7 GPa.

**Literature.** Order persisting to 9.1 GPa in Mössbauer spectra [C-001] is an independent confirmation.

**Alternatives.** A nuclear or cell reflection at the same d-spacing is unlikely since it vanishes at 9.9 GPa.

**Standard practice.** One magnetic reflection with an assumed model is weak for determining a structure but adequate for showing that the known order persists (P-26). (P-9, P-12, P-26)

**Strongest reading.** The claim as written, subject to the pressure-scale question in C-01.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Fig. S2; paper: Table S2; C-001
- **Summary:** The (1/2,1/2,1) reflection is visible at 2, 5.5 and 7.7 GPa, and Mössbauer data agree that order persists.

### C-03: Results, p. 2

**Check.** In Fig. 2 the magnetic peak height shows no monotonic decrease from 2 to 7.7 GPa. No widths are tabulated, so only large broadening is excluded; D1B and D20 patterns also differ in resolution and counting.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Fig. S2
- **Summary:** No systematic loss of intensity or growth of width is visible at 2, 5.5 and 7.7 GPa.

### C-04: Ordered moment and its suppression

**Claim (verbatim).** "the long-range ordered moment, µord , remains nearly constant at 1.4 ± 0.2 µB until it is abruptly suppressed between 7.7 and 9.9 GPa." (Results, p. 2; Fig. 3b)

**Internal evidence.** Values agree between text, Table S2 and Fig. 3b within 0.1 µB. A change of up to about 0.2-0.3 µB would be hidden in the uncertainties. No upper limit is given for 9.9 GPa; the plotted zero with a ±0.2 µB bar is not explained.

**Literature.** The Mössbauer hyperfine field falls about 20 % from 1.4 to 9.1 GPa and drops to zero at 9.9 GPa [C-001]; a 20 % change is within the neutron uncertainty.

**Alternatives.** At constant moment per ordered Fe, a loss of magnetic volume fraction would lower the fitted value; no loss is seen to 7.7 GPa. At 9.9 GPa a weak or short-ranged order could be below the noise.

**Standard practice.** An upper limit at the null point and an ambient-pressure pattern from the same powder would be normal (P-26). (P-3, P-20, P-26)

**Strongest reading.** The claim as written, within the stated ±0.2 µB.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S2; paper: Fig. 3b; C-001
- **Summary:** Table S2 gives 1.4, 1.4 and 1.3(2) µB and no magnetic peak at 9.9 GPa.

### C-05: Shielded localized electrons

**Claim (verbatim).** "This persistence suggests that the localized electrons responsible for the magnetic order are shielded from the initial effects of metallization reported in the literature9" (Results, p. 2)

**Internal evidence.** No orbital- or momentum-resolved measurement is reported.

**Literature.** Persistence of order below the transition pressure is also explained by bandwidth control with enhanced exchange [C-001].

**Alternatives.** The compound may still be insulating at these pressures (its transition is near 10 GPa [C-003]), so no shielding is needed.

**Standard practice.** An orbital-resolved probe. (P-7)

**Strongest reading.** Order survives pressures at which resistivity has fallen strongly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-001
- **Would settle it:** Orbital-resolved spectroscopy (polarized XAS, RIXS or ARPES-type) under pressure.
- **Summary:** A persisting moment does not by itself show a separate, shielded set of electrons.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04
- Registry changes made in this phase: none
