# Group E: Reduced sweep and classification

### E-01: Length scales from the one-cell model

**Claim (verbatim).** "It is used instead to explore the relaxed magnetic states and approximate in-plane length scales over a substantially larger material-parameter space." (Sec. II B)

**Internal evidence.** The two models can be compared at Ku = 1.68e5 J/m^3 (Keff = 57 kJ/m^3). D = 0: ten-layer R = 64.5 nm, ⟨w⟩ = 7.8 nm (Figs. 4, 5); one-cell R ≈ 38 nm, w ≈ 6.7 nm (read from Fig. 7a, b by colour matching, ±1.5 and ±0.15 nm). D = 0.55: ten-layer R ≈ 72 nm, one-cell ≈ 63 nm. So R differs by about 40 % at D = 0 and 12 % at 0.55.

**Literature.** Not needed.

**Alternatives.** Different codes or seeds could add to the difference; the paper reports no cross-check (P-11). A 50 nm cell against ℓex = 7.4 nm cannot hold the twist of Fig. 4(f).

**Standard practice.** Validate a reduced model where it overlaps the full one. The paper states that the one-cell model cannot resolve depth structure, but not that it changes R.

**Strongest reading.** The one-cell model gives trends; its lengths are not those of the 50 nm film.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4(d), 5(b), 7(a); Table I
- **Would settle it:** run both meshes at a few (Keff, D) points and tabulate R and w.
- **Summary:** At identical parameters the one-cell model gives R ≈ 38 nm against 64.5 nm for the ten-layer model.

### E-02: Sweep maps the competition

**Claim (verbatim).** "A reduced parameter sweep maps the competition between effective anisotropy and DMI." (Abstract)

**Internal evidence.** Figs. 6 and 7 map 2500 relaxed states. The model is called reduced. All states start from one seed, so the map is of what that seed relaxes to, not of ground states. The offset against the ten-layer model (E-01) means boundaries and lengths need not apply to the film.

**Alternatives.** Other seeds may give other states where several coexist.

**Standard practice.** Multiple seeds and a full-model cross-check (P-11).

**Strongest reading.** A qualitative map of a uniform-through-thickness model from one seed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Sec. II F, Figs. 6, 7
- **Would settle it:** a few ten-layer and multi-seed points across the map.
- **Summary:** The map is qualitative for a one-cell, one-seed model and is not validated for the 50 nm film.

### E-03: BIC picks five

**Check.** Five is the largest number tried (2 to 5), so BIC has not shown a minimum; BIC values are not given (P-14).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II F
- **Would settle it:** BIC for 2 to about 10 components.
- **Summary:** The selected number sits at the edge of the tested range.

### E-04: Class labels

**Claim (verbatim).** "three isolated-skyrmion classes having predominantly Bloch-like, mixed Bloch–Néel, and predominantly Néel-like wall character." (Sec. II F)

**Internal evidence.** Read from the embedded images of Figs. 6(a) and 7(c): the fitted γ reaches π at D ≈ 0.55-0.59 mJ/m^2. Class 4, labelled mixed, extends to D ≈ 0.65 at Keff ≈ 73 and 0.73 at Keff ≈ 89 kJ/m^3, so there it includes states fitted as purely Néel. At Keff ≈ 89, Class 3 also reaches γ ≈ 0.75π. Elsewhere the three classes order with γ as labelled.

**Alternatives.** Clustering images of mx probably responds to radius and position as well as helicity.

**Standard practice.** Check labels against a physical parameter (P-14); the paper has γ and does not compare.

**Paper's own caveat.** Sec. III D (p. 8) says the boundaries between Classes 3, 4 and 5 should not be read as sharp physical boundaries and depend to some extent on the clustering, and Sec. III E gives γ itself (Fig. 7c, d). The physical statement, a continuous Bloch-to-Néel change, rests on the fit, not on the labels.

**Strongest reading.** Classes 3-5 broadly order with D; near their boundaries at large Keff they are not reliable helicity classes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 6(a), 7(c, d); Sec. III D
- **Would settle it:** overlay γ contours on Fig. 6(a), or label by fitted γ.
- **Summary:** The classes broadly follow helicity, but at large Keff the "mixed" class includes states fitted as purely Néel.

### E-05: Class 2 region

**Check.** In Fig. 6(a) class 2 covers about -47 to -40 kJ/m^3 at D = 0 but -95 to -40 at D = 1, which is not only weakly negative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(a)
- **Would settle it:** state the Keff range as a function of D.
- **Summary:** At large D, class 2 reaches strongly negative Keff.

### E-06: Trends in R

**Check.** Fig. 7(a) shows both trends over most of the map. At large Keff and small D, R is flat at the colour-bar floor (≈33.4 nm) with a sharp edge, which the text does not explain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a)
- **Would settle it:** plot those states and the fit bounds.
- **Summary:** The trends hold except in an unexplained constant-R region.

### E-07: Width range

**Check.** The colour bar runs from about 5.2 to 9.0 nm, widest at small D and Keff (Fig. 7b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 7(b).

### E-08: Continuous helicity change

**Check.** Fig. 7(d) shows γ rising continuously from π/2 and saturating at π near D ≈ 0.55, steeply just before. This is for the one-cell model; in the ten-layer film the lowest layer is still far from π at D = 0.55 (Fig. 5a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True of the reduced model.

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
