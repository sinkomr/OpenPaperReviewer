# Phase 3: Group E, Orbital symmetry

### E-01: CB sites keep degeneracy

**Check.** Fig. 3c gives bonds 1.492-1.499 Å and angles 113.1-115.8°; Fig. 3d shows px and py within about 0.1-0.2 eV. One site is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d
- **Summary:** Small calculated offset at a nearly threefold site.

### E-02: Splitting at CNB sites

**Claim (verbatim).** "This asymmetric bonding environment, together with an out-of-plane displacement markedly smaller than that at CB sites, results in a pronounced splitting of the px - and py -derived states, as shown in Figure 3e." (Results, p. 10)

**Internal evidence.** Fig. 3c: CNB bonds 1.396, 1.401, 1.492 Å, so threefold symmetry is broken locally. Fig. 3e: px and py offset about 0.3-0.5 eV (edges and peak read at 450 dpi), against about 0.1-0.2 eV at the CB site in Fig. 3d and a 0.16 eV broadening. Which site is shown, and the spread over sites, are not given.

**Literature.** Symmetry requires some splitting for any such local environment.

**Alternatives.** The offset depends on the choice of x and y relative to the elongated bond. The authors can reply that any CNB site with one CB neighbour has this asymmetry (Results, p. 10) and that the √3 model agrees in sign (Fig. S10).

**Standard practice.** An average splitting in a bond-aligned frame over the sites is needed (P-22).

**Strongest reading.** At the displayed CNB site the in-plane p states are split by a few tenths of an eV, more than at the CB site.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e
- **Would settle it:** Bond-frame splitting for all CNB and CB sites, with its distribution.
- **Summary:** Splitting of a few tenths of an eV at one shown site; no site statistics.

### E-03: Non-local propagation

**Claim (verbatim).** "the electronic perturbation associated with substrate bonding extends beyond the immediately bonded atomic sites and propagates non-locally across the carbon network." (Results, p. 10)

**Internal evidence.** The text's own count has each CNB atom next to one CB atom, so the effect shown is a first-neighbour one. No dependence on distance is computed.

**Literature.** Not tested.

**Alternatives.** Ordinary local bond-length change.

**Standard practice.** A distance dependence would be needed for 'non-local'.

**Strongest reading.** The perturbation reaches non-bonded first neighbours.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Results p. 9
- **Would settle it:** Splitting against distance from the nearest CB atom.
- **Summary:** Shown only for nearest neighbours of bonded atoms.

### E-04: Robust across two models

**Claim (verbatim).** "The convergence of results across two structurally distinct models demonstrates that the observed orbital degeneracy lifting is a robust, physically transferable feature of the BL electronic structure." (Results, p. 11)

**Internal evidence.** Fig. S10 (√3 model) shows about 1.1 eV splitting with bonds of 1.62 and 1.48 Å under about 8% strain; Fig. 3e shows about 0.3-0.5 eV. 'Excellent agreement' holds for presence, not size. 'Observed' here means calculated.

**Literature.** Not tested.

**Alternatives.** Much of the √3 splitting is likely strain.

**Standard practice.** Both models use one method.

**Strongest reading.** Both structures give a lifted degeneracy at CNB sites.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; Fig. S10
- **Would settle it:** Quantified splittings in both models.
- **Summary:** Same sign in both models, but sizes differ about two- to fourfold.

### E-05: Splitting feeds the measured shoulder

**Claim (verbatim).** "splitting of the px - and py -derived states at the CNB sites shifts part of the in-plane σ∗ spectral weight to lower energy, contributing to the low-energy σ∗ shoulder observed experimentally in the BL." (Results, p. 11)

**Internal evidence.** Fig. 3e: at the shown CNB site the px edge lies about 0.3-0.4 eV below the py edge, so some calculated in-plane weight sits lower, near 292-293 eV. No spectrum with the splitting removed is given, and averaged over sites a splitting appears largely as broadening.

**Literature.** Not tested.

**Alternatives.** CB-CNB offset, bond-length disorder, SiC mixing.

**Standard practice.** Switch off the effect and compare (P-22).

**Strongest reading.** In the calculation one split component reaches lower energy; its share of the measured shoulder is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,e
- **Would settle it:** Simulated shoulder with and without px/py splitting.
- **Summary:** The calculation puts some weight lower; the share of the measured shoulder is not shown.

### E-06: Partial sp3 from pz distribution

**Check.** CB bond angles sum to 344°, between 360° and 328°, and Fig. S11b shows pz shifted relative to px and py.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Fig. S11b
- **Summary:** Geometry and projected DOS agree on partial rehybridisation.

### E-07: pz localised in bonding state

**Claim (verbatim).** "localizing the pz electron in a low-energy bonding state and withdrawing it from the itinerant π conduction network." (Results, p. 12)

**Internal evidence.** Fig. S11b plots states from about 285 eV upward with a core hole. It shows altered unoccupied pz weight; an occupied C-Si bonding state cannot appear there.

**Literature.** DFT work finds the first carbon layer strongly bonded and without graphene electronic properties [C-009].

**Alternatives.** Core-hole redistribution affects the plotted pDOS.

**Standard practice.** Ground-state occupied and unoccupied pDOS would show it.

**Strongest reading.** Bonding at CB removes pz from the π system, as known from prior calculations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S11b; C-009
- **Would settle it:** Ground-state pDOS across EF.
- **Summary:** The bonding state itself is occupied and not shown.

### E-08: π bonding retained at CNB

**Check.** Fig. S11c and S10c show strong pz at CNB sites; Fig. S9 is of the CB site, so it does not bear on this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S10c; Fig. S11c
- **Summary:** CNB sites keep large pz weight in the π* region.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
