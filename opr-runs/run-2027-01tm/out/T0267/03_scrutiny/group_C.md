# Phase 3: Group C, Superlattice structure

### C-01: XRD superlattice fringes

**Check.** Fig. 3a shows well-separated satellites up to ±2 around 0002–0008, on a logarithmic scale, establishing a periodic composition or lattice-spacing modulation in one superlattice.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Resolved satellites to second order around four reflections.

### C-02: Superlattice period

**Claim (verbatim).** "we calculate the superlattice period to be 6.33 nm, which agrees reasonably well with the intended period thickness of 6.66 nm calculated from our growth fluxes." (p. 3)

**Internal evidence.** Λ = λ/(cos θ·Δ(2θ)), λ = 0.15406 nm. 0004: Δ(2θ) = 0.679° = 0.01185 rad, cos 10.7° = 0.983, Λ = 13.2 nm. 0006: 0.68°, cos 16.2° = 0.960, Λ = 13.5 nm. Mean 13.4 ± 0.3 nm. A 6.33 nm period would need 1.42° spacing. Fig. 3c labels 6.2 nm GdAuSb + 6.5 nm LaAuSb = 12.7 nm; a depth profile of Fig. 3b repeats every ~13.7 nm. The nominal 6.66 nm equals 8 + 8 formula units of ~0.41 nm, so the grown layers are about twice the nominal m = n = 8 (or "formula unit" is used for two).

**Literature.** One formula unit is a quarter of c (~0.41 nm): Ref. [11] gives 100 f.u. of LaAuSb as ~41 nm [C-002]. (λ/(2 cos θ·Δ(2θ)) would give 6.7 nm, so a factor of two in the formula is one possible source; an inference.)

**Alternatives.** Missing odd-order satellites could halve an apparent period, but the peaks at ±1 are present and strong, so 13 nm is the fundamental.

**Standard practice.** A simulation of the XRD pattern would fix layer thicknesses.

**Strongest reading.** The imaged and diffracted superlattice has a period of about 13 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. 3c
- **Would settle it:** Recompute Λ and simulate the pattern; state m and n actually grown.
- **Summary:** Satellite spacing and STEM both give about 13 nm, twice the stated value.

### C-03: Atomically precise interfaces

**Claim (verbatim).** "atomically-precise interfaces by scanning transmission electron microscopy." (Abstract; Fig. 3b,c)

**Internal evidence.** Fig. 3 shows a continuous lattice and flat alternating stripes. A row-averaged profile of Fig. 3c (0.83 nm boxcar) changes level over about 1.2–1.3 nm at each interface, ~1 nm after allowing for the boxcar (my estimate from the published image, not raw data). The paper reports stacking faults, a dislocation and bright Gd-attributed lines.

**Literature.** None.

**Alternatives.** Interface steps or intermixing projected through the lamella would look like this; so would strain contrast.

**Standard practice.** Atomic-resolution EELS or EDS profiles (P-15).

**Strongest reading.** Coherent, flat layers that are distinct on the nanometre scale.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** EELS/EDS line profile of La and Gd across interfaces.
- **Summary:** Layers are flat and distinct, but contrast changes over about 1 nm and no chemistry is mapped.

### C-04: Sharper than earlier Heusler superlattices

**Claim (verbatim).** "We find sharp superlattice interfaces compared to previous Heusler superlattice attempts of the L21 phase in the literature [12] without needing to drastically reduce crystalline quality" (p. 1)

**Internal evidence.** Images only; no width or roughness value.

**Literature.** Ref. [12] reports low interdiffusion for growth near room temperature and loss of XRD satellites above 300 °C [C-005], supporting the difficulty for L21 superlattices. Ref. [16], cited with it on p. 3, is a sputtered half-Heusler study whose abstract reports compositionally modulated superlattices [C-006].

**Alternatives.** Different crystal structures and diffusion paths.

**Standard practice.** Compare a measured interface width.

**Strongest reading.** These layers stay distinct after 650 °C growth.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006
- **Would settle it:** Quantified interface widths.
- **Summary:** No common measure of sharpness is given.

### C-05: Gd build-up at stacking fault

**Claim (verbatim).** "when this stacking fault exists at the GdAuSb/LaAuSb interface, appears to cause a build-up of excess Gd confined to a single layer." (p. 3)

**Internal evidence.** LAADF image only; the caption says the authors "believe" the lines are Gd-rich.

**Literature.** None.

**Alternatives.** Strain or diffraction contrast, which low-angle dark field emphasizes; Au-rich planes.

**Standard practice.** EELS/EDS (P-15).

**Strongest reading.** A bright planar feature accompanies a defect.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Spectroscopic map of the bright line.
- **Summary:** Bright contrast is not a chemical identification.

### C-06: Minimal intermixing

**Claim (verbatim).** "We observe a robust layer structure and minimal chemical intermixing between the two compounds." (p. 3)

**Internal evidence.** LAADF intensity only; La and Gd columns differ weakly (Z = 57, 64) and no calibration of contrast to composition is given.

**Literature.** None.

**Alternatives.** A graded La1−xGdx region about 1 nm wide would also give visible stripes.

**Standard practice.** EELS or EDS profiles (P-15).

**Strongest reading.** A layered structure persists.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** La and Gd elemental profiles.
- **Summary:** No composition-resolved measurement is reported.

### C-07: Relaxed smooth buffer

**Check.** Stated as the purpose of the layer. No reciprocal-space map or roughness data show that it is relaxed or smooth; no conclusion rests on a number here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** A design statement; relaxation and roughness are not measured.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
