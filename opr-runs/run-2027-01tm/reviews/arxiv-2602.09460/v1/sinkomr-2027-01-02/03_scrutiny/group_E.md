# Phase 3: Group E, Topological Nernst effect

### E-01: Topological Nernst signal of 0.43 uV/K

**Claim (verbatim).** "a substantial topological Nernst signal of ~ 0.43 µV K-1 persists above room temperature" (Abstract, p.1)

**Internal evidence.** p.13 states the split S_xy = S0 (proportional to H) + anomalous (proportional to M) + topological, and Fig. S2 shows S_xy(H) with M(H) at 300 K and the residual. Fig. 5b gives 0.39 at 300 K and 0.43 at 325 K, the only point above room temperature. The peaks differ between field branches (0.38 and 0.22 uV/K). No uncertainty, scaling factor, ordinary slope or M(H) at other temperatures is given, and S_xy at 325 K is absent from Fig. 1f.

**Literature.** Humps of this kind also arise from inhomogeneous or multi-component anomalous responses [C-002].

**Alternatives.** See E-04.

**Standard practice.** Stated procedure, M(H) from the same film at each temperature, uncertainty on the residual (P-22).

**Strongest reading.** After a magnetization-proportional subtraction, a residual of up to about 0.4 uV/K remains near 0.3 T at 300-325 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, S2; C-001; C-002
- **Would settle it:** Publish S_xy(H), M(H) and the fitted terms at every temperature.
- **Summary:** A hump-shaped residual exists, but its extraction is only partly documented and calling it topological is not shown.

### E-02: Linear temperature dependence

**Check.** Fig. 5b shows 150, 200, 225, 250, 300, 325 K and is roughly linear. The Nernst data also include 160, 175 and 275 K, whose residuals are not shown or explained; no error bars.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** All temperatures with uncertainties.
- **Summary:** Six temperatures are shown; 160, 175 and 275 K, measured elsewhere, are absent without reason.

### E-03: THE and TNE peak near 0.3 T

**Check.** Fig. 5a peaks near 0.3 T, as does the Hall residual of ref. [16] Fig. 6a [C-001]. Both residuals come from the same kind of subtraction against M, so this is not an independent confirmation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a; C-001
- **Summary:** Ref. [16] Fig. 6a and Fig. 5a both peak near 0.3 T.

### E-04: Real-space Berry curvature from spin textures

**Claim (verbatim).** "persisting above room temperature indicates the presence of additional involvement of real-space Berry curvature from nontrivial spin-textures." (Conclusion, p.14)

**Internal evidence.** No texture is observed and no test separates a textured from a textureless response. The abstract says only "possible existence"; the conclusion says "indicates the presence".

**Literature.** Ref. [16] reports out-of-plane as the hard direction (1.3 T against 0.2 T in plane) and multistep hysteresis loops near zero field [C-001]. Inhomogeneity can mimic topological signals [C-002]. Skyrmion bubbles cited there are for nanorods at 115-144 K, not these films.

**Alternatives.** (1) Magnetization rotating from an in-plane easy axis with an anisotropic Nernst tensor, so that S_xy is not proportional to the projected M. (2) Two magnetic components or interface layers with different coefficients. (3) Mismatch between the magnetometry piece and the device. None is tested.

**Standard practice.** Minor loops, angle-dependent transport, imaging, or a two-component fit (P-23).

**Strongest reading.** A spin-texture contribution is possible but not demonstrated; the abstract's wording is close to this, the conclusion's is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, S2; C-001; C-002
- **Would settle it:** Magnetic imaging of the film at 300 K near 0.3 T, or a demonstration that hard-axis rotation cannot produce the residual.
- **Summary:** Spin textures are one possible explanation; none was imaged and ordinary multi-component responses are not excluded.

### E-05: Extraction described in SI section 2

**Claim (verbatim).** "are ordinary, anomalous and topological Nernst components respectively (see Section 2 of SI for details)." (Topological Nernst effect, p.13)

**Internal evidence.** SI section 2 covers fabrication and measurement; section 3 holds only the captioned plot Fig. S2. The main text does state the split (ordinary proportional to H, anomalous to M) and Fig. S2 shows the 300 K curves; fit ranges, scaling factor and ordinary slope are not in the supplied paper.

**Literature.** None needed.

**Alternatives.** The omission may be a missing paragraph; the arXiv listing has no ancillary files.

**Standard practice.** Full description of the subtraction (P-5).

**Strongest reading.** The decomposition S = S0 + S_A + S_T and what each term scales with are stated on p.13; the promised details are not given. The effect on the 0.43 uV/K value is judged at E-01.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI section 2, p.19-20; paper: p.13; paper: Fig. S2
- **Would settle it:** Add the procedure: fit ranges, M data, scaling factor, ordinary slope.
- **Summary:** SI section 2 says nothing about the topological term; only the one-line split on p.13 and Fig. S2 describe it.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
