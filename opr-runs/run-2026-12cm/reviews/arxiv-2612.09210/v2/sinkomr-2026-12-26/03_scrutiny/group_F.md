# Phase 3: Group F, Electrical transport

### F-01: Films with iodides conduct better

**Check.** Recomputed from Table 6: 300 K ratios to rGO are 1.53 (CuI), 1.55 (AgI), 1.31 (BiI3), 1.49 (NiI2), matching Fig. 8. "All" means these four films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Table 6
- **Summary:** The four films measured lie 31-55% above the one rGO film at 300 K.

### F-02: Enhancement for all investigated films

**Check.** Fig. 8 has CuI, AgI, NiI2, BiI3. The wording "investigated" is accurate; readers should not extend it to the other four.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** True of the four compositions investigated; the other four iodides were not measured.

### F-03: Enhanced conductance of MIx-rGO heterostructures

**Claim (verbatim).** "The electrical transport measurements reveal significantly enhanced conductance in the MIx-rGO heterostructures compared with the rGO reference" (Sec. 6)

**Internal evidence.** Sec. 8.1: transport films are drop-deposited, treated with salt and exposed to HI vapour for 10 min; the imaged samples are filtered membranes with liquid TFA/HI. No diffraction, microscopy or composition of the transport films is shown. No replicate films, thickness, geometry or film-to-film spread; no significance measure for "significantly".

**Literature.** None.

**Alternatives.** Film thickness or flake overlap differing between chips; doping by residual salt, iodine or metal; degree of reduction. The paper mentions coupling and morphology but none is tested.

**Standard practice.** Several films per composition, a salt-only or dopant control, and verification that 2D crystals are present.

**Defence.** Sec. 8.6 states that all films, rGO included, used the same GO deposition and HI reduction, differing only in the salt, and Sec. 5 leaves the origin open. This does not give replicates or show what the films contain, so the finding stands.

**Strongest reading.** These four chips conducted more than the rGO chip.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 8.1, 8.6, Fig. 8
- **Would settle it:** Replicate films with sheet resistance spread, and STEM or diffraction on the same films.
- **Summary:** One curve per composition, from films made by HI vapour rather than the imaged route, with no structural check, so the difference cannot be assigned to 2D heterostructures.

### F-04: Transport remains network-dominated

**Check.** The five curves share their shape (Fig. 8). Wording is appropriately hedged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** All curves have the same shape and order of magnitude as rGO.

### F-05: Model describes the curves

**Check.** Fits follow the data over 4-300 K, and Eq. 2 with Table 6 reproduces Fig. 8. Ref. 38 was read as an abstract [C-010]; the power-law term is the paper's addition. A five-parameter fit to a smooth curve is flexible (F-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Summary:** Dashed fits overlie the data; Table 6 reproduces the plotted 300 K values.

### F-06: Lower tunnelling barrier energy

**Claim (verbatim).** "the characteristic energy of the potential barrier k BTb is systematically lower for the films containing metal iodides-(0.12–0.27 meV) than for the rGO reference (0.40 meV)." (Sec. 5)

**Internal evidence.** Reviewer calculation: exp[-Tb/(Ts+T)] for CuI is 0.77 at 4 K, 0.91 at 20 K, 0.96 at 50 K, 0.99 at 300 K. Refitting noise-free curves generated from Table 6 with Tb forced to half or twice its value (other parameters free) reproduces them to within 2.9% at worst (under 0.4% rms).

**Literature.** None.

**Alternatives.** Trade-off between Tb, Ts, G0 and alpha.

**Standard practice.** Uncertainties and a covariance from the data (P-15).

**Strongest reading.** Fitted Tb is lower for iodide films; its physical size is weakly constrained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 6, Eq. 2
- **Would settle it:** Parameter uncertainties from the raw data, or measurements below 4 K.
- **Summary:** The fitted values are lower, but they carry no uncertainty and the barrier term varies little above 20 K.

### F-07: Charge transfer inferred from enhanced DOS

**Claim (verbatim).** "This trend together with significantly enhanced DOS in graphene conﬁned metal iodides (see Figure 7) suggest the charge transfer between graphene and crystals of metal iodides" (Sec. 5)

**Internal evidence.** Figs. 5c and 6c keep the Dirac point at E_F. In Fig. 7 the carbon DOS minimum is at E_F (within about 0.1 eV) for all four transport materials; only CoI2, not measured in transport, is clearly shifted. Fig. 7 contains no graphene-only or rGO reference against which a DOS could be "enhanced".

**Literature.** None needed.

**Alternatives.** Doping by residues or iodine, morphology (the paper's own alternatives in the same section).

**Standard practice.** A computed Bader charge and a graphene-only DOS; Hall or thermopower data.

**Defence.** "Enhanced DOS" may mean the metal-derived states near E_F (NiI2, FeI2, CoI2), and a transfer too small to see in Figs. 5-7 is not excluded. The sentence is hedged ("suggest", "might"), and Sec. 4 (last sentence) and Sec. 5 (second paragraph) leave the origin of the enhancement open; Secs. 6 and 7 do not repeat the inference.

**Strongest reading.** The calculations shown do not establish charge transfer for the films measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. 5c, Fig. 6c
- **Would settle it:** Computed charge transfer for the four transport materials and a Hall measurement of carrier density.
- **Summary:** The calculated DOS shows no resolvable doping for CuI, AgI, NiI2 or BiI3 and no reference for an 'enhanced' DOS, so charge transfer is not shown; the paper leaves the origin open.

## Group F summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
