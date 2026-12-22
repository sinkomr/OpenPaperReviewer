# Group D: Imaging and the point defect

### D-01: moiré period

**Check.** Grønborg et al. give 32.8 Å from lattice constants 2.88 and 3.15 Å [C-005]; 3.33 nm agrees within 2 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the published period.

### D-02: quasi-freestanding pits

**Check.** Krane et al. attribute decoupled MoS2 patches to vacancy islands below the layer [C-006, abstract]. The pit spectrum (Fig. 7d) has a wider gap than the pristine one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the cited work and the measured wider gap.

### D-03: defect resonance

**Check.** Fig. 7d shows one sharp peak near -1.17 V on the second pit and a flat region up to about +1.2 V. One defect is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A sharp in-gap resonance is plainly visible.

### D-04: atomic-scale contrast and point defect

**Claim (verbatim).** "The resulting current maps resolve atomic-scale contrast revealing a point defect." (Abstract)

**Internal evidence.** One THz map (1.2 × 1.0 nm, -3.0 to -5.0 pA, p. 7) shows a bright region about 0.5 nm across with internal lobes, at a site located beforehand by dI/dV (Fig. 7d). Phase 7 found lattice-period modulation across the whole frame (see D-05), so the contrast is atomic-scale. There is no noise estimate, repeat scan or comparison map over a defect-free region; these are notes on presentation and controls. The paper says "maps" but shows one THz map.

**Literature.** Sub-nanometre THz-driven contrast has been reported [C-002].

**Alternatives.** Tip shape, or contrast also present in the DC constant-height map (inset of Fig. 7d). Vb = -0.9 V sits close to the resonance at -1.17 V, so THz swings can reach it. Neither removes the contrast or the defect.

**Standard practice.** Repeat map and control region (P-5, P-7).

**Strongest reading.** As written: the THz map shows atomic-scale contrast at a point defect.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7d, e
- **Would settle it:** a repeat scan and a map on defect-free MoS2 would strengthen it.
- **Summary:** The map shows atomic-scale contrast at a site that dI/dV identifies as defective; one map, without repeat or control.

### D-05: atomic lattice resolved

**Claim (verbatim).** "The resolution of the atomic lattice in the constant height THz current map clearly demonstrates the high junction stability and atomic spatial resolution of our THz-STM." (p. 7)

**Internal evidence.** The lattice is hard to see in Fig. 7e as printed. This review extracted the 38 × 32 pixel raster, mapped colours to current with the colour bar, removed a polynomial background and Fourier transformed. A Hann-windowed transform shows three components at 3.2, 3.5 and 3.7 nm^-1, about 60° apart, near the 3.65 nm^-1 expected for a = 0.316 nm and oriented like the drawn cell. Their amplitudes (0.09, 0.04, 0.03 pA) hardly change with background order 1–4; the next peak between 2.5 and 5 nm^-1 is below 0.01 pA. Fits at these wave vectors give similar amplitudes outside the central bright feature (radius 0.25–0.35 nm) and in each half of the frame. A periodic array is visible after background subtraction. So the lattice is in the published data.

**Literature.** Lattice constant 3.15 Å [C-005].

**Alternatives.** Periodic noise would not be expected to give three wave vectors matching the lattice; a repeat scan would exclude it directly. The frame spans only about four periods.

**Standard practice.** Show the Fourier transform or a filtered image (P-15); the paper shows neither.

**Strongest reading.** As written: the lattice is resolved, though "clearly" needs processing to see.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7e; C-005
- **Would settle it:** showing the Fourier transform and a repeat scan would strengthen it.
- **Summary:** Three hexagonal lattice-period components are present across the map, though the paper does not display them.

### D-06: distorted lattice

**Claim (verbatim).** "the observed structure deviates from the expected MoS2 unit cell (black diamond in Fig.7e), suggesting local distortion of the atomic lattice." (p. 7)

**Internal evidence.** The drawn rhombus has a side of about 222 pixels at about 840 pixels per nm in a 900 dpi rendering, 0.26 ± 0.01 nm, about 17 % smaller than the MoS2 lattice constant of 0.316 nm. The panel size agrees with the frame in Fig. 7c (about 1.2 × 1.1 nm). The reference against which "deviation" is judged is therefore undersized, or the lateral scale is wrong. No undistorted lattice is imaged for comparison, and no drift or scanner calibration is given. The periodicity recovered from the map (D-05) is consistent with the undistorted lattice within its resolution.

**Literature.** MoS2 lattice constant 3.15 Å [C-005].

**Alternatives.** Electronic contrast of a defect state, tip shape, drift.

**Standard practice.** A pristine reference image (P-5, P-15).

**Strongest reading.** The contrast near the defect is not a simple lattice image.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7c, e; C-005
- **Would settle it:** a calibrated pristine-lattice map at the same settings, with a correctly scaled cell.
- **Summary:** The drawn reference cell is about 0.26 nm, not 0.316 nm, and no undistorted image is shown.

### D-07: Mo-vacancy comparison

**Claim (verbatim).** "Such an assignment is consistent with previous reports of Mo vacancies exhibiting a similar electronic structure" (p. 7)

**Internal evidence.** The defect spectrum has one sharp filled-state resonance at -1.17 V and is flat from there to the conduction band (Fig. 7d).

**Literature.** Trainer et al. report three filled in-gap resonances for Mo vacancies, at 0.4, 0.9 and 1.8 eV below the Fermi level (0.3, 0.8, 1.7 eV for a second defect), for CVD MoS2 transferred onto a Pb film (the sapphire growth substrate cleaved off before measurement) [C-004, full text]. No rigid shift reproduces a single peak with an empty window of over 1 eV.

**Alternatives.** A different charge state or substrate could change the levels, and the weak structure below -1.3 V is not analysed, but then the cited report does not show the similarity claimed.

**Standard practice.** Compare peak number, energies and spatial maps (P-6).

**Strongest reading.** A Mo vacancy is not excluded.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7d; C-004
- **Would settle it:** a reference or calculation giving a single resonance for this defect in decoupled MoS2, or atomically resolved nc-AFM.
- **Summary:** The cited work reports three resonances; the measured defect shows one.

## Group D summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
