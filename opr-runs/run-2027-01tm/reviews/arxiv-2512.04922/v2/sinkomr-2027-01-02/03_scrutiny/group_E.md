# Phase 3: Group E, Band structure and mechanism

### E-01: Pristine slab has a gapless Dirac cone

**Check.** The calculated 5 QL bands show the cone; the Fermi level sits near the Dirac point, unlike the n-type films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** The calculated 5 QL bands show the cone; the Fermi level sits near the Dirac point, unlike the n-type films.

### E-02: C60 gives hybridisation and flat bands

**Claim (verbatim).** "Adding a C60 interface leads to hybridisation near the Dirac point and the emergence of flat bands near the Fermi level" (Sec. IV, Fig. 3e)

**Internal evidence.** Fig. 3e shows flat lines near -0.1 and -0.14 eV. No orbital projection; the panel is at -1 V, not zero bias.

**Literature.** Latzke [C-006] reports dispersive C60 valence bands on Bi2Se3, unlike flat bands.

**Alternatives.** Nearly isolated molecular levels in a periodic supercell.

**Standard practice.** Orbital-projected bands and a zero-bias panel (P-11).

**Strongest reading.** C60 levels lie close below E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Would settle it:** Projected band structure at zero bias.
- **Summary:** Flat molecular bands appear about 0.1-0.15 eV below E_F; hybridisation with the surface state is not demonstrated.

### E-03: Bias makes flat bands more pronounced

**Claim (verbatim).** "a 1 V built-in bias makes the flat bands much more pronounced" (Sec. IV)

**Internal evidence.** Fig. 3 has bare, C60 at -1 V, and MnPc panels only.

**Literature.** None.

**Alternatives.** Flat bands present without bias.

**Standard practice.** Show both (P-11).

**Strongest reading.** Flat bands exist in the -1 V calculation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d-f
- **Would settle it:** The zero-bias panel.
- **Summary:** No zero-bias Bi2Se3/C60 band structure is shown to compare with.

### E-04: Flat bands enhance SOI and Berry curvature

**Claim (verbatim).** "The molecular gating leads to the formation of flat bands near the Fermi level, which can result in strongly correlated effects, enhanced SOI and Berry curvature." (Fig. 3 caption)

**Internal evidence.** Only band dispersions are shown.

**Literature.** [18] concerns symmetry-derived Berry curvature at oxide (111) interfaces [C-013], not molecular levels.

**Alternatives.** Flat weakly coupled molecular levels need not affect surface-state SOI.

**Standard practice.** Compute Berry curvature and surface-state splitting (P-8).

**Strongest reading.** The text states a possibility ("can result in", Fig. 3 caption; "may be partly localised", Sec. IV). Every reported result stands without it; the headline inference is judged under E-05.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d-f
- **Would settle it:** Calculated Berry curvature and surface-state spin splitting with and without C60.
- **Summary:** Neither Berry curvature, spin splitting nor correlation is computed or measured.

### E-05: Changes to Berry curvature and/or Rashba splitting

**Claim (verbatim).** "indicating changes to the Berry curvature and/or Rashba splitting around the hybridisation points" (Abstract)

**Internal evidence.** No Hall anomaly, nonlinear transport or ARPES. Fig. 3e (C60 model at -1 V) shows doubled branches near Γ, but the paper does not mention, quantify or relate them to tau_so; one covered face under a field makes top and bottom surfaces inequivalent, so doubling alone does not show Rashba splitting at the hybridisation points. The premise (stronger SOI despite longer mean free path) is what a scattering rate following D would give (D-07).

**Literature.** Organic overlayers can alter spin-orbit effects in metals [C-012]; that does not establish it here.

**Alternatives.** Higher mobility at fixed spin splitting (n-p); for p-n a Dyakonov-Perel reading allows a splitting about 1.25 times larger (D-07), on an assumed mechanism and an unsourced D.

**Standard practice.** A direct probe of splitting or curvature, or a quantitative calculation matching tau_so (P-6, P-8).

**Strongest reading.** Interfacial changes of band structure are possible; neither named quantity is shown to change.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Table 1
- **Would settle it:** Surface-state splitting from ARPES or quantum oscillations, or a computed splitting that reproduces the fitted fields.
- **Summary:** No Berry curvature or Rashba splitting is measured or quantified, and the spin-orbit length that the inference starts from is essentially unchanged.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
