# Phase 3: Group A, Samples, preparation and characterization

### A-01: Film thicknesses

**Check.** Routine XRR thicknesses; no reflectivity curve is shown. The m' saturation values of Figs. 1 and 2 differ by a factor 2.0, close to (2.5/2.0)^3 = 1.95 expected for fully screening thin squares, so the two sizes are consistent. The quoted uncertainty lacks its unit ("below 1").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Summary:** Routine XRR values, used consistently except in Table II (B-07).

### A-02: Ions traverse the film

**Claim (verbatim).** "At this energy, the ions fully traverse the Nb film and are implanted into the substrate." (Sec. II, p.2)

**Internal evidence.** Asserted only.

**Literature.** No reference is cited. The standard tool is SRIM [C-011, record only].

**Alternatives / check.** A binary-collision Monte Carlo written for this review (ZBL universal potential, Lindhard-Scharff electronic stopping, amorphous Nb at 8.57 g/cm^3, 350 keV Ar; `05_methods.md`, Topic 1) gives a mean projected depth of about 170 nm with straggling of about 70 nm. The fraction stopping within 165 nm is 0.47 at nominal stopping and 0.42-0.63 for electronic stopping scaled 0.8-1.5. The same code overestimates the depth of 100-200 keV Ar in Si by roughly 15 % against values recalled, not checked, from range tables, so the error does not obviously favour the paper. Channelling in the polycrystalline film would deepen the profile; that is not modelled.

**Standard practice.** A SRIM profile is normally shown (P-18).

**Strongest reading.** A substantial fraction of the ions crosses the film; "fully" is not shown and is probably wrong. At 1e17 cm^-2 the retained fraction would correspond to several atomic percent Ar in Nb (estimate: 0.5 x 1e17 cm^-2 / 165 nm = 3e21 cm^-3, against 5.6e22 Nb cm^-3, about 5 %), so gas damage is a candidate for the dark patches in Fig. 3(f).

The observed smoothing of m(H) does not depend on where the ions stop, hence Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II (165 nm film; no range calculation)
- **Would settle it:** A SRIM depth profile for 165 nm Nb on Si, or SIMS/RBS of Ar in a film irradiated at 1e17 cm^-2.
- **Summary:** No range calculation is given, and a reviewer simulation puts roughly half the ions inside the 165 nm film.

### A-03: 1 um overlayers said to be shown effective

**Claim (verbatim).** "Overlayers of this thickness have previously been shown to effectively suppress thermomagnetic instabilities [50]." (Sec. II, p.2)

**Internal evidence.** None beyond the citation.

**Literature.** [C-005], abstract only: flux noise in Au-coated MgB2 "is suppressed with increasing Au-film thickness and finally disappears when the thickness of the gold becomes 2.55 um". This supports a reducing effect of Au of smaller thickness on MgB2, not effective suppression by 1 um layers of Cu, Ag or Au on Nb. The full text was not reached (the repository copy is on a host this session cannot open).

**Alternatives.** Not applicable.

**Standard practice.** A thickness choice can rest on the paper's own S estimate instead.

**Strongest reading.** Au overlayers reduce avalanches in MgB2 more as they get thicker.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** The full text of [50] showing the 1 um data, or rewording the sentence.
- **Summary:** The cited abstract (Au on MgB2) reports suppression growing with thickness and complete only at 2.55 um.

### A-04: Overlayers leave Tc unchanged

**Check.** Fig. 1 shows the four transitions within one temperature step of each other.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Summary:** The four transitions in Fig. 1 coincide.

### A-05: Normal-metal resistivities

**Check.** Flat rho(T) in the inset; 1/rho reproduces the tabulated sigma (e.g. 1/1.4 nOhm m = 714 MS/m against 710).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1 inset
- **Summary:** The inset shows flat rho(T) for the metals; 1/rho reproduces Table II.

### A-06: Tc falls with fluence

**Check.** Monotonic in the inset (9.0 to about 7.85 K). The two highest fluences are labelled "-2.0" in the Fig. 2 legend; Table I and the doubled moment show they are 2.5 mm samples.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Monotonic fall from about 9.0 to 7.85 K in Fig. 2.

### A-07: Film continuity after irradiation

**Check.** Fig. 3 shows progressive loss of granular contrast; the unchanged saturation m' in Fig. 2 independently supports macroscopic continuity. The dark patches in Fig. 3(f) are not discussed (see A-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Summary:** SEM texture changes and full low-field screening support continuity.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04
- Registry changes made in this phase: none
