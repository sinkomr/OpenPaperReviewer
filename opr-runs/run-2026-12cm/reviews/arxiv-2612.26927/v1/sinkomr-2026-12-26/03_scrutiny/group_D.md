# Phase 3: Group D, Simulations and atom attribution

### D-01: Simulated width matches

**Check.** Fig. 5 shows both widths near 0.45 (reading ±0.05, noisy simulation). The paper says J/kBT was adjusted to match the width (p. 9), so this is a calibration, not a test. No fit function or background treatment is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agreement holds, by construction: J/kBT was adjusted to match it.

### D-02: Forbidden peak is finite size

**Check.** Grid-size dependence is not shown, but follows: with state-symmetric averaging the mean F is zero there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** At an extinct position the mean structure factor vanishes, leaving only finite-size fluctuation.

### D-03: Simulated ratio 2.6

**Claim (verbatim).** "At odd L, the simulated diffuse intensity at reflections satisfying h − k = 3n is approximately 2.6 times that at reflections satisfying h − k = 3n ± 1." (p. 10)

**Assessment (internal evidence, literature, alternatives, standard practice).** The coupling of Ga2 to Ga4 states is not stated. A one-to-one assignment reproduces 2.56 for (2,−1,15)/(2,−2,15) and the alternation seen in Fig. 4c; its average over the H = 2 line classes is 2.17, and over all reflections with h²+hk+k² ≤ 16 is 2.48. Other one-to-one assignments give 0.34 to 2.17 on the H = 2 line.

**Strongest reading.** Reproducible at one reflection pair for one unstated Ga2–Ga4 coupling; other couplings give other values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 4d; C-001
- **Would settle it:** State the Ga2/Ga4 state table and the reflections used for the ratio.
- **Summary:** Reproducible at one reflection pair for one unstated Ga2–Ga4 coupling; other couplings give other values.

### D-04: Interference lowers the ratio

