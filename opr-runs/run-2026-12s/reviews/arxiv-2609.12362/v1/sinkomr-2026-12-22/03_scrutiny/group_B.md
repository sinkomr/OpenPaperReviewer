# Group B: Samples, selection rules and probe

### B-01: Sample quality

**Check.** Fig. 3b shows a rocking curve about 0.04° wide at half maximum and an AFM image with sub-nm relief; RMS 0.12 nm is stated. LEED is in the SI. 'High quality' is not quantified beyond this, and nitrogen content and growth method are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Crystallinity and flatness are shown.

### B-02: Surface chemistry after plasma

**Claim (verbatim).** "our samples are initiated with negligible C-O bonds but rich C-H bonds" (p. 8, Fig. 3c)

**Internal evidence.** Fig. 3c: the C 1s line is fitted with sp³ C-C (about 283.7 eV) and a shoulder assigned C-H (about 284.1 eV, roughly a tenth of the height); no C-O component is drawn. The split is 0.4 eV under a line about 0.8 eV wide, and XPS does not detect H directly. The spectrum was taken right after plasma exposure, not at the time of the SFS runs.

**Literature.** H-terminated diamond facets carry CHx species [C-004].

**Alternatives.** The shoulder could be surface carbon in another environment or a choice of line shape.

**Standard practice.** Vibrational (C-H stretch SFS) or isotope evidence would test H coverage (P-5, P-12).

**Strongest reading.** No prominent C-O component appears after plasma treatment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** C-H stretch SFS of the same surface.
- **Summary:** Little C-O is shown; 'rich C-H' rests on a small fitted shoulder.

### B-03: Dipole selection rule

**Check.** Electric-dipole second-order response vanishes in the inversion-symmetric bulk, so the statement with its caveat is textbook nonlinear optics [C-009]; the question is whether the neglected terms are small (B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct as a leading-order selection rule.

### B-04: Bulk contribution eliminated

**Claim (verbatim).** "This directly eliminates bulk phonons' contribution and leads to convincing evidence for TSPs." (p. 7)

**Internal evidence.** Nothing in the text estimates the higher-order (quadrupole, magnetic-dipole) bulk terms. The paper's own Fig. 4f shows a four-fold azimuthal pattern, which a coherently averaged surface electric-dipole tensor cannot produce on an effectively four-fold surface (derivation in E-03). The paper states the approximation ('when higher-order corrections are neglected', p. 7) but then draws the conclusion as if it were established.

**Literature.** Bulk quadrupole sources in cubic centrosymmetric crystals are of the same phenomenological family as the surface terms and cannot in general be separated from them [C-009]; a four-fold anisotropy on Si(001) is attributed to the bulk quadrupole term [C-010].

**Alternatives.** The 1334 cm⁻¹ line at the bulk Raman frequency is a natural bulk quadrupole resonance.

**Standard practice.** A test is needed: azimuth, polarization and geometry dependence decomposed into surface and bulk tensors, or a thickness or buried-interface control (P-10, P-11).

**Strongest reading.** Bulk electric-dipole response is absent; higher-order bulk response is not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f; C-009; C-010
- **Would settle it:** Quantitative separation of bulk quadrupole and surface dipole terms.
- **Summary:** Neglect of bulk higher-order terms is assumed, not shown, and the (100) four-fold pattern suggests they may contribute.

### B-05: Separation from adsorbate modes

**Claim (verbatim).** "both peaks are spectrally separated from the vibrational modes of surface adsorbates or molecular contaminants on diamond surfaces [42]." (p. 8)

**Internal evidence.** No adsorbate frequency is given anywhere in the paper.

**Literature.** Ref. [41] reports by SFG, on H-terminated diamond (111), a CH bend at 1331 cm⁻¹ [C-005], 3 cm⁻¹ from the 1334 cm⁻¹ peak. Ref. [42] is a DFT study of oxygen on (100) whose abstract names ether and carbonyl structures and no frequencies; its full text was not reached [C-006].

**Alternatives.** C-H bending for 1334; ether-type C-O-C or C-C modes of disordered or contaminated carbon for the 1100-1200 cm⁻¹ band (not verified from a source here).

**Authors' possible reply.** The bend is a doubly degenerate mode that might be weak in the chosen geometry. The cited SFG study reports it on the monohydride surface [C-005], so this would have to be shown.

**Standard practice.** Isotope substitution (D plasma) moves C-H modes and leaves lattice modes (P-12).

**Strongest reading.** Neither peak is a C-H stretch.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-005; paper: p. 8
- **Would settle it:** SFS of D-terminated and H-terminated surfaces compared.
- **Summary:** A cited SFG study places a C-H bend at 1331 cm⁻¹ on the same facet.

### B-06: Raman blindness

**Claim (verbatim).** "the Raman scattering cannot probe the TSPs (see Fig. 3e: no resonance from 1000 to 1300 cm-1), whereas SFS can achieve such a goal" (p. 8, Fig. 3e)

**Internal evidence.** Fig. 3e shows no Raman feature between 1000 and 1300 cm⁻¹. The paper's own amplitude A_q ∝ d_q R_q (p. 8) means a mode that appears in SFS has a non-zero Raman polarizability R_q.

**Literature.** No source needed for the selection rule [C-009].

**Alternatives.** The surface layer is a negligible part of the volume probed by a 532 nm beam in transparent diamond, so absence is expected whatever the mode's symmetry.

**Standard practice.** A detection limit for a monolayer would be needed (P-3).

**Strongest reading.** The mode is not detected in this Raman measurement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 3e
- **Would settle it:** A surface-enhanced or surface-sensitive Raman measurement, or a sensitivity estimate.
- **Summary:** Non-detection does not show that Raman 'cannot probe' the mode.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
