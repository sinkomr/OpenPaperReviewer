# Group C: Materials and magnetic order

### C-01: Epitaxial growth

**Check.** Fig. 2b shows streaks and Fig. 2c lattice planes in both layers; XRD (Fig. S9) was not available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c
- **Summary:** Streaky RHEED and an ordered STEM image support epitaxy.

### C-02: Atomically sharp interface

**Claim (verbatim).** "the atomically sharp interface of PtTe2/CrSb via scanning transmission electron microscopy (STEM) image, attributed to the epitaxial interface between PtTe2 and CrSb (~ 1% lattice mismatch)" (p.4, Fig. 2c)

**Internal evidence.** Fig. 2c shows a small field (1 nm bar) with a visible transition. No elemental map is in the main text. The PNR profile is described with interface roughness.

**Literature.** None needed.

**Alternatives.** A mixed Cr–Te/Sb monolayer would look ordered in one projection.

**Standard practice.** EELS or EDS line profiles across the interface (P-4). (P-8)

**Strongest reading.** The interface is epitaxial and visually abrupt in the region shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** Atomic-resolution EELS/EDS across the interface.
- **Summary:** A single small STEM field cannot exclude interdiffusion that matters for the magnetism.

### C-03: Néel vector along c

**Claim (verbatim).** "Fig. 2a shows interlayer antiferromagnetic coupling and the Néel vector along the c axis" (p.4, Fig. 2a)

**Internal evidence.** Fig. 2a is a crystal-structure drawing with arrows. Neutron diffraction, XMLD or equivalent is not reported. The (0001) texture (Fig. S9) fixes the crystal axis, not the spin axis. The whole "perpendicular altermagnetic order" framing rests on this.

**Literature.** Bulk CrSb has moments along c; thin films and interfaces can differ, and ref. [32] (abstract) reports that the order in CrSb films can be reconstructed from collinear to canted through crystal symmetry [C-012].

**Alternatives.** Canted or multidomain order in an 8 nm film.

**Standard practice.** A direct determination of L in films of this thickness. (P-10)

**Strongest reading.** L ∥ c is a reasonable expectation from bulk CrSb.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-012
- **Would settle it:** XMLD or neutron diffraction on the 8 nm films.
- **Summary:** Fig. 2a is a drawing; no measurement in the main text fixes the film Néel axis.

### C-04: SMR sign as AFM/PM phase marker

**Claim (verbatim).** "A typical negative SMR can be observed at 300 K, aligning well with the antiferromagnetic phase42. At 390 K, however, the SMR becomes positive, indicating the CrSb film transitions to a paramagnetic state" (p.5, Fig. 2d)

**Internal evidence.** Fig. 2d: amplitude 0.4 Ω at 300 K (R(0°) 514.6 Ω, ΔR/R0 ≈ −7.8e−4) and 0.1 Ω of opposite sign at 390 K (≈ +1.9e−4), in agreement with Fig. 2e. The data are sound; the interpretation is the issue.

**Literature.** Nakayama et al. [42] (abstract) is SMR in Pt on ferrimagnetic Y3Fe5O12 [C-003]; it does not give a sign rule for antiferromagnets. Negative SMR from an antiferromagnet arises when L turns perpendicular to the field in an easy plane, as for NiO above 0.25 T [C-015]. Here L is stated to lie along c.

**Alternatives.** Anisotropic or geometric-size-effect magnetoresistance of the metallic CrSb and PtTe2 layers, ordinary magnetoresistance, Hanle MR in PtTe2, and MR from interfacial ferromagnetism (which orders only below 230 K by the paper). None is tested; no PtTe2-only angle scan is shown in the main text.

**Standard practice.** Thickness and single-layer controls, α/β/γ rotation planes, and field dependence. (P-4, P-14)

**Reply from the paper.** Exchange bias with a blocking temperature of ~230 K (p.5, Fig. S16) independently indicates antiferromagnetic order at the switching temperatures, so no later conclusion rests on this reading.

**Strongest reading.** The y–z angular MR changes sign near 350 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,e; C-003; C-015
- **Would settle it:** PtTe2-only and CrSb-only angle scans against temperature, and an independent T_N.
- **Summary:** The cited work does not concern antiferromagnets, and 5 T rotating a perpendicular Néel vector is not shown.

### C-05: T_N = 350 K

**Claim (verbatim).** "The SMR ratio decreases progressively as T increases and reaches zero at 350 K (Fig. 2e), which is considered as the Néel temperature (TN)" (p.5, Fig. 2e)

**Internal evidence.** Fig. 2e crosses zero smoothly and continues to rise, with no kink at 350 K. A zero of the sum of a negative and a positive term lies where they cancel, which need not be the ordering temperature. No uncertainty. The value is half the bulk ~700 K [C-005]; finite size is asserted, with the thickness series in Fig. S15.

**Literature.** Ding et al. give T_N up to 700 K for CrSb [C-005].

**Alternatives.** Two MR channels of different temperature dependence.

**Standard practice.** Order-parameter measurement (neutron, XMLD) or a susceptibility anomaly. (P-2, P-14)

**Reply from the paper.** Order at the switching temperatures is supported separately by exchange bias up to ~230 K (p.5), so only the quoted T_N is in question.

**Strongest reading.** The MR sign reverses near 350 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 2e; C-005
- **Would settle it:** An independent probe of long-range order against T.
- **Summary:** A zero crossing of a sum of MR contributions is not a transition temperature.

### C-06: Blocking temperature 230 K

**Check.** Not visible in the material reviewed. Note that 230 K is also the temperature the paper gives for the AHE TC.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.5
- **Would settle it:** Fig. S16.
- **Summary:** The data are only in Fig. S16.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
