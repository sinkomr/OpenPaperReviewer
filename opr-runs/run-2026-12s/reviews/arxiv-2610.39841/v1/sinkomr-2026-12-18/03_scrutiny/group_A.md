# Group A: Samples, structure and the spacer

### A-01: Anneal conditions

**Check.** The anneal (800 °C, 80 min, air) is stated in Sec. 2 (p. 5) and again in Methods (p. 16) with the same values and with ramp rates; the two places agree. The nominal thicknesses refer to before annealing, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Anneal conditions are stated consistently in the text and in Methods.

### A-02: Insulating after annealing

**Check.** Fig. S1b gives a linear I-V to ±30 V with R = 41.6 ± 0.9 GΩ; 30 V / 41.6 GΩ = 0.72 nA, matching the ±0.7 nA axis range. The electrode spacing and geometry are not given, so a resistivity cannot be computed, but 41.6 GΩ is far above anything a connected Pt network would give. The Pt nanoparticles are therefore not forming a conducting path between the contacts. This supports the paper's statement for the one sample measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One two-terminal I-V gives 41.6 GΩ, so the annealed film does not conduct through the Pt particles.

### A-03: Pt becomes nanoparticles on annealing

**Check.** Fig. 1b (continuous Pt, as deposited) against Fig. 1c (discrete bright particles, annealed) shows the change directly in one lamella. Thermal dewetting of thin Pt is standard behaviour; the cited [26, 27] are on that topic (records match; not opened beyond the record). Size, coverage and distribution of the particles are not quantified, which matters for later claims but not for this one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1b,c shows the continuous Pt layer breaking up into particles after the anneal.

### A-04: Pt nanoparticles do not disrupt the epitaxial relationship

**Claim (verbatim).** "demonstrating that the presence of Pt nanoparticles does not disrupt the epitaxial relationship among B-YIG, GGG, and T-YIG." (Sec. 2, p. 5; Fig. 1d,e, p. 6; Fig. S2a)

**Internal evidence.** Fig. 1d,e are atomic-resolution HAADF images, 2 nm and 5 nm scale bars, of the T-YIG / spacer and spacer / B-YIG interfaces. They show lattice fringes continuous across the interface in the imaged fields, and Fig. S2a shows a sharp B-YIG / substrate interface. Fig. 1c shows T-YIG above the particles with uniform contrast. The evidence is from one lamella of one sample (tGGG = 5 nm). The images cover a few nanometres at a time, while the particles look 10-20 nm wide with gaps (Fig. 1c, estimated from the 20 nm scale bar). No large-area diffraction, XRD or Fourier transform of each layer is shown. EELS (A-05) shows Y and Fe in the GGG band, so the layer is not pure GGG.

**Literature.** [8] (opened) shows the standard that was used for the NiO junction: HRTEM with Fourier transforms of each YIG layer showing distinct orientations (C-001). The paper does the lattice imaging but not the area-wide check.

**Alternatives.** Local epitaxy in the imaged fields and polycrystalline or misoriented T-YIG elsewhere (for example over particles); the FMR result (C-01) argues against a large misoriented fraction in the single-layer control.

**Standard practice.** Lattice images plus a large-area check (P-30). The first is done; the second is missing, and a careful demonstration would include it. It does not change what the images show.

**Strongest reading.** In the fields imaged, T-YIG is crystalline and lattice-continuous with the underlying garnet, including near the Pt particles, in one sample.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e, Fig. S2a; C-001
- **Summary:** Atomic-resolution HAADF shows lattice continuity through the spacer in the imaged fields; area-wide coverage is not shown.

### A-05: Y and Fe diffuse into the GGG layer, Gd and Ga do not diffuse into YIG

**Check.** Fig. S2b shows Y and Fe signals in the band labelled "Pt + GGG" and weak Gd and Ga signal there; the YIG layers show no Gd or Ga. The S2 caption speaks of "noticeable elemental interdiffusion between the GGG spacer and the T-YIG layer", which is the same observation in other words. The maps are qualitative; no line profiles or atomic fractions are given. The consequence for the claim that the spacer is paramagnetic GGG is taken up in A-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** EELS maps in Fig. S2b show Y and Fe in the spacer band and no Gd or Ga in YIG.

### A-06: GGG as a decoupling spacer

**Claim (verbatim).** "paramagnetic GGG can serve as an ideal spacer in magnon junctions, decoupling the magnetic interaction between adjacent YIG layers while maintaining the overall epitaxial relationship." (Introduction, p. 4)

**Internal evidence.** The no-Pt control (Fig. S3) shows a single switching for tGGG = 8-16 nm, which says the two layers have similar coercivity, not that they are decoupled. The paper's own interpretation of Figs. 5-6 is that the 5 and 6 nm devices are coupled strongly enough at lower temperature to collapse the AP state, and the spacer contains Y and Fe (A-05). Only the 7 nm device is described as weakly coupled over 50-300 K (E-07).

**Literature.** [25] (abstract, C-003) reports paramagnon spin transport in GGG up to 7 nm: GGG transmits spin, so a 5-7 nm spacer is not isolating in the magnon sense. That is the paper's premise for the junction effect, but it sits uneasily with "decoupling the magnetic interaction", which the paper uses for static magnetic coupling.

**Alternatives.** The ideal-spacer premise is a design intention. The paper does not claim to have measured decoupling and then reports coupling.

**Standard practice.** A coupling measurement (minor loops, field-cooled shifts) would be needed to call a spacer decoupling (P-8).

**Strongest reading.** Near room temperature and for 7 nm at all temperatures the devices behave as weakly coupled; for 5 and 6 nm the paper itself reports coupling below about 225 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5d,e, 6b, S3, p. 13; C-003
- **Would settle it:** Minor loops or field-cooled shift of T-YIG at each temperature and spacer thickness.
- **Summary:** The paper's own temperature data show coupling for 5 and 6 nm spacers, so decoupling holds only in part.

### A-07: GGG-YIG lattice mismatch

**Check.** The value 0.057% follows from lattice constants a(YIG) = 12.376 Å and a(GGG) = 12.383 Å: (12.383 − 12.376)/12.376 = 5.7×10⁻⁴ = 0.057%. Those constants are recalled from the field and were not opened in this run; [23] and [24] were not opened beyond their records. The value is a textbook one and the arithmetic agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The quoted mismatch reproduces from standard lattice constants, which were recalled, not opened.

## Group A summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate (7 claims)
- Claims that other groups depend on: A-04 (B-02, C-03), A-05 (A-06), A-06
- Registry changes made in this phase: none
