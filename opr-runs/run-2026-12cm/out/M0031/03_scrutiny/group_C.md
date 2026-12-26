# Phase 3: Group C

### C-01: Au 6p dominance

**Claim (verbatim).** "The bands near the Fermi level are predominantly derived from Au 6p orbitals" (Abstract; p. 5; Figs. 2c,d, S9)

**Internal evidence.** In Fig. S9b the p weight is strong on the bands near E_F around K, L and H. The Γ-K and Γ-M branch crossing E_F is mixed with s, d and Ba weight. Weights are shown only as colour intensity (P-9).

**Literature.** No outside source needed.

**Alternatives.** Mixed s-p-Ba character on some branches is acknowledged in the SI as smaller contributions.

**Standard practice.** A density of states at E_F split by orbital would quantify 'predominantly'; optional.

**Strongest reading.** Au 6p is the largest component of most bands near E_F in this calculation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c,d, S9, S10
- **Summary:** The projected bands show strong Au p weight on most bands near the Fermi level.

### C-02: DOS location

**Claim (verbatim).** "The orbital-projected density of states, including the contributions from Au 5d, 6s, and 6p orbitals and Ba-derived states, is provided in the Figs. S9 and S10." (p. 6)

**Internal evidence.** Both figures, viewed in this run, plot energy against wave vector only.

**Literature.** No source needed.

**Alternatives.** None: the axes are unambiguous.

**Standard practice.** Text and figures should match (P-9).

**Strongest reading.** Orbital-projected bands are provided.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. S9, S10
- **Would settle it:** Add the projected density of states or correct the sentence.
- **Summary:** Figures S9 and S10 show orbital-projected band structures, not a density of states.

### C-03: Elemental Au comparison

**Check.** Rangel et al. describe the bands of gold around the gap as 5d below and 6sp above, with sp-like bands at the Fermi level [C-001]. No Au calculation of the authors is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The cited calculation describes gold's states as 6sp.

### C-04: pxy and pz occupation

**Check.** Fig. 2c,d: px,y branches extend below E_F while the π Dirac feature at K lies near 14.6 eV, about 3.5 eV above E_F ≈ 11.15 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d
- **Summary:** The plotted bands show this.

### C-05: Dirac crossing at K

**Check.** Fig. 2e shows a linear crossing of pz bands at K without SOC, as required for a honeycomb π manifold by the K-point symmetry.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Summary:** The crossing is visible and symmetry-expected.

### C-06: SOC gap at K

**Check.** Fig. 2f shows the crossing opened with SOC; no gap value is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Summary:** The calculated bands separate at K.

### C-07: Heavy-graphene physics

**Claim (verbatim).** "We reveal the “heavy-graphene” band physics of the anionic Au 6p honeycomb, characterized by massive Dirac bands" (p. 4)

**Internal evidence.** The paper says the feature is above E_F (p. 6); the introduction speaks of revealing 'heavy-graphene' band physics.

**Literature.** No source needed.

**Alternatives.** None.

**Standard practice.** No measurement probes these states (P-6).

**Strongest reading.** The calculation contains a gapped Dirac feature of Au pz origin high above E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f; p. 6
- **Would settle it:** Electron doping or a momentum-resolved probe of unoccupied states reaching the K-point feature.
- **Summary:** The massive Dirac bands are calculated and unoccupied, about 3.5 eV above E_F, so they do not enter the measured properties.

### C-08: Mirror-protected loop

**Check.** Figs. 3a,e show the crossing and its loop around A in the kz = π/c plane; the opposite mirror eigenvalues forbid hybridization without SOC, the standard mechanism [C-005]. The loop lies about 0.3-0.4 eV below E_F (read from Fig. 3b), so 'near E_F' is meant loosely.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,e; C-005
- **Summary:** The crossing is symmetry-protected in the calculation.

### C-09: Interlayer origin

**Check.** The pz band falls strongly from Γ to A (Fig. 2d), bringing it through the px,y-derived band at kz = π/c; this is interlayer hopping.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c,d, 3a
- **Summary:** The pz dispersion along kz produces the band inversion.

### C-10: Zak phase

**Check.** Fig. 3e shows −1 inside and +1 outside the loop. A mirror that reverses kz quantizes the phase, and the Berry phase follows from the mirror eigenvalues at kz = 0 and π/c together with a reflection-operator phase term [C-005]; the parity formula for inversion is the analogue [C-006]. That term does not depend on in-plane momentum, so the inside-outside difference is robust, while which side carries π depends on convention. The mirror origin and occupied-band number used are not stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; C-005; C-006
- **Summary:** The map changes value exactly at the loop, as expected.

### C-11: SOC gap 15-75 meV

**Claim (verbatim).** "Including spin–orbit coupling opens a momentum-dependent gap of 15–75 meV along the loop" (Abstract; Fig. 3c)

**Internal evidence.** Fig. 3c gives ≈15 meV at 0° and ≈76 meV at 30°, ratio ≈5 (P-8).

**Literature.** No outside source needed.

**Alternatives.** Values depend on functional and pseudopotential; no convergence test is shown.

**Standard practice.** A single-code PBE value is normal for this kind of statement (P-2).

**Strongest reading.** Within PBE with the experimental lattice, the SOC gap along the loop is 15-76 meV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** The calculated gap runs from about 15 to 76 meV with 60° period.

### C-12: Torus-like Fermi surface

**Claim (verbatim).** "leaving a nodal-line-derived torus-like Fermi surface" (Abstract; Fig. 3d)

**Internal evidence.** Fig. 3d shows the ring. Along A-L in Fig. 3b the upper anticrossed branch stays within roughly 0.1 eV of E_F, so the sheet's connectivity is sensitive to small shifts of E_F.

**Literature.** No outside source needed.

**Alternatives.** A shift of E_F by the amount implied by the fitted n − p (D-04) could change the sheet topology; no rigid-shift test is shown.

**Standard practice.** No quantum oscillation or photoemission measurement; the statement is a calculation (P-7).

**Strongest reading.** PBE predicts a torus-like sheet around A derived from the gapped loop.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** The calculated Fermi surface has a ring-shaped electron sheet around A.

## Group C summary

- Verdicts: 10 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-08, C-12
- Registry changes made in this phase: none
