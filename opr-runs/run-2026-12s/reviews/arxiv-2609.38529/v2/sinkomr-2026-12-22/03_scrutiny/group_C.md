# Phase 3: Group C, Domains and thermal cycling

### C-01: Multiple magnetic domains

**Claim (verbatim).** "Repeated thermal cycling through the Néel transition produces multiple micron-scale magnetic domains." (Abstract; Sec. IV C)

**Internal evidence.** A single domain with a fixed axis would give one pattern or its negative. In my recovery of the 40 maps of Fig. S4a, pairwise correlations run from −0.59 to 0.65 (median 0.03), so no such two-state behaviour occurs. Features are about 1 µm and larger.

**Literature.** Domain imaging in LaFeO3 films [C-005] shows multiple antiferromagnetic domains in a related compound (abstract only).

**Alternatives.** Partial ordering near TN that differs from run to run would also vary the maps; the measurement is 4 K below the particle's onset on the diamond scale, less on the particle scale. The pattern is still multi-region either way.

**Standard practice.** Domain number and size are not extracted (P-18).

**Strongest reading.** The moment distribution is non-uniform and differs between cooldowns on micrometre scales.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Maps change by more than a global sign between cooldowns

### C-02: Five principal components

**Claim (verbatim).** "finding that five spatial patterns account for half of the cycle-to-cycle variation" (Sec. IV C; Fig. S4c)

**Internal evidence.** Inverting the colour map of the 40 maps in Fig. S4a and repeating the PCA gives cumulative fractions 0.205, 0.31, 0.40, 0.47, 0.53, close to Fig. S4c (0.20, 0.30, 0.38, 0.45, 0.50).

**Literature.** None needed.

**Alternatives.** A small number alone can follow from smooth, confined patterns: nulls that keep amplitude but scramble position give 0.38–0.44 (see C-03).

**Standard practice.** The paper gives no null value (P-27).

**Strongest reading.** Five components carry about half the variance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the embedded maps: 0.53 for five components

### C-03: Domain locations recur

**Claim (verbatim).** "Their locations recur from one cooldown to the next" (Abstract; Sec. IV C)

**Internal evidence.** The paper shows the maps and the PCA but no comparison with chance. On the recovered maps, five components carry 0.53 of the variance, against 0.42–0.46 for random mirror flips of each map and 0.35–0.40 for phase-scrambled maps with the same envelope (95% ranges, 200 draws). Split-half correlation of the mean-square maps is 0.87, against 0.77 for flips.

**Literature.** None needed.

**Alternatives.** Recurrence could come from particle shape as well as internal structure; that bears on C-05, not on recurrence.

**Standard practice.** Shown for Particle 1 (40 cycles); P4 and P5 have only 4 and 3.

**Strongest reading.** Field features of Particle 1 recur at preferred places. These are places in the stray-field map, which extends well beyond the roughly 5 µm footprint, not necessarily domain positions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recovered maps recur more than position-scrambled nulls

### C-04: Sign set independently

**Claim (verbatim).** "but the sign of the staggered magnetization is set independently each time." (Abstract; Sec. IV C)

**Internal evidence.** The paper gives no sign count. Its PCA argument cannot supply one: the data are mean-centred, so weights of both signs occur by construction (Fig. S5). The maps do. In the recovered set, the central lower feature is positive 20 times and negative 20; three separated regions have pairwise correlations of −0.09 to −0.14; the norm of the 40-map mean relative to the rms matches the median for random signs. A weak static part remains: 3.4% of pixels have t > 3 and 0.7% t < −3 (random-sign flips: p ≈ 0.01), and the two edge regions are positive 25–26 times in 40.

**Literature.** None needed.

**Alternatives.** The static residue could be a fixed background or an impurity moment; the 1 mT field angle shows no effect (Fig. S5, C-08).

**Standard practice.** A per-feature sign table and the mean map (P-28).

**Strongest reading.** The dominant recurring features take either sign from cooldown to cooldown; a weak fixed component is not excluded.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recovered maps show both signs at recurring places, little correlation between them

### C-05: Domains pinned by structure

**Claim (verbatim).** "consistent with a small number of structurally pinned antiferromagnetic domains that independently set their magnetization sign each cooldown." (Sec. V; Sec. IV C)

**Internal evidence.** Recurrence of field features (C-03) is shown. No twin, strain or defect measurement is made, no domain count is given, and the field maps are not registered to the particle image. Sec. IV A says the regions it calls spatial "domains" need not correspond to single magnetic domains. Sec. IV C nevertheless states that the domain architecture "is fixed and structurally pinned", beyond the hedged wording of Sec. V. The maps have structure across about 10 µm while the particle is about 5 µm, so outer lobes are stray field, not domain positions.

**Literature.** The link between twin variants and easy axes is attributed to [15], whose abstract does not address it [C-003].

**Alternatives.** Recurrence also follows from fixed particle shape, facets and edges, or surface defects, for any set of allowed moment directions; nothing excludes these. Cooling-rate insensitivity over one decade does not discriminate (C-06).

**Standard practice.** Polarized-light or electron-diffraction mapping of twins, or inversion of the field to a magnetization (P-11).

**Strongest reading.** The field pattern has recurring elements, consistent with some fixed feature of the particle; that it is a few structural domains is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV A; Sec. IV C; Figs. 1, S4; C-003
- **Would settle it:** Twin-boundary mapping (EBSD or TEM) on an imaged particle, overlaid on a reconstructed magnetization.
- **Summary:** No structural measurement; domains and their number are not identified

### C-06: No change with cooling rate

**Claim (verbatim).** "consistent with the absence of any change in the maps when the cooling rate is varied by an order of magnitude" (Sec. IV C; Fig. S13)

**Internal evidence.** Fig. S13's two maps have different patterns. Its caption reports no qualitative change in the number of domains and a difference in <|B|> of 0.1 ± 0.1 µT over four repetitions. Maps differ between any two cooldowns (Fig. 4), so identical maps could not be expected.

**Literature.** None needed.

**Alternatives.** The intended statement is probably about statistics, not maps.

**Standard practice.** A defined domain count and more repetitions would be needed for a rate dependence.

**Strongest reading.** No rate dependence of mean field magnitude or qualitative complexity was resolved in four pairs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S13 and caption
- **Would settle it:** Reword to the caption's statement.
- **Summary:** The fast and slow maps shown differ plainly

### C-07: Micron-scale domains dominate

**Claim (verbatim).** "the recurrence of a small number of distinct features suggests that the detected signal is dominated by domains on the micron scale" (Sec. IV C)

**Internal evidence.** The maps show recurring features of 1–3 µm, well above the 0.4 µm resolution, so the reasoning that sub-resolution domains would not recur applies.

**Literature.** None needed.

**Alternatives.** Shape-fixed stray field could also give recurring large features.

**Standard practice.** Hedged by "suggests".

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Micrometre features are visible and recur

### C-08: No dependence on field angle

**Claim (verbatim).** "we resolve no dependence of the resulting domain configuration on the field orientation" (Sec. IV C; supp. 4)

**Internal evidence.** The four weight distributions in Fig. S5 overlap; the supplement states a weak bias is not excluded. The fourth angle is labelled 180° in the text and Fig. S4a but plotted at 240° in Fig. S5.

**Literature.** None needed.

**Alternatives.** A bias below the scatter.

**Standard practice.** No statistical test; acceptable for "resolve no".

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Weights overlap across the four angles

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
