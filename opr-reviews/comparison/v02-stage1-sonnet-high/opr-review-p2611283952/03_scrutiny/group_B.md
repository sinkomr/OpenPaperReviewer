# Group B: Lattice and octahedral response from X-ray powder diffraction

### B-01: Continuous evolution of a and c

**Check.** Fig. 2c, d show smooth a(T) (5.4815 to 5.5005 Angstrom) and c(T) (25.818 to 25.804 Angstrom) from 15 to 375 K with no discontinuity. Rietveld lattice parameters from synchrotron powder data are routinely precise to this level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2c, d show smooth lattice parameters over 15 to 375 K.

### B-02: c-axis anomaly at 200 to 240 K

**Claim (verbatim).** "The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 K range, which coincides with the onset of antiferromagnetic (AFM) order at TN [38, 39]." (p. 5)

**Internal evidence.** Fig. 2d shows a shoulder in c(T): a plateau near 25.8095 Angstrom between about 190 and 225 K superimposed on a smooth rise on cooling of about 0.002 Angstrom per 50 K, with error bars of about 0.001 Angstrom on the plotted points. The feature is visible but small (about the size of the error bars), no baseline subtraction or derivative is shown in this panel, and its range (about 190 to 225 K) is lower than "onset ... at T_N" of 240 K.

**Literature.** [38] (Zafar et al., 2026, abstract only, C-007) concerns local distortions in Sr2IrO4 total scattering; the abstract mentions neither a c-axis anomaly nor T_N. [39] (Crawford et al.) was not opened. So the support for the claim cannot be confirmed here.

**Alternatives.** Refinement correlations between c and oxygen positions; ordinary scatter.

**Standard practice.** Show the anomaly against a justified baseline with refinement uncertainties (P-3, P-11).

**Strongest reading.** c(T) has a small shoulder between about 190 and 230 K, comparable to the plotted uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-007
- **Would settle it:** the refinement uncertainties and the derivative dc/dT with a stated baseline
- **Summary:** A small c(T) shoulder is visible near 190 to 230 K; its significance and relation to T_N are not quantified.

### B-03: Bond angle and bond length changes

**Claim (verbatim).** "Below ∼ 250 K, the in-plane basal Ir − O1 − Ir bond angle drops sharply untill 150 K, signaling enhanced staggered octahedral rotations (Fig. 3(a)-inset). Concurrently, the basal bond length increases abruptly below ∼ 250 K before plateauing below ∼ 200 K (Fig. 3(b))." (p. 5)

**Internal evidence.** Bond length (Fig. 3b): about 1.9625 Angstrom at 245 to 270 K, a rise to about 1.9645 Angstrom by 205 K and a plateau below with scatter of about 0.0005 Angstrom; the step is about 0.002 Angstrom (0.1 percent), 3 to 4 times the scatter, as described. Bond angle (Fig. 3a inset, plotted 160 to 350 K): the angle is about 163.8 degrees at 280 K and falls gradually to about 162.0 degrees by 190 K, with the largest steps between about 285 and 260 K, above T_N; the inset does not extend to 150 K, so "until 150 K" cannot be checked. The main panel of Fig. 3a, by contrast, shows the rotation angle flat above 245 K (Q-6). No refinement error bars appear on either panel. Absolute values (rotation 8.3 to 9.2 degrees, in-plane Ir-O 1.963 Angstrom) differ from the neutron values in [18] for the same compound (11.8 degrees and in-plane Ir-O 1.981 Angstrom at 4 K, C-005), a difference the paper does not discuss; X-ray powder data are less sensitive to oxygen than neutron data.

**Literature.** C-005 for the comparison values; the structural model of [38] (C-007, abstract) reports local distortions beyond the average structure.

**Alternatives.** Refinement correlation between oxygen positions and lattice parameters; model inadequacy of a single average structure.

**Standard practice.** Quote refinement uncertainties for derived oxygen-dependent quantities (P-29, P-30).

**Strongest reading.** The Ir-O1 bond length rises by about 0.002 Angstrom between 245 and 205 K; the bond angle decreases gradually from about 280 K down to 190 K, not sharply below 250 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a inset, Fig. 3b; C-005
- **Would settle it:** Rietveld uncertainties for the angle and bond length, and a consistent plot of rotation and angle over the same temperature range
- **Summary:** The bond-length step is visible; the bond angle changes gradually from about 280 K and its inset conflicts with the main panel's flat rotation above 245 K.

### B-04: Minimum of the thermal-expansion coefficient at T_N

**Check.** The derivative of d(Ir-O1) is built from a 5 K series (Fig. 3b inset). Its lowest value is near 240 K (about -6e-5 per K) and is about three times the excursions elsewhere (about +/- 2e-5), reflecting the step in d(Ir-O1) between 235 and 245 K. "Precisely at T_N = 240 K" overstates the resolution, which is one 5 K step, and no uncertainty on the derivative is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The derivative has its lowest value near 240 K, within a 5 K step; no uncertainties are shown.

### B-05: Second dip at 210 K matching the 3D crossover

**Claim (verbatim).** "the derivative increases before showing a second pronounced dip around T2D−3D = 210 K. Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling." (p. 5 to 6)

**Internal evidence.** In the inset of Fig. 3b the dip near 210 K reaches about -3e-5 per K, close to the excursions elsewhere in the curve (as low as about -2.3e-5 at 160 K and as high as +2e-5 at 190 K and 255 K). Without uncertainties on a numerical derivative of refined values, it is not clearly distinguished from scatter. The caption of Fig. 3 calls 210 K "T3D" while the text puts T3D at 225 K and the crossover at 210 K (Q-1). The matching claim also inherits the doubtful location of the crossover (A-11).

**Literature.** None specific.

**Alternatives.** Noise in the numerical derivative of a refined parameter; refinement scatter between neighbouring temperatures.

**Standard practice.** Show uncertainties on derivatives, or compare to a smoothed baseline (P-3, P-11, P-23).

**Strongest reading.** The Ir-O1 bond length plateaus below about 205 K, which gives a small dip in its numerical derivative near 210 K; that this dip marks a magnetic crossover is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-11
- **Basis:** paper: Fig. 3b inset; paper: Fig. 3 caption
- **Would settle it:** the refinement uncertainties propagated into the derivative, and finer temperature steps near 210 K
- **Summary:** A dip close to the size of the scatter, matched by assertion to a crossover whose own location is unclear.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
