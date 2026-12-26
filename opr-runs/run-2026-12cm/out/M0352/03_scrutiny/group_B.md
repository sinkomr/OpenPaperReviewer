# Group B: Reciprocal space maps and lattice parameters

### B-01: LSMO pseudomorphic

**Check.** The LSMO spot sits at the STO Qx in all three maps (Fig. 2a–c); quoted a = 3.903–3.906 Å matches a_STO. The c value agreement with [19] (C-010) was not checked; the source was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** LSMO and STO peaks share Qx in all maps.

### B-02: 5 nm film coherent

**Check.** The BTO streak lies under the substrate CTR (Fig. 2a); a = 3.906(2) Å, c/a = 4.140/3.906 = 1.0599. The strained c agrees with Petraru et al. [C-003] (4.143 Å predicted, 4.166 Å measured).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peak position and values are consistent with a coherent film.

### B-03: Film-averaged c/a

**Claim (verbatim).** "The film-averaged c/a decreases from 1.060 to 1.054 and 1.039 for the 5, 8 and 17 nm films" (Abstract; Table II)

**Check.** Recomputed: 4.140/3.906 = 1.060, 4.126/3.916 = 1.054, 4.093/3.939 = 1.039 (P-9). These are single-Gaussian centroids of an intensity-weighted peak; the quoted ±0.001 is a fit uncertainty, with no term for alignment or the choice of fit (P-2). The LSMO a spread of 0.003 Å suggests a systematic of order 0.001 in c/a, which does not affect the trend (0.021 from 5 to 17 nm).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ratios recompute and the trend is many times the uncertainty.

### B-04: Continuous distribution of strain states

**Claim (verbatim).** "In the 17 nm film, the intensity extends continuously from the substrate CTR to the vicinity of the bulk position [Fig. 2(c)], indicating a continuous distribution of strain states rather than a single relaxed lattice." (Sec. III, p.2)

**Internal evidence.** Fig. 2c shows a broad BTO spot; Fig. 3a shows Qz-slice centres. The film-averaged a moves from 3.906 to 3.939 Å, so mean relaxation is shown.

**Literature.** XRD widths combine tilt, lateral size and strain terms (Moram and Vickers [C-012], abstract read). Kaganer et al. [C-004] describe widths from distortion variations around dislocations.

**Alternatives.** Mosaic tilt and finite lateral coherence. Own estimate from Table I (FWHM 0.749° = 0.0131 rad) at (103), Qx = 2π/3.939 = 1.595 Å^-1, Qz = 6π/4.093 = 4.605 Å^-1. If all tilt: ΔQx = Qz·Δω = 0.060 Å^-1, or Δa = a·ΔQx/Qx = 0.15 Å. If all lateral size: ΔQx = Q(002)·Δω = 3.07 × 0.0131 = 0.040 Å^-1, or Δa = 0.10 Å. Either is as large as the whole coherent-to-bulk range, 0.090 Å. Nothing in the paper separates these terms from a spread of a.

**Authors' best reply.** The centroid moves to a = 3.939 Å while specular fringes give a coherent part of about half the film at a_STO (Table II), so the film is not one uniformly relaxed lattice. That is accepted: at least two states coexist. It does not show that the distribution is continuous.

**Standard practice.** Several reflections or a forward model (P-11); a coherent film through the same analysis (P-4).

**Strongest reading.** The average lattice has partly relaxed and the material is structurally disordered; some spread of strain around dislocations is expected. The shape of the spot does not by itself give the distribution of lattice parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 2c, Fig. 3a; C-012
- **Would settle it:** Fit the RSMs, or several reflections, with tilt, lateral coherence length and strain spread as separate terms.
- **Summary:** Non-uniform relaxation is shown; continuity is not, because tilt and finite size alone can give a diffuse (103) width this large.

### B-05: Continuum along the elastic line

**Claim (verbatim).** "the added material spans a continuum of strain states along the elastic line of BTO." (Sec. V, p.4)

**Internal evidence.** Slice centres run smoothly from (3.905, 4.155) to (3.988, 4.041) in Fig. 3a. The 17 nm coherent point (3.905, 4.103) lies about 0.05 Å below this line and is not discussed; the 0.025 Å agreement quoted in Sec. III covers only whole-film and relaxed points.

**Literature.** See [C-012].

**Alternatives.** As B-04 and B-06: slice centres of a single broadened spot also form a smooth line.

**Standard practice.** A local probe or forward model (P-11).

**Authors' best reply.** Dislocation strain fields vary continuously, so a range of local strains is expected [C-004]. This makes some continuum plausible; it does not show that the states lie on the elastic line, which rests on the slice path (B-06).

**Strongest reading.** Relaxed material exists and, on average, has larger a and smaller c than the coherent state, as elasticity expects; the whole-film points show this.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Table I; C-012
- **Would settle it:** Strain-resolved local measurement (for example TEM strain mapping) or an RSM forward model with tilt and size.
- **Summary:** A relaxed and heterogeneous film is shown; a one-to-one continuum of (a, c) states is not.

### B-06: Elastic response from slope

**Claim (verbatim).** "This trend indicates that the out-of-plane lattice parameter follows the local in-plane parameter through the elastic response of BTO." (Sec. III, p.3)

**Internal evidence.** The quoted slope dc/da = −1.2 to −1.5 gives ν = x/(2+x) = 0.375–0.43, which recomputes.

**Literature.** The paper's range 0.96–1.84 for 2C13/C33 [6], [21] (C-007, C-008) is wide; the sources were not opened, so the range is unverified.

