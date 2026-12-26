# Group A: equilibrium state, geometry and static analysis

### A-01: field changes the ultrafast response

**Claim (verbatim).** "Here, we demonstrate that a small in-plane magnetic field applied to a weakly anisotropic AFM, GdRh2 Si2 , significantly alters the ultrafast spin dynamics of the antiparallel Gd 4f moments" (Abstract)

**Internal evidence.** Fig. 2 shows raw pumped/unpumped ratios that change with field: the zero-field Ψ_II curve has large oscillations that disappear by 0.1–0.2 T, and new structure appears in Ψ_I at 0.4 T. This is visible before any modelling.

**Literature.** Field effects on laser-driven dynamics at a spin-flop are known in a ferrimagnet [C-006]; that does not bear on whether this effect occurs here.

**Alternatives.** Sampling a different domain population at each field would also change the curves (see A-05); it is still a field effect. Flux drift is removed by the unpumped normalization inside each scan (p. 11).

**Standard practice.** Fig. S2 gives a geometry where field does not change the response (P-5). No replicate at another spot (P-2) is needed for this qualitative claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Raw pump–probe curves change clearly with field in the reported geometry.

### A-02: metamagnetic transition

**Claim (verbatim).** "while undergoing a metamagnetic transition" (Abstract)

**Internal evidence.** Fig. 1C shows a steep intensity exchange between 0.05 and 0.2 T. The body calls it a spin-flop to a perpendicular orientation (p. 5).

**Literature.** Kliemt et al. report a continuous reorientation saturating at Bsf = 0.92 T for B∥[100] and a domain flip with Bdf = 0.077 T for B∥[110] at 3.5 K [C-001].

**Alternatives.** Field-driven redistribution of the two 90° domains under the probe (a "domain flip" [C-001]) gives a similar exchange of intensity; no measurement here excludes it (no spatial map in field).

**Standard practice.** The transition type is normally fixed by known field direction and magnetization or multi-azimuth data (P-12, P-10).

**Strongest reading.** A small field produces a strongly non-linear change of the magnetic configuration probed, saturating near 0.2 T. Ref. 24's domain flip for B∥[110] (0.08 T scale) also turns moments perpendicular [C-001], so a transition at this field is plausible; that it is a completed coherent spin-flop is not shown (A-06, A-08).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1C, Fig. 3A; C-001
- **Would settle it:** Intensity against azimuth (four or more angles) at each field, on a mapped single-domain spot, with the crystal axes and field direction measured.
- **Summary:** A field-induced magnetic change is shown; its identification as a completed spin-flop, rather than partial rotation or domain redistribution, is not.

### A-03: material description

**Check.** Refs. 24 and 26 describe an easy-plane antiferromagnet with weak in-plane anisotropy and a half-filled 4f shell with zero total orbital momentum L [C-001, C-004]. "(l=0)" is wrong notation: f electrons have l = 3; L = 0 is meant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Introduction, p. 2; C-001
- **Would settle it:** Write L = 0.
- **Summary:** Description is right except "l=0", which should read L=0.

### A-04: spin-flop field quoted from refs. 23–25

**Claim (verbatim).** "it exhibits a very small temperature-dependent anisotropy within the easy-plane with an SF field of 0.1 T" (p. 2)

**Internal evidence.** No measurement of the paper is offered for this sentence; it is cited.

**Literature.** Ref. 23 (preprint version) reports a spin flop at Bsf ≈ 1 T for B∥[100] [C-003]. Ref. 24 gives Bsf = 0.92 T for [100] and, for [110], a domain flip with Bdf = 0.077 T [C-001]. Ref. 25 gives a critical field of 9 kOe (0.9 T) for [100] at 1.8 K [C-002]. The weak anisotropy is supported; a spin-flop field of 0.1 T is not: the scale near 0.1 T in ref. 24 is a domain-flip field.

