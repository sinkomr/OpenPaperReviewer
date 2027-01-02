# Group C

### C-01: AFM correlations persist above TN

**Check.** Fig. 3b at 30 K shows maxima at (0,0,±5.5), and Fig. 2c a broad maximum near L ≈ 5. An AFM Mn-layer to Sb-layer correlation gives this L; form factor alone would peak at Q = 0. The top and bottom lobes differ in strength, which is not discussed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 30 K map has the interlayer AFM maximum.

### C-02: Linear Mn-Te-Mn bond identified

**Claim (verbatim).** "identify that linear Mn-Te-Mn bonds mediate coupling to antisite magnetic defects." (Abstract; Sec. V says "conclusively")

**Internal evidence.** Fig. 3b against Fig. A2. I recomputed both bond patterns (3 − Σ cos(Q·d), interlayer height 0.092c, Mn2+ form factor), and a third-neighbour shell. The second-neighbour (≈ 6.2 Å) pattern reproduces the main maxima of Fig. 3b, including lobes near (±0.5, ±1.5) and (1, −2); the nearest-neighbour pattern has the wrong in-plane period and the third shell extra structure. This is a by-eye comparison.

**Literature.** The same bond is found for Mn pairs in Sb2Te3 (C-003, fit over several bonds) and SnTe (C-004); a high-field magnetization study (C-001) finds by DFT a large AFM contribution from it.

**Alternatives.** Nearest-neighbour (≈ 4.5 Å, Mn-Te-Mn near 90°) and longer bonds: disfavoured by the pattern. Mn-layer or interlayer correlations adding intensity: not modelled.

**Standard practice.** P-12: two bonds shown, no quantitative fit or residual; "conclusively" is stronger than a visual match, and a fit would make it so.

**Strongest reading.** The dominant antiferromagnetic correlation at 30 K is along the second-neighbour Mn-Te-Mn bond between layers.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. A2; C-003; C-004
- **Summary:** The measured Q map matches the second-neighbour bond better than the alternatives.

### C-03: Isolated-dimer language

**Claim (verbatim).** "This establishes that strong AFM dimers are formed by pairs of Mn atoms that are connected by almost linear Mn-Te-Mn bonds within the septuple block." (Sec. III.B)

**Internal evidence.** The paper itself reports no dimer levels, only a continuum. In its own model each antisite spin bonds to three Mn-layer sites (about 1.8 occupied at p = 0.59), and those Mn are ferromagnetically coupled to each other, so the unit is a cluster in a network, not a pair.

**Literature.** In C-003 and C-004 dimers are established by sharp, discrete singlet-to-multiplet transitions; those are absent here.

**Alternatives.** A dimer-like Q dependence arises from any short-range pair correlation along a bond, without isolated dimers.

**Standard practice.** P-12: departs for "dimers are formed".

**Strongest reading.** Short-range AFM pair correlations along the linear bond survive at 30 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B, Fig. 3a; C-003; C-004
- **Would settle it:** Temperature and energy dependence showing discrete levels, or rewording as bond correlations.
- **Summary:** Bond correlations are shown; isolated dimers are not.

### C-04: Dimer structure-factor formula

**Claim (verbatim).** "the structure factor of an isolated magnetic dimer (proportional to cos (Q · R), where R is a vector defining the intradimer distance)" (Sec. III.B)

**Internal evidence.** An intensity cannot be proportional to cos(Q·R), which is negative. For the singlet-triplet transition of a dimer it is f²(Q)(1 − cos Q·R). The paper’s own data (zero near L = 11, Q·R ≈ 2π) follow the 1 − cos form.

**Literature.** C-003 uses the standard dimer form; [43] was not opened.

**Alternatives.** Shorthand for "modulated by cos(Q·R)".

**Standard practice.** P-9: departs.

**Strongest reading.** The modulation period is set by Q·R.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III.B; Fig. 1a,b
- **Would settle it:** Write f²(Q)[1 − cos(Q·R)].
- **Summary:** The formula should read 1 − cos(Q·R).

### C-05: Defects on the Sb site

**Claim (verbatim).** "The observed structure factor also supports the argument that magnetic defects (MnSb) are positioned in the Sb site rather than randomly lying in interstitial defects." (Sec. III.B)

**Internal evidence.** The Sb-site bond vectors reproduce Fig. 3b. No interstitial geometry is calculated.

**Literature.** The refinement in C-002 independently places Mn on Sb sites.

**Alternatives.** Randomly placed interstitials would smear the pattern; ordered interstitial sites were not calculated.

**Standard practice.** P-5: partly.

**Strongest reading.** The pattern is consistent with Sb-site Mn, which diffraction already indicates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-002
- **Would settle it:** Structure factor for candidate interstitial sites.
- **Summary:** Consistency is shown; the alternative is not computed.

### C-06: No discrete dimer levels

**Check.** Fig. 3a shows a continuum without separate peaks at 30 K; C-004 shows what resolved levels look like.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No discrete levels are visible.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