**Alternatives.** Own estimate, assuming independent Gaussian tilt (FWHM 0.749°) and a finite-thickness width along Qz of FWHM 2π·0.886/L. For one lattice, the slope of the slice centres is dQx/dQz = −Qx·Qz·σθ²/(Qx²σθ² + σz²), σθ = 0.0056 rad. L = 5, 8, 12, 17 nm give −0.10, −0.24, −0.49, −0.83. The path in Fig. 3a has dQx/dQz = −0.26 (end points converted to Q). In (a, c), −0.24 is dc/da = (c/a)(Qx/Qz)/(dQx/dQz) = −1.5; over L = 5–17 nm dc/da runs from −3.7 to −0.4. The assumed L, and the assumption that the whole rocking width is tilt, are the main sensitivities. The observed slope is therefore within reach of this artefact, though the estimate does not show that the artefact produces it.

**Standard practice.** The 5 nm map, a coherent control, is not put through the slice analysis (P-4).

**Strongest reading.** The path is compatible with an elastic relation; it is not evidence for it until broadening is excluded. The whole-film points (slope from 5 to 17 nm: (4.093−4.140)/(3.939−3.906) = −1.4) do follow an elastic-like trend for the averages.

**Authors' best reply.** Table II centroids, which symmetric broadening does not move to first order, give the same slope. This establishes the narrower statement that the film-averaged c follows the film-averaged a; it does not reach the "local" parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Table I
- **Would settle it:** Run the same slice analysis on a forward model with one lattice, measured tilt and finite thickness, and on the coherent 5 nm map.
- **Summary:** Film averages follow an elastic-like slope; the local relation from slice centres could also arise from tilt plus finite-thickness broadening.

### B-07: Relaxed part c/a = 1.026

**Claim (verbatim).** "the relaxed part of the 17 nm film reaches 1.026." (Abstract; Table II)

**Internal evidence.** 4.079/3.975 = 1.026. The mean constraint reproduces it: with coherent weight f at (3.905, 4.103), a_rel = (3.939 − 3.905 f)/(1 − f). f = 8.6/17 = 0.51 gives a_rel = 3.974 Å and c/a ≈ 1.027. The range of t_coh (7.5–10.1 nm) gives 1.022–1.030. This treats the coherent thickness as a volume fraction. The same step fails for the 8 nm film: f = 7.4/8 would need a_rel ≈ 4.05 Å against 3.923 Å in Table II, so the weight is not reliable.

**Literature.** None cited.

**Alternatives.** The value depends on the two-Gaussian model and on the broadening discussed in B-04. The RHEED growth front ends at 3.943 Å, not 3.975 Å; the paper offers lateral coexistence or relaxation on cooling and says it cannot distinguish them.

**Authors' best reply.** For the 17 nm film the mean position and the paper's own coherent thickness reproduce 1.026. The reply has force, but it depends on coherent-thickness fits shown only in the SI and on a weighting that does not hold at 8 nm.

**Standard practice.** Table II gives no uncertainty for relaxed-part values (P-2, P-6); SI-02 was not available.

**Strongest reading.** The non-coherent part of the 17 nm film has c/a below the film average of 1.039; 1.026 is a two-component model value, plausible but without an uncertainty or a sensitivity test.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II, Table I
- **Would settle it:** Quote the fit uncertainty and repeat the decomposition with the coherent weight varied.
- **Summary:** A relaxed part below the 1.039 average is shown; 1.026 is a two-component model value without uncertainty or sensitivity test.

### B-08: Local relaxation about 90%

**Claim (verbatim).** "The local relaxation degree reaches about 90% in the most relaxed regions." (Sec. IV, p.4)

**Check.** This is the last point of the Fig. 3a slice path, (3.988 − 3.905)/0.090 = 92%. It is the centre of the outermost Qz slice, where the diffuse intensity is weakest and where tilt and size broadening most affect the centre (see B-04). No uncertainty and no second method is given (P-11). The RHEED growth front reaches only 42%.

**Authors' best reply.** The relaxed-part mean is R = 78% (Table II), so its upper tail would exceed that. That mean is itself a model value (B-07) and does not fix 90%. Neither the abstract nor Sec. V uses the 90% figure, so no conclusion changes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Local strain mapping by TEM.
- **Summary:** A tail slice centre in a broadened peak does not establish a local lattice parameter.

### B-09: No a domains seen

**Check.** The expected a-domain (103) position (Qx ≈ 1.56, Qz ≈ 4.72 Å^-1) is inside the plotted window of Fig. 2a–c and shows no BTO feature. The statement is about non-detection only; no detection limit is given, and weak intensity there could be hidden by substrate streaks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No feature at the expected position in the maps.

### B-10: Bulk position value

**Claim (verbatim).** "toward the bulk BTO position (a = 3.988 Å, c = 4.041 Å)" (Sec. III, p.2-3)

**Check.** Sec. I gives bulk a = 3.995 Å, c = 4.039 Å (ICDD), and Fig. 3a puts the star there. The values (3.988, 4.041) quoted here coincide with the last diffuse slice centre in Fig. 3a. The 90% figure of B-08 uses the path end, so the slip does not change R values in Table II.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. I, p.1; Fig. 3a
- **Would settle it:** Correct the text to one set of bulk values.
- **Summary:** The quoted bulk values disagree with those on p.1 and in Fig. 3a.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-07
- Registry changes made in this phase: none
