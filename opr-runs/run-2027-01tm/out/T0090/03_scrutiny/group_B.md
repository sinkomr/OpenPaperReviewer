# Phase 3: Group B

### B-01: 122 cm−1 peak is the bismuthene E mode

**Claim (verbatim).** "A pronounced Raman scattering peak at ∼122 cm−1 is identified as the doubly degenerate E phonon mode of bismuthene, in agreement with density functional perturbation theory calculations." (Abstract; p. 3; Fig. 1d,e,f)

**Internal evidence.** Fitted position 121.8–122.0 cm−1 at 1.58 and 2.33 eV (Fig. 3a, digitised). It is absent from the bare-SiC traces at 1.58 and 2.33 eV, is localised where the maps show intercalation (Fig. 2b), and Fig. 1e gives a Bi-character Γ doublet at about 123 cm−1. Analyzer-angle independence (Fig. 1f) is what an E mode gives and an A1 mode does not.

**Literature.** [7] establishes the Bi honeycomb on SiC under graphene that the assignment assumes [C-001].

**Alternatives.** SiC modes: excluded by the reference. Graphene: no first-order mode there. Bi metal (A1g near 97 cm−1, Eg near 70 cm−1, recalled, not checked) and oxide are not excluded by a dedicated control but would not naturally give one narrow isotropic line at the computed frequency.

**Standard practice.** Frequency match, control, spatial correlation and symmetry together meet tier 2 (P-6, P-7, P-12, P-24). Crossed-geometry selection rules are sampled through the analyzer rotation. DFPT parameters are not given (P-2).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reference control, spatial correlation, polarisation and DFPT frequency agree.

### B-02: Absent on bare SiC

**Check.** The grey traces in Fig. 1d and Fig. 3a at 1.58 and 2.33 eV show no line at 122 cm−1. At 1.16 eV both traces carry a comb of narrow gas lines, one of which falls near 122 cm−1 (see E-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Bare-SiC traces show no 122 cm−1 line.

### B-07: Absent on graphene on SiC, per [22]

**Claim (verbatim).** "and from graphene on SiC [22], confirming its origin in the intercalant." (p. 3)

**Internal evidence.** The paper shows no graphene-on-SiC spectrum. Its reference regions have neither graphene nor bismuthene, so they do not control for a graphene or buffer-layer origin.

**Literature.** [22] is paywalled; only its abstract was read [C-004]. It reports low-frequency Raman features of several intercalated polar metals, Bi among them, and says nothing in the abstract about bare epitaxial graphene.

**Alternatives.** A graphene or buffer-layer origin is unlikely for a line that matches a Bi-character mode, but the paper's own data do not test it.

**Standard practice.** A graphene/SiC reference spectrum below 250 cm−1 is the usual control (P-6).

**Strongest reading.** The cited absence cannot be checked here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** A graphene-on-SiC (no Bi) spectrum at 2.33 eV from 60 to 250 cm−1.
- **Summary:** The cited source could not be read beyond its abstract, and no own graphene/SiC spectrum is shown.

### B-03: Graphene has negligible influence on phonons

**Claim (verbatim).** "For simplicity, the calculations neglect the graphene capping layer, which, due to weak van der Waals bonding, has negligible influence on the phonon band structure [10, 20, 22]." (p. 3)

**Internal evidence.** The calculation without graphene gives the E mode within about 1 cm−1 of the measured line, so the neglect is adequate for that mode. The paper's own second calculation adds a graphene–bismuthene interlayer mode that the first cannot contain.

**Literature.** The abstracts of [10] and [20] [C-002, C-003] do not state this; the full texts were not read.

**Alternatives.** Agreement for the E mode could include compensating errors; no like-for-like comparison with and without graphene is shown.

**Standard practice.** Quote the E-mode frequency with and without the cap in one consistent cell (P-26).

**Strongest reading.** Graphene has little effect on the bismuthene intralayer E mode; it is not negligible for interlayer modes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 1e
- **Would settle it:** E-mode frequency with and without graphene at fixed Bi/SiC lattice constant.
- **Summary:** Holds for the intralayer E mode, not for the interlayer modes the paper itself computes.

### B-04: 81 cm−1 out-of-plane mode is Raman inactive

**Claim (verbatim).** "DFPT predicts a lower-energy zone-center optical mode of predominantly out-of-plane character at approximately 81 cm−1, which is however Raman inactive" (p. 3; Fig. 1e)

**Internal evidence.** Fig. 1e shows a Bi-character branch at about 81 cm−1 at Γ. No symmetry argument or computed Raman tensor is given.

**Literature.** Reviewer's derivation: if a mirror of C3v exchanges the two Bi sites, the anti-phase out-of-plane motion is invariant under C3 and odd under that mirror, i.e. A2, which has no first-order non-resonant Raman tensor.

**Alternatives.** A substrate that made the two Bi sites inequivalent would make the mode A1 and weakly active.

**Standard practice.** State the irreducible representation (P-24).

**Strongest reading.** As written, for equivalent Bi sites.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Symmetry makes the anti-phase out-of-plane mode A2 if the two Bi sites are equivalent.

### B-05: In and Ga have no distinct intrinsic optical modes

**Claim (verbatim).** "other intercalated 2D materials such as indium [10] or gallium [20], which crystallize in a triangular lattice, do not exhibit distinct intrinsic optical modes. Their Raman response is instead dominated by weak interface modes" (p. 3)

**Internal evidence.** Stated from the literature only.

**Literature.** The abstract of [20] says the low-frequency Raman modes of 2D Ga on SiC are "dominated by surface resonance modes, consisting primarily of out-of-phase shear modes in Ga, coupled to SiC phonons" [C-003]: these are optical modes between Ga layers, not only Ga–substrate interface modes. The abstract of [10] attributes the indenene signature to shear and breathing modes [C-002], consistent with the claim for a single In layer.

**Alternatives.** Not applicable.

**Standard practice.** Distinguish monolayer In from multilayer Ga.

**Strongest reading.** A single triangular monolayer such as indenene has no intralayer optical branch; few-layer Ga has shear modes of its own.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Reading the full text of [20] on the Ga layer count and mode character.
- **Summary:** True for monolayer indenene; few-layer Ga has intrinsic shear modes according to [20].

### B-06: B peak is independent of analyzer angle

**Check.** Fig. 1f2 shows B intensity roughly constant from −90° to 90° (radius varies by about 15%), whereas an A1 mode would vanish in the crossed position, so the E assignment is discriminated. The radial axis is unlabelled and the error bars are not defined; G (f1) varies somewhat more than B (P-22).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No extinction at any analyzer angle, as an E mode requires.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: B-02 split into B-02 and B-07
