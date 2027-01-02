# Phase 3: Group F, DFT and mechanism

### F-01: Bulk band crossings in DFT

**Claim (verbatim).** "DFT calculations reveal Dirac-like and hourglass Dirac band crossings near the Fermi level for the bulk" (Abstract; p. 14, Fig. 4c)

**Internal evidence.** Fig. 4c shows degeneracies at zone-boundary points within about 0.1 eV of E_F and, along X–S, pairs of bands exchanging partners. The panel has no zoom on the neck and the functional is not stated.

**Literature.** Li et al. derive and compute an hourglass Dirac loop and nodal lines for isostructural Ta3SiTe6 and Nb3SiTe6 [C-002]; an earlier study reports nodal lines in Ta3GeTe6 [C-004].

**Alternatives.** Not applicable to a calculation.

**Standard practice.** Functional, structure parameters and a zoomed panel would help; optional.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4c and prior theory for the family agree.

### F-02: Topologically non-trivial surface states

**Claim (verbatim).** "surface-projected spectral functions shown in Figure 4(g) demonstrate topologically nontrivial states localized at the (001) surface." (p. 14, Fig. 4g)

**Internal evidence.** Fig. 4g shows sharp features over a bulk continuum. None is labelled, no invariant or symmetry indicator is computed, and no connection to the bulk crossings is traced.

**Literature.** Drumhead-like surface states are predicted for the family [C-002], and weak-topological-insulator surface states for Nb3XTe6 [C-007].

**Alternatives.** Ordinary surface resonances or dangling-bond states look similar.

**Standard practice.** Invariant calculation (P-17).

**Strongest reading.** The calculated (001) surface spectrum has surface-localised states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g
- **Would settle it:** Z2 indices or symmetry indicators, and the surface branches identified against the bulk projection.
- **Summary:** Surface-weighted features are shown; their non-trivial character is not demonstrated.

### F-03: Spin-split surface states in DFT

**Claim (verbatim).** "Rashba-type spin splitting induced by the surface inversion-symmetry breaking, leading to spin-polarized surface states." (Abstract; p. 14, Fig. 4h)

**Internal evidence.** Fig. 4h shows surface branches split into oppositely coloured pairs. A surface breaks inversion and Ta and Te carry strong spin–orbit coupling, so splitting is expected. The plotted spin component and termination are not stated, no branch is fitted to a Rashba form and only one momentum direction from Γ̄ is shown per segment, so “Rashba-type” is a loose label.

**Literature.** The odd-in-momentum coupling of inversion-broken surfaces is reviewed in [C-001]; spin-polarized surface states were measured in the sister compounds [C-007].

**Alternatives.** Not applicable to a calculation.

**Standard practice.** Spin texture on a constant-energy contour would show locking; optional.

**Strongest reading.** As written, read as “spin-split surface states”.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Calculated surface bands are spin-split, as symmetry requires.

### F-04: DFT endorses ARPES

**Claim (verbatim).** "revealing multiple symmetry-protected band crossings, which endorse our ARPES results." (p. 14)

**Internal evidence.** Calculation and spectra are on different figures with different paths (ARPES: R–Γ, Y–Γ, X–Γ; DFT: Γ–X–S–Y–Γ–Z–U–R–T–Z, with no Γ–R segment). No Fermi-level alignment, band velocity or crossing energy is compared.

**Literature.** Not needed.

**Alternatives.** Agreement in the existence of crossings is expected for almost any multiband metal.

**Standard practice.** Overlay (P-7).

**Strongest reading.** Both show several dispersing bands near E_F.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1; paper: Fig. 4c
- **Would settle it:** Calculated bands overlaid on the ARPES cuts at the measured kz, with any E_F shift stated.
- **Summary:** No overlay or quantitative comparison between calculation and spectra is shown.

### F-05: Surface symmetry breaking drives the nonreciprocal transport

**Claim (verbatim).** "with the inversion-symmetry breaking at the surface as the driver of this nonreciprocal transport behavior." (Abstract; title; pp. 15–17)

**Internal evidence.** The argument is that DFT finds spin-split surface states and a second-harmonic signal exists. No measurement ties them. The bulk is centrosymmetric and metallic, so the top and bottom surfaces of a 22 nm flake carry opposite polar vectors; their contributions cancel unless the two differ (substrate, contacts, oxidation), and the bulk shunts the current. Neither point is discussed, no estimate of the expected χ or of the surface share of the current is made, and no thickness or gate dependence is measured.

**Literature.** Thermoelectric second-harmonic signals from Joule heating are a known contribution [C-008].

**Alternatives.** Nernst effect from a vertical temperature gradient; contact or thickness asymmetry; Hall pickup from tilt (for the DC data). None is tested.

**Standard practice.** P-3, P-4, P-16.

**Reply from the paper.** The bulk is centrosymmetric (p. 15), so an intrinsic nonreciprocity would have to come from a surface, and DFT gives spin-split surface states (Fig. 4h) with a signal of matching angular form (Fig. 3e). This presumes that the signal is intrinsic. A Nernst voltage needs no inversion breaking in the band structure and has the same form, so the reply does not establish the driver.

**Strongest reading.** A surface-inversion-breaking mechanism is a symmetry-allowed hypothesis for the in-plane-field signal. It has not been shown to be the cause.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2c; paper: Figs. 3, 4; paper: Eq. (3); C-008
- **Would settle it:** χ as a function of flake thickness and of top/bottom surface asymmetry (gate, encapsulation), with thermal signals measured and subtracted.
- **Summary:** Nothing isolates a surface contribution or excludes bulk, thermal and geometric origins.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03, F-05
- Registry changes made in this phase: none