**Alternatives.** The authors may mean the ~0.1 T domain-flip scale for [110], the paper's nominal geometry. That is a real reorientation scale, but the source calls it a domain flip, not a spin-flop. The paper's own Fig. 1C (p. 4) gives its field scale independently of this sentence, so correcting it leaves the conclusions as they are; the transition type is judged under A-02 and A-06.

**Standard practice.** Quote the field, direction and temperature from the source.

**Strongest reading.** GdRh2Si2 has weak in-plane anisotropy; fields of order 0.1–0.25 T along [110] align its domains, and the spin-flop for [100] is near 0.9 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003
- **Would settle it:** A magnetization curve of the measured crystal along the field direction used, at 20 K.
- **Summary:** The cited studies give spin-flop fields of about 0.9–1 T; their 0.1 T scale is a domain flip.

### A-05: rotation away from the field

**Claim (verbatim).** "Therefore, the observed changes in the intensity after B=0.05 T suggest an in-plane rotation of the antiferromagnetically ordered spins away from the direction of applied magnetic field" (p. 5)

**Internal evidence.** Fig. 1C: Ψ_I falls 625→75 and Ψ_II rises 165→775 counts/s. Rotation of L follows from Eq. 1 if |L|, probed volume and domain content are constant. The sum I_I+I_II stays within 790–890, consistent with that.

**Literature.** Ref. 24 reports both continuous rotation and domain flip, depending on direction [C-001].

**Alternatives.** Domain-wall motion changes the fractions of 90° domains in the spot and leaves the same sum; nothing in the paper excludes it. The residual 75 counts/s at 0.4 T is magnetic, not background, since it demagnetizes like the rest (Fig. 2, 0.4 T, Ψ_I).

**Standard practice.** P-10.

**Strongest reading.** The hedged wording ("suggest") is a fair reading; uniform rotation and domain redistribution are not separated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1C; C-001
- **Would settle it:** Spatially resolved diffraction of each spot at several fields.
- **Summary:** Intensity change fits rotation, but domain redistribution is not excluded.

### A-06: spins approach perpendicular above 0.1 T

**Claim (verbatim).** "indicating a spin-flop transition where the spins at each azimuth approach a perpendicular orientation to the applied magnetic field above B=0.1 T" (p. 5)

**Internal evidence.** By the paper's own extraction (Fig. 3A) the angle from the field, φ+Ψ, is about 27, 35, 62.5, 70, 71.5, 72° at 0–0.4 T: at 0.1 T it is 27° short of 90°, and at 0.4 T still 18° short. The total rotation is 45°, half the 90° of a spin-flop from parallel to perpendicular. Fig. 1C counts give the same angles through arctan√(I_II/I_I): arctan√(165/625) = 27.2°, arctan√(775/75) = 72.7°.

**Literature.** For general in-plane directions ref. 24 predicts a mix of rotation and domain flip [C-001].

**Alternatives.** A background would raise the true high-field angle, but the residual Ψ_I signal falls by about 60% after the pump (Fig. 2), so most of it is magnetic; subtracting even 30 counts/s gives only 76°. A minority domain that never reorients, or unequal spot efficiency, could let the majority be nearer 90°.

**Standard practice.** P-3, P-12.

**Strongest reading.** The spins (or domain population) move toward the direction perpendicular to the field, saturating about 18° short of it by 0.2–0.4 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1C, Fig. 3A
- **Would settle it:** Azimuthal scans at high field giving the angle directly.
- **Summary:** The paper's own angles stop near 72 degrees from the field, not 90, and are only 62 degrees at 0.1 T.

### A-07: uniaxial basal anisotropy

**Claim (verbatim).** "Equation (2b) defines 𝑈A as a uniaxial basal anisotropy, indicated by our single-domain data in comparison to a biaxial basal anisotropy reported for mixed-domain measurements" (p. 5)

**Internal evidence.** No analysis shows that the data require a two-fold in-plane term. Two azimuth settings at different domains cannot determine the symmetry of the potential.

**Literature.** Ref. 24 uses a sin²2φ (four-fold) in-plane term [C-001]. Ref. 26 reports a dominant "uniaxial" term that is the easy-plane (c-axis) anisotropy plus a four-fold basal term [C-004]. Ref. 14 used a sin²(φ−φ0) form for small excursions about one minimum [C-005].

