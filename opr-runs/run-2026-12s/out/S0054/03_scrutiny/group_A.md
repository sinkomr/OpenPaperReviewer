# Group A: Samples, deposition and neutron depth profiling

### A-01: Stack architecture

**Check.** Fig. 1 gives the order Cu / LCO / LAGP / Fe2O3 / Cu / Al2O3 from the top. Fig. 2 shows that order in depth: Cu, then Co (LCO), then P and Ge (LAGP), then Fe, then a second Cu peak at ~4100 x 10^15 at/cm^2, then Al and O (substrate). The layers overlap strongly (see B-01), but the sequence is as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stack order in Fig. 1 matches the element sequence in Fig. 2.

### A-02: Amorphous layers

**Claim (verbatim).** "The layers were deposited at room temperature to minimize thermally activated lithium diffusion during growth, ensuring the formation of an amorphous thin multilayer." (p. 3)

**Internal evidence.** Only the deposition temperature is given. No diffraction, electron microscopy or Raman data show that LCO, LAGP or Fe2O3 is amorphous. The title and abstract call the interface "amorphous" and the discussion (p. 7) builds a mechanism on that.

**Literature.** None opened for this claim.

**Alternatives.** Room-temperature sputtered LCO can contain nanocrystalline regions; the paper does not exclude it.

**Standard practice.** A structural check on a witness film or on the stack (P-6, P-12). It is a method statement, not a measured result.

**Strongest reading.** The layers were deposited at room temperature, which makes amorphous or poorly crystalline layers likely; amorphousness was not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 (no structural data); p. 7
- **Would settle it:** grazing-incidence XRD or cross-sectional TEM of the stack or of a witness film.
- **Summary:** Amorphousness is inferred from deposition temperature; no structural data are shown.

### A-03: Stack thickness

**Check.** The Fig. 2 depth axis (10^15 at/cm^2) is consistent with ~450 nm: with typical atomic densities of 0.8 to 1.2 x 10^23 cm^−3, the 0 to ~4100 x 10^15 at/cm^2 span between the surface and the lower Cu peak (at 4087 in Fig. 2) is 340 to 510 nm, and the span to the far half-height of the lower Cu layer (about 5000) is 420 to 620 nm; 450 nm lies inside both. The thickness method is not stated, and it is said to be approximate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** About 450 nm is consistent with the Fig. 2 depth span within a factor of about 1.3; the method is not stated.

### A-04: NDP total Li areal density

**Claim (verbatim).** "The NDP spectrum, calibrated using a certified boron reference standard (NIST Standard Reference Material 2137), yielded a total lithium areal density of 2.21 ± 0.08 × 1016 atoms cm−2." (p. 4)

**Internal evidence.** The number is stated; no NDP spectrum, measuring time, neutron beam area, detector efficiency, or the components of ± 0.08 (3.6%) are shown. Recompute the expected Li content from the paper's own ERDA data: the Li profile of Fig. 3 (0 V 1st) integrates to about 520 x 10^15 = 5.2 x 10^17 Li/cm^2 (reading uncertainty ±10 x 10^15). Stoichiometric LCO holds 3.1 x 10^22 Li/cm^3 (5.05 g/cm^3 / 97.87 g/mol x N_A), so 2.21 x 10^16 Li/cm^2 is the content of about 7 nm of LCO, and 5.2 x 10^17 that of about 170 nm. The ERDA inventory is about 23 times the NDP value. Fig. 2 puts the LCO layer at roughly 1000 to 2800 x 10^15 at/cm^2 (~100 to 200 nm), which fits the ERDA figure, not 7 nm; the stack thickness of about 450 nm stated on p. 3 fits the ERDA depth scale as well (A-03).

**Literature.** NDP calibrated against a boron standard is established practice; the paper's refs [8] to [12] describe it. Only the abstract of [8] (C-012) was opened, and it does not bear on this number. SRM 2137 was not checked.

**Alternatives.** (i) The NDP value is misprinted or mis-scaled (an error of 10 would still leave a factor 2.3); the number could also be the 6Li areal density, with the total found by dividing by the natural 6Li abundance (about 7.5%, from recall, not checked in this run), which would give about 2.9 x 10^17 and leave a factor of about 1.7, but the paper calls the value the "total lithium areal density" and states no abundance; (ii) the NDP sampled a region with less Li; (iii) the ERDA concentration scale is off. The paper does not say which.

**Standard practice.** A quantitative NDP number comes with its spectrum, area and efficiency (P-3, P-5, P-29).

**Strongest reading.** The paper reports an NDP value that is inconsistent, by a factor of about 23, with the Li inventory of its own ERDA profile and with the layer composition. The value is not established as the Li inventory of the measured stack.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 (integral), Fig. 2, p. 4
- **Would settle it:** the NDP spectrum with area and efficiency, and an ERDA or NDP measurement of Li on the same spot and a layer thickness measurement.
- **Summary:** The NDP total (2.21e16 cm^-2) is about 23 times smaller than the integral of the paper's own ERDA Li profile (about 5.2e17 cm^-2).

### A-05: NDP as an absolute reference

**Check.** NDP via the 6Li(n,α)3H reaction is an established absolute method, as the paper says (p. 3); the abstract of [8] (C-012) describes it as "a nondestructive neutron method to measure the Li distribution upon charge and discharge". Whether this measurement is a usable reference for the stack is A-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** As a statement about NDP the claim is standard; its application here is judged under A-04.

### A-06: Choice of LAGP

**Check.** A background statement with four cited references [19] to [22], none of which was opened in this run (records matched by DOI only, C-008 to C-011). It is a reason for a material choice and no conclusion rests on it. Ref [22]'s title concerns stabilizing the LAGP/Li interface, which is not this cell's configuration (oxide cathode and oxide anode).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** A plausible background reason for a material choice; the cited sources were not opened.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
