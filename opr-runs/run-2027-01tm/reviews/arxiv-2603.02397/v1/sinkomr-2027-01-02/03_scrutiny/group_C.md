# Phase 3: Group C (Bulk electronic structure)

### C-01: DFT bismuthene bands

**Claim (verbatim).** "the valence band (VB) near the Fermi level, primarily composed of Bi px /py orbitals, splits into two bands (S1 and S2 ) with an energy separation of 0.37 eV" (Sec. II B, Fig. 3a)

**Internal evidence.** Fig. 3a shows the two px/py maxima at K separated by about 0.37 eV and an indirect gap of about 0.54 eV.

**Literature.** Consistent in character with published bismuthene band structures [C-001, C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-001; C-007
- **Summary:** The plotted bands show the splitting and match published bismuthene results.

### C-02: DFT p-doping

**Claim (verbatim).** "the S1 band lies slightly above the Fermi level as a result of substrate-induced p-doping, consistent with ARPES measurements [23]" (Sec. II B)

**Internal evidence.** Fig. 3a has one hole pocket above zero and no compensating electron states, and the methods do not say how the energy zero was set. A neutral slab should not show this by itself, so the zero may have been shifted to experiment (an inference of this review).

**Literature.** Tilgner et al. measure strong p-doping and attribute it to substrate polarization; they apply a rigid band shift to match ARPES [C-006].

**Strongest reading.** Experiment shows p-doped bismuthene; the calculated bands agree after alignment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Sec. IV; C-006
- **Would settle it:** State how E_F was obtained in the calculation.
- **Summary:** The hole doping is measured in [23]; the calculation does not show what produces it.

### C-03: DFT with graphene

**Claim (verbatim).** "The results reveal n-type doping of graphene and negligible interlayer hybridization, confirming weak van der Waals interaction between the layers." (Sec. II B)

**Internal evidence.** The SI figures were not supplied; the model also strains graphene by about 8 %.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II B
- **Would settle it:** SI Fig. S6b-e with the orbital-projected bands.
- **Summary:** The calculation with graphene is only in supplementary material.

### C-04: STS band edges

**Claim (verbatim).** "including the upper valence band state (S1 ) at +0.1 V and a nearly constant DOS region above S1 . The onset near +0.5 eV corresponds to the bulk conduction band of bismuthene" (Sec. II B, Fig. 3c)

**Internal evidence.** The upper upturn is clear on the island and absent on EG/H/SiC. The shoulder assigned to S1 at +0.07 to +0.10 V sits where the inelastic gap ends; Fig. 5f shows EG/H/SiC, which has no bismuthene, rising along the same curve up to about +0.1 V.

**Literature.** The inelastic gap of graphene extends to about ±63 mV before broadening [C-011]; with 12 mV rms modulation its shoulder lands near +0.1 V.

**Alternatives.** The S1 shoulder could be only the phonon-gap edge followed by a flat in-gap background.

**Standard practice.** Separate the two, for example by normalizing to the EG/H/SiC line shape or by showing the feature move with doping (P-10).

**Defence (Phase 7).** The upturn near +0.5 V is absent on EG/H/SiC (Fig. 3c), and the calculation (Fig. 3a) and published hole doping [C-006, C-007] put the valence maximum between E_F and about +0.1 eV whether or not STS resolves it. The gap size therefore stands; what remains is a caveat on reading the +0.1 V shoulder as S1.

**Strongest reading.** A conduction-band onset near +0.5 to +0.6 V and a low, flat DOS below it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 5f; C-011
- **Would settle it:** Spectra with a tip or setpoint that suppresses the inelastic channel, or a doping shift of the S1 edge.
- **Summary:** The conduction onset is visible; the +0.1 V shoulder read as S1 coincides with the end of the graphene phonon gap.

### C-05: SOC splitting from STS

**Claim (verbatim).** "the SOC splitting (∆s = 0.34 eV), in good agreement with the DFT calculations" (Sec. II B, Fig. 3d)

**Internal evidence.** Fig. 3d: S2 −0.25 V, S1 +0.10 V, Δ ≈ 0.35 eV. Fig. 3c: S2 −0.19 V, S1 +0.07 V, Δ ≈ 0.26 eV (reading ±0.02 V each). Both features are weak shoulders next to the phonon gap and the graphene dip; no uncertainty is given.

**Strongest reading.** Shoulders compatible with the calculated splitting to about ±0.1 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 3d
- **Would settle it:** One stated procedure for locating S1 and S2, with its spread over spectra and islands.
- **Summary:** Fig. 3d gives about 0.35 eV, but the markers of Fig. 3c give about 0.26 eV.

### C-06: Bulk gap of about 0.5 eV

**Claim (verbatim).** "the island interior is characterized by a large bulk band gap of approximately 0.5 eV" (Discussion, p. 8)

**Internal evidence.** Gap markers read: Fig. 3c 0.57 eV, 3d 0.47 eV, 4a 0.39 eV, 4c 0.52 eV, 4d 0.50 eV; DFT 0.54 eV. No extraction uncertainty is given. The lower edge is the shoulder discussed under C-04.

**Literature.** Gehrig et al. give only an ARPES lower limit for the capped gap and argue for a value near the uncapped 0.8 eV [C-007].

Uncapped bismuthene on SiC shows about 0.8 eV in STS [C-001], so the smaller capped value is not what the uncapped benchmark alone would suggest; reduced quasiparticle gaps under a screening layer are conceivable (recollection, not checked).

**Defence (Phase 7).** The lower edge does not need the STS shoulder: published hole doping puts the valence maximum above E_F [C-006, C-007], and the spectra and calculation (Sec. II B, Fig. 3a) keep it below about +0.1 eV. With conduction onsets of about +0.5 to +0.6 V (Figs. 3c-d, 4c-d) the gap is about 0.4 to 0.6 eV, which is what "approximately 0.5 eV" says.

**Strongest reading.** As written, with an uncertainty of about ±0.1 eV that the paper does not state.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3c, 3d, 4a, 4d; C-006; C-007; C-001
- **Summary:** Onsets and the bounded valence maximum give 0.4 to 0.6 eV; no uncertainty is stated.

### C-07: Gap independent of island size

**Claim (verbatim).** "the bulk band gap of bismuthene remains essentially insensitive to the island’s lateral dimensions" (Sec. II C, Fig. 4a)

**Internal evidence.** The three spectra share both onsets within about 0.05 V. One spectrum set per island, interior only. Reference [39] is a review on correlation effects that was not relied on.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Three islands of 22 to 55 nm give the same onsets to reading accuracy.

### C-08: Dirac point of hydrogen-intercalated graphene

**Claim (verbatim).** "the small dip around +0.25 eV can be associated with the Dirac point ED [38]" (Sec. II B, Fig. 3c)

**Internal evidence.** A small dip at +0.25 V is visible.

**Literature.** Goler et al. identify the dI/dV minimum with the Dirac point, but on their sample at about +13 mV, so [38] supports the method and not the value [C-009]. With the inelastic offset the Dirac energy would be about 0.25 − 0.06 = 0.19 eV [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-009
- **Summary:** A hedged assignment consistent with p-type quasi-free graphene.

### C-09: Dirac point of graphene on bismuthene

**Claim (verbatim).** "The dip at -0.16 V attributed to the Dirac point (VD ) for the n-doped graphene on top of the bismuthene layer [23]." (Sec. II B, Fig. 3d)

**Internal evidence.** The dip is visible and labelled V_D.

**Literature.** ARPES finds n-doped graphene over bismuthene [C-007]. In tunneling through graphene's inelastic channel the Dirac energy is e|V_D| minus the phonon energy, about 0.10 eV here [C-011]; the paper quotes only the bias.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-006; C-007; C-011
- **Summary:** A dip at negative bias fits the n-doping seen by ARPES.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