**Check.** In the reconstruction, Ga4 alone gives 3.6 on the H = 2 line (form factor and sin/cos factors included) and the Ga2 term plus cross term lowers it. The sign of the cross term matters (D-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recalculation confirms Ga2–Ga4 cross terms set the ratio.

### D-05: Ga4 best matches L = 14

**Claim (verbatim).** "(1) numerical simulations at L=14 are most consistent with the data" (p. 10, Fig. S1)

**Assessment (internal evidence, literature, alternatives, standard practice).** Fig. S1 compares Sr, Ga3, Ga4 and O2 on a log axis of about nine decades, without the data and without a stated amplitude for each. At L = 14 the Sr and Ga3 curves dip at h−k = 3n (K = −4, −1, 2), while the Ga4 and O2 curves show halos there; Fig. 2c has a halo at K = −1, so the reader can see that Ga4 and O2 fit better than Sr and Ga3. Ga4 is not separated from O2 by any measure. With antipolar states alone an added orbit cannot cancel the Ga2 halo at these positions (Tables I, A1), so the Sr and Ga3 dips depend on state choices and couplings that the paper does not state.

**Strongest reading.** As run, the Ga4 and O2 models agree with the L = 14 data better than the Sr and Ga3 models; Ga4 over O2 is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1, Fig. 2c
- **Would settle it:** Data and each model on the same axes, with each amplitude fitted and a residual quoted.
- **Summary:** Ga4 and O2 fit L = 14 better than Sr and Ga3 as run; Ga4 is not separated from O2, without any overlay or residual.

### D-06: Ga4 is closest to Ga2

**Claim (verbatim).** "(2) Ga4 is closest to the displaced Ga2 in the trigonal-bipyramidal site." (p. 10)

**Assessment (internal evidence, literature, alternatives, standard practice).** With the paper’s c = 23.07 Å, a = 5.80 Å and coordinates of the isostructural aluminate (C-001), shortest distances from the split Ga2 site are: O (6h ligand) 1.85 Å, Sr 3.36 Å, 12k Ga 3.39 Å, 4f Ga4 3.51 Å. The differences are 0.1–0.15 Å and the coordinates are borrowed, so this does not refute the statement for SGMZ; the paper gives no distances to support it. Among the 2d/4f candidates, Ga4 is closer than Ga3 (5.9 Å) and O2 (5.3 Å), and Sr is closer by 0.15 Å. So “the closest of the 2d/4f Ga sites” holds, and that narrower form serves the paper’s use of it, since its L = 14 comparison is what sets Sr aside (p. 10, Fig. S1).

**Strongest reading.** Closest of the 2d/4f Ga sites; on isostructural coordinates Sr and the 12k Ga are slightly closer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; C-001
- **Would settle it:** Distances from the SGMZ refinement itself.
- **Summary:** Ga4 is the closest 2d/4f Ga site, but on isostructural coordinates Sr is 0.15 Å closer.

### D-07: Ga4 is the most plausible partner

**Claim (verbatim).** "Correlated displacements on the 2d and 4f orbits reproduce it, most plausibly involving Ga4 in the 4f orbit" (Conclusions)

**Assessment (internal evidence, literature, alternatives, standard practice).** Strongest reading: Ga2 with antipolar Ga4 is one model that gives the odd-l contrast. The preference over Sr, Ga3, O2 rests on D-05 and D-06, which together favour Ga4 qualitatively. The paper itself says the atom cannot be determined unambiguously (p. 10), and the conclusion keeps “most plausibly”; the ranking still depends on unstated state choices and amplitudes, and has no quantitative measure. Mg/Zr on these sites is also allowed (p. 12).

**Strongest reading.** Ga4 is a plausible partner, favoured qualitatively for the models as run; “most plausible” is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1, p. 10; C-001
- **Would settle it:** Quantitative model comparison, or element-specific contrast (anomalous scattering at the Ga and Zr K edges).
- **Summary:** Ga4 is a plausible partner; its ranking above the others is qualitative and depends on unstated model choices.

### D-08: Ga4 amplitude

**Claim (verbatim).** "the Ga4 displacements (Δz = 0.0020) needed to generate agreement with the data are approximately seven times smaller than those of Ga2 (Δz = 0.0141)." (p. 10)

**Assessment (internal evidence, literature, alternatives, standard practice).** No procedure is given for either Δz. In the reconstruction the (2,−1)/(2,−2) ratio at l = 15 is 1.04, 1.66, 2.56, 3.82, 7.7 for Ga4 Δz = 0, 0.001, 0.002, 0.003, 0.005; reversing the Ga4 sign gives 0.41 at 0.002. It also moves with the 4f z coordinate (1.8–3.0 for z = 0.185–0.195). Δz is therefore an adjusted parameter under an assumed coupling. The paper presents it as the simulation’s value (p. 10) and says the atom cannot be determined unambiguously (p. 10); no statement in the abstract or conclusions uses the number, so the gap calls for a stated procedure and uncertainty.

**Strongest reading.** No fit or uncertainty; the simulated ratio depends steeply on this value and on relative sign.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 4; C-001
- **Would settle it:** Least-squares fit of amplitudes, coupling and state fractions to background-subtracted intensities, with uncertainties.
- **Summary:** No fit or uncertainty; the simulated ratio depends steeply on this value and on relative sign.

### D-09: Zero-polarity displacements agree quantitatively

**Claim (verbatim).** "displacements that cancel the net polarity of the unit cell show quantitative agreement with the data." (Abstract)

**Assessment (internal evidence, literature, alternatives, standard practice).** Table I: antipolar 2b changes vanish at even l. Table A1: antipolar 4f changes vanish at even l, h−k = 3n. So a model whose cells are all antipolar on Ga2 and Ga4 has exactly zero diffuse intensity there. Fig. 2c (data) and Fig. 4c (the simulation said to agree) both show halos at K = −1 and 2 at L = 14. Hence the simulation that agrees must contain cells with polar Ga2 (++ or −−), each with a dipole from a 0.33 Å shift; the paper does not say which Ga2 states it used. A search over all subsets of the 16 combined Ga2/Ga4 states found that uniform even-l intensity with odd-l contrast needs such states. “Quantitative” is also not shown: no overlay of intensities, fit or residual, apart from the width (tuned, D-01) and one ratio.

**Strongest reading.** Cells with no net dipole give zero at even l, h−k = 3n, where data and simulation show halos.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table I, Table A1, Fig. 2c, Fig. 4c
- **Would settle it:** State the simulated configurations; if polar Ga2 cells are included, withdraw the zero-polarity statement or show a non-polar model that gives the even-l intensity.
- **Summary:** Cells with no net dipole give zero at even l, h−k = 3n, where data and simulation show halos.

### D-10: Correlated 2d/4f displacements reproduce the pattern

**Claim (verbatim).** "Correlated displacements on the 2d and 4f orbits reproduce it" (Conclusions)

**Assessment (internal evidence, literature, alternatives, standard practice).** Figs. 4 and S1 show the odd-l enhancement for Ga2 plus Sr1, Ga3, Ga4 or O2. An independent structure-factor calculation reproduces it for Ga2 + Ga4. “Reproduce” is taken qualitatively; the quantitative wording is judged in D-09, and the need for Ga2 states of both kinds there too.

**Strongest reading.** With Ga2 included, such models give the qualitative odd-l pattern; recalculation agrees.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. S1
- **Summary:** With Ga2 included, such models give the qualitative odd-l pattern; recalculation agrees.

### D-11: Simulated L = 14 is uniform

**Claim (verbatim).** "the diffuse intensity is nearly uniform in the L = 14 plane, consistent with the experimental data." (p. 10, Fig. 4c)

**Assessment (internal evidence, literature, alternatives, standard practice).** Halos are present at every reflection, but in Fig. 4c those at K = −3 and 0 look roughly two to three times taller than at K = −2 and 1 (log axis, partly hidden by Bragg tails). The reconstruction of D-03 gives the same alternation (976 and 1111 against 380 and 333), a h−k ≡ 2 against 1 (mod 3) difference that Fig. 2c does not obviously show.

**Strongest reading.** Simulated halos appear at all reflections but visibly alternate in height.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 4c
- **Would settle it:** Plot data and simulation halo heights per reflection.
- **Summary:** Simulated halos appear at all reflections but visibly alternate in height.

## Group D summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-09
- Registry changes made in this phase: none