**Alternatives.** A two-fold form is the local expansion of a four-fold one near a minimum; it is not valid over the 45° or more swept here. A strain-induced two-fold term would need its own evidence.

**Standard practice.** P-11.

**Strongest reading.** A two-fold potential is a convenient local approximation at zero field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5, Eq. 2b; C-001; C-004
- **Would settle it:** Fit of static angle against field and field direction with two-fold and four-fold terms.
- **Summary:** No data shown indicate a two-fold basal anisotropy, and the cited studies report four-fold symmetry.

### A-08: field parallel to the easy axes

**Claim (verbatim).** "magnetic field applied parallel to the corresponding field-free easy-axes to induce a spin-flop transition" (Fig. 2 caption)

**Internal evidence.** The paper defines φ+Ψ as the angle between spins and field (p. 5). At B = 0 it is 27° (Fig. 3A; model input φ0 = 27°, Ψ = 0, so the model's field lies 27° from its easy axis). Fig. 1B and the Fig. S2B inset draw B along the scattering plane with L_I clearly tilted from it. A field 27° from the spin axis is not parallel to it, and gives a continuous rotation rather than a sharp flop. The text "nearly parallel" (p. 3) does not cover 27°. The 27° is the angle from the scattering plane, along which B is drawn; it does not depend on how Ψ is defined.

**Literature.** Ref. 24: a sharp flop or domain flip for field along [110]; other directions behave differently [C-001].

**Alternatives.** With about 20% admixture of the other domain, a true angle of 0° could read as 27° (tan² 27° = 0.26). That, or unequal efficiency of the two spots, would rescue the parallel geometry, at the cost of the single-domain or equal-spot assumption on which Eqs. S1–S6 rest.

**Standard practice.** Orient the field from measured crystal axes (P-12).

**Strongest reading.** The field was applied along the scattering plane (for domain I), within a few tens of degrees of the spin axis.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 1B, Fig. 3A, p. 9 parameters, Fig. S2B
- **Would settle it:** A measured zero-field azimuthal dependence on each spot and the field vector in crystal coordinates.
- **Summary:** The paper's own angle convention and numbers put the field about 27 degrees from the zero-field spin axis.

### A-09: two uniform 90-degree domains

**Check.** The supplement says a uniform region was identified for each domain (p. 19); no map, azimuthal scan or check of single-domain content is shown (P-2, P-10). Ref. 14 needed a domain-mixture correction at one of four azimuths [C-005].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplementary Discussion 3; C-005
- **Would settle it:** Domain maps and azimuthal scans of both spots.
- **Summary:** Uniformity and domain purity of the two spots are asserted, not shown.

### A-10: flux normalization

**Claim (verbatim).** "This procedure effectively corrects for intensity variations, enabling reliable extraction of the equilibrium spin orientation values presented in Fig. 3 of the main text." (SD1)

**Internal evidence.** Fig. S1B is flat within datasets. The correction curve is built from the diffraction datasets themselves after scaling them to one reference; how the scale factors are separated from the field effect being measured is not explained, and past scan ~1040 only Ψ_I data exist. Flatness is guaranteed in part by construction. No independent flux monitor is mentioned.

**Alternatives.** An error s in the relative Ψ_II/Ψ_I scale changes φ by about (s/2)·sin φ cos φ rad; for s = 20% near 45° this is about 3°.

**Standard practice.** Normalize to an incident-flux monitor (P-4).

**Strongest reading.** Within-dataset drift is removed; inter-dataset scale is uncertain at an unstated level. The large field effect survives.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supplementary Discussion 1, Fig. S1
- **Would settle it:** The scale factors and their uncertainty, or a flux-monitor normalization.
- **Summary:** Normalization derived from the signal itself leaves the absolute angles with an unstated uncertainty.

## Group A summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none (the abstract sentence was split into A-01 and A-02 at registration)
