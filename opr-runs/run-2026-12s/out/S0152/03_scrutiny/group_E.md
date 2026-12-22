# Group E: Topological Hall effect

### E-01: Residual non-collinearity from the 90 % saturation

**Claim (verbatim).** "this contribution peaks at approximately 0.6 T at 300 K, where the magnetization reaches about 90% of its saturation value rather than full saturation, indicating the presence of residual non-collinear spin components." (SI p. 7, Fig. S3e; also in the sense of pp. 8-9)

**Internal evidence.** At 0.6 T applied the M(H) of Fig. S3 is about 90 % of saturation. In Fig. S8 the in-plane curve at 300 K approaches saturation gradually near zero internal field. A net moment below Ms arises from domains and partial rotation; at 1.0 T, where the plotted M is about 98 % of its 3 T value, the residual is still about 0.65 of its peak (Fig. S3e). Incomplete saturation says nothing about the sign-definite scalar chirality S·(S x S) a topological Hall term needs. The cos 26° illustration assumes a uniform canting that is not measured.

**Literature.** No cited or opened source shows noncoplanar spins at 300 K under an in-plane field. The neutron result invoked concerns moment components near T_SR.

**Alternatives.** Domain walls and vortices with in-plane moments (Fig. 4a) are coplanar; their number falls as the field grows. Nothing in the paper measures chirality.

**Standard practice.** Independent evidence of the texture is normal for such a claim (P-4).

**Strongest reading.** The magnetization is not fully saturated at 0.6 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Figs. S3e, S7, S8
- **Would settle it:** Imaging or neutron evidence of noncoplanar order under an in-plane field at 300 K.
- **Summary:** Incomplete saturation is ordinary for a soft magnet with demagnetizing fields and domains, and does not show noncoplanar spins.

### E-02: Large topological Hall effect from noncoplanar spins

**Claim (verbatim).** "Below the spin reorientation temperature, a large topological Hall effect is observed, arising from microscopic noncoplanar spin structures." (Abstract; pp. 4, 6; Figs. 2b, S3)

**Internal evidence.** Fig. S3a: at 300 K, field along y, rho_xz rises almost linearly to a knee near 1.5 T, while M reaches about 90 % by 0.6 T. The fitted R0 μ0H + Rs M therefore saturates near 0.8 T, and the residual (1.0 µΩ cm, half of the 1.9 µΩ cm total) is that difference. Estimate: μ0 Ms = 4π e-7 x 131 x 8108 = 1.34 T. For easy-plane moments and in-plane field, saturation needs about N μ0 Ms: 0.58 T for N = 0.42 (the magnetometry crystal), but 1.34 T for N near 1 (field normal to a thin plate). The M(H) knee matches the first. The Hall knee (about 1.5 T) is closer to the second but lies somewhat beyond it. The residual is also a nearly fixed fraction of the anomalous Hall signal: 0.53, 0.52, 0.52 and 0.45 at 300, 250, 200 and 150 K, although Keff changes severalfold over this range. A shape mismatch gives that pattern. The paper does not say which specimen supplied this M(H). SI section 3 says transport and magnetization "were performed on samples with identical macroscopic geometry and comparable dimensions", but in the MR discussion (field along c); the main text ties it to MR only, and no Hall-specimen dimensions are given.

**Literature.** A related study (C-001) reports a similar 0.9 µΩ cm and states that M and Hall data came from the exact same crystal; this is the strongest reply for the authors, since it would remove the mismatch explanation for that data. The present paper does not state it for Fig. S3. A polycrystalline study (C-003) also reports a residual, largest at 400 K, above its reorientation temperature. Hall-curve residuals are known to be ambiguous (C-009).

**Alternatives.** (i) Different demagnetizing field for M and Hall data: not excluded, and even N = 1 does not give the whole knee. Extrapolating the linear part of Fig. S2d puts saturation near 1.55 T; with a linear M(H) up to 1.34 T the residual would be about 0.1 µΩ cm at 0.6 T and about 0.3 at most, not 1.0. (ii) Anomalous Hall coefficient not simply proportional to M: not tested. (iii) Scalar chirality: no texture is imaged under this geometry, and the zero-field textures at 300 K are in-plane.

**Standard practice.** Same-specimen magnetometry, a shape control and an independent probe of the texture (P-10, P-11).

**Strongest reading.** At 100-300 K the Hall resistivity does not follow the plotted magnetization curve, and a smaller part may not be explained by shape alone. That is not a demonstrated topological effect from noncoplanar spins.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S3a-c; Fig. 2b; C-001; C-009
- **Would settle it:** M(H) and rho_xz(H) on the same Hall specimen in the same orientation, shown with its dimensions, plus a second specimen of different aspect ratio: a real topological term should not follow the shape.
- **Summary:** The residual is the difference between Hall and magnetization curves saturating at very different fields; a specimen-shape mismatch, which could produce much of it, is not excluded, and no noncoplanar texture is shown.

### E-03: Temperature dependence of the THE explained by anisotropy

**Claim (verbatim).** "spin non-coplanarity becomes energetically more favorable, inducing a progressive enhancement of the THE with increasing temperature." (p. 8)

**Internal evidence.** From Fig. 2b the anomalous plateau rises from 0.29 µΩ cm at 150 K to 1.9 at 300 K and the residual from 0.13 to 1.0; their ratio stays between 0.45 and 0.53.

**Literature.** A related study (C-001) proposes a similar qualitative picture.

**Alternatives.** Scaling of the anomalous term with resistivity accounts for the growth.

**Standard practice.** A quantitative estimate linking anisotropy energy to chirality would be expected.

**Strongest reading.** The residual increases with temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 2b
- **Would settle it:** Plot the residual normalised by rho_A against temperature, and model the chirality expected for the measured Keff.
- **Summary:** The residual grows with temperature in step with the anomalous Hall signal itself, so it needs no anisotropy mechanism; none is modelled.

### E-04: Accounting for THE and Nernst effect

**Claim (verbatim).** "Our results naturally account for the large topological Hall and topological Nernst effects recently observed in this material below the spin reorientation temperature." (Conclusion, p. 11)

**Internal evidence.** The explanation is the qualitative argument of E-03. The skyrmions imaged here exist above T_SR, so they cannot account for signals below it, and the paper does not claim they do.

**Literature.** The Nernst data are those of [26] (C-001). [30] (C-003) concerns polycrystalline ribbons and reports its largest residual above the reorientation temperature.

**Alternatives.** A common shape mismatch or coefficient error would also affect a Nernst subtraction that scales with M.

**Standard practice.** An explanation should predict magnitude or a testable dependence.

**Strongest reading.** Reduced anisotropy could favour non-collinear states near T_SR; this is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: p. 8; C-001
- **Would settle it:** Imaging or calculation giving a chirality of the needed size in the transport geometry.
- **Summary:** No Nernst data, chirality measurement or model is presented, and the Hall residual itself is in doubt.

## Group E summary

- Verdicts: 0 Supported, 0 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
