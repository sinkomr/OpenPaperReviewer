# Group D: Magnetic dynamics from XPCS

Re-read: Sec. IV.C, Fig. 4 (rendered at 250 dpi), SM Sec. I, SM Figs. 6–11 (SM Fig. 9 at 300 dpi).

Common to this group (from the paper and SM): each temperature is one 30 min (1800 s) series at 1 Hz on one crystal; no repeat series, two-time maps, dose tests or reference (lattice) speckle are reported (A-03). The geometry (50 µm beam, 75 µm pixels at 1.5 m, λ ≈ 1.1 Å) gives an expected speckle size λL/D ≈ 3 µm, far below the pixel size, so low contrast is expected; the measured decay amplitudes are small: g2(1) − 1 ≈ 0.003–0.012 for (1 2 0) at 100 K (SM Fig. 7) and "Beta" = 0.0026–0.0118 for (3 2 4̄) (SM Fig. 9). The paper never states the contrast expected for its geometry (P-31). |F|² in Fig. 4 is normalized with fitted β and g∞, so the raw decay amplitude is not visible in the main text (P-12, P-34).

### D-01: (3 2 4̄) nearly static at 170–190 K

**Check.** SM Fig. 9(a–c) shows g2 flat to within ~0.0005 from 1 s to ~1500 s at 170, 180 and 190 K, with a slight downturn at the longest lags; Fig. 4(h) inset agrees. "Relaxation times exceeding the window" is the right reading.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Two timescales in (1 2 0) at 100 K

**Claim (verbatim).** "At 100 K and across the Q-regions, the dynamics exhibit two distinct characteristic timescales for the (1 2 0) peak, indicating the coexistence of more than one dynamical processes." (Sec. IV.C)

**Internal evidence.** Fig. 4(e–g) show |F|² with a drop at ~10–30 s and a second decay beyond ~500 s, fitted with a two-component compressed form; fitted τ ≈ 13–16 s (fast) and ≈ 1000–3000 s (slow) (Fig. 4(i)). The two-step shape is clear in Q2 and Q3; in Q1 the fast drop (amplitude ~0.2) is defined by a handful of points with scatter ~±0.05. The slow time for Q1 (~3000 s) exceeds the 1800 s series, so it is an extrapolation. The raw single-ROI g2 at 100 K (SM Fig. 7) decays by only ~0.002–0.012 in absolute terms. Only one temperature was measured for (1 2 0) in this regime, so "temperature-dependent" in the abstract rests on (3 2 4̄) only.

**Literature.** Two-timescale magnetic-domain decays are documented in Cr [C-003], where a lattice-speckle control excluded drift; no such control here.

**Alternatives.** (i) A fast decorrelation from beam or sample-position jitter or from detector/background-subtraction noise (the SM background is a Savitzky–Golay-filtered time average subtracted frame by frame); (ii) slow drift producing the long-time decay; (iii) X-ray-induced dynamics [C-010]. Nothing in the paper tests them.

**Standard practice.** P-12, P-14, P-31, P-32, P-34: repeat series, two-time maps, and a non-magnetic reference speckle.

**Strongest reading.** In one 30 min series at 100 K, the normalized correlation of (1 2 0) speckle intensity decays in two steps near ~10 s and ≳10³ s in all three ROIs.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e–g, i); SM Fig. 7; C-003
- **Would settle it:** a repeat 100 K series with two-time correlation maps and a simultaneous lattice-Bragg reference speckle.

### D-03: Fast component grows from Q1 to Q3

**Check.** The fitted fast amplitudes are ≈0.2 (Q1), ≈0.5 (Q2) and ≈0.6 (Q3) in Fig. 4(e–g), and the curves show the trend directly. Fit uncertainties on a are not reported, and the ROIs are a few pixels each on an 18-pixel peak (Fig. 4(d)), but the trend is larger than the visible scatter. Supported as a description of the fits; its meaning is D-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Slow channel ↔ 3D, fast channel ↔ 2D

**Claim (verbatim).** "A slow relaxation channel (∼ 10³ s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 10¹ s) is likely associated with correlations exhibiting 2D XY-like critical behavior." (Sec. I; Sec. IV.C.1)

**Internal evidence.** The assignment rests on D-03 and on the line-profile decomposition of Fig. 4(c): the high-angle side (Q3) has more "2D" (Pk1) weight. The paper itself says "assigning these dual dynamical channels strictly to the intrinsic magnetic correlation dimensionalities remains highly suggestive rather than definitive" (Sec. IV.C.1). Fast τ is the same (~13–16 s) in all three ROIs, and slow τ varies by a factor ~3. No temperature dependence of the two channels across T3D or TN was measured for (1 2 0) (200 and 205 K data in SM Fig. 6 are described as unreliable). The 2D character of the Pk1 component itself is not established (B-09).

**Literature.** [50] is the only outside support; it concerns ps recovery after photo-excitation, not equilibrium fluctuations [C-004].

**Alternatives.** The two ω-components could be two crystallites (B-09); fast decorrelation could be instrumental (D-02).

**Standard practice.** P-7, P-13: test of channel weights against an independent handle on dimensionality, e.g. temperature dependence through T3D.

**Strongest reading.** The fast channel's weight is larger in the ROI where the Pk1 component contributes more.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c–g, i); Sec. IV.C.1; C-004
- **Would settle it:** the two channel amplitudes and times measured for (1 2 0) at several temperatures between 100 K and 240 K, compared with the Pk1/Pk2 intensity ratio.

### D-05: Consistency with tr-RIXS [50]

**Claim (verbatim).** "This interpretation is consistent with previous time-resolved resonant inelastic X-ray scattering (RIXS) studies on Sr2IrO4, which revealed faster recovery timescales for (2D) in-plane correlations than (3D) long-range magnetic order [50]." (Sec. IV.C.1)

**Internal evidence.** Not applicable.

**Literature.** [50] reports 2D recovery in a few ps and 3D recovery in a few hundred ps after photo-doping [C-004]. The statement about [50] is accurate; the "consistency" spans non-equilibrium ps recovery and equilibrium fluctuations on 10–1000 s.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** [50] found faster recovery of 2D than 3D correlations after photo-excitation; this is an analogy, not corroboration.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** an equilibrium measurement of 2D versus 3D fluctuation times, which the cited work does not provide.

### D-06: γ > 1 in all cases

**Claim (verbatim).** "The value of the exponent (γ) was found to be > 1 for all the cases, indicating a compressed exponential function." (Sec. IV.C)

**Internal evidence.** Fig. 4(j) gives γ from 1.25 to 2.45 for (1 2 0) at 100 K (fast Q1: 2.45 with an error bar of about ±0.7) and 1.72–2.1 for (3 2 4̄) at 200–220 K. Several conditions weaken how much γ > 1 says: (i) the slow decays are truncated by the 1800 s window (slow τ ≈ 1000–3000 s), where the shape near the end of a correlation function is least well determined (few averaging pairs at long lags); (ii) |F|² is computed with g∞ either fixed at 1 or set to a fitted plateau (SM Fig. 9: 1.002–1.085), and the choice changes the apparent shape; (iii) the fast-channel γ values rest on few points. The main text says g∞ is taken as unity where no plateau is reached, while the SM uses fitted plateaus far above 1 (D-08).

**Literature.** Compressed decays are common in XPCS of magnetic and soft systems [C-003]. A uniform drift of the sample relative to the beam produces Gaussian-like decorrelation (γ ≈ 2), close to the 1.7–2.1 found for (3 2 4̄); [C-003] excluded this with a lattice-speckle control.

**Alternatives.** Drift; window truncation; baseline normalization; X-ray-induced motion [C-010].

**Standard practice.** P-30, P-32, P-33, P-34.

**Strongest reading.** The normalized decays are fitted better by compressed than by simple exponentials within each series, with γ ≈ 1.3–2.4; whether this reflects intrinsic dynamics is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e–h, j); SM Fig. 9; Sec. IV.C; C-003
- **Would settle it:** γ re-fitted with g∞ = 1 and with a fitted g∞, for series long enough (≳5τ) to reach the plateau, alongside a lattice-speckle drift reference.

### D-07: ⟨γ⟩ ≈ 1.8

**Check.** Reading the ten γ values in Fig. 4(j) (2.45, 1.25, 1.3, 1.5, 1.65, 2.15, 1.95, 1.97, 1.72, 2.1) gives a mean of 1.80. The arithmetic is correct; its meaning depends on D-06.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-08: Complete decorrelation of (3 2 4̄) at 190–200 K

**Claim (verbatim).** "The ISF associated with the (3 2 4̄) magnetic reflection exhibits complete decorrelation within the experimental observation window at temperatures between 190 and 200 K" (Sec. IV.C.2)

**Internal evidence.** Fig. 4(h) shows |F|² at 200 K falling from 1 to 0 by ~500 s. SM Fig. 9(d), the raw g2 behind it, gives g2(1) = 1.0936, g2(∞) = 1.0847 and "Beta" = 0.0089: g2 falls by 0.009 and levels off at 1.085, not at 1. At 210 K: g2(1) = 1.0846, g2(∞) = 1.0728. The normalized |F|² = (g2 − g∞)/β reaches 0 by construction once g∞ is set to the fitted plateau. If the plateau above 1 is a static speckle fraction, ~90 % of the correlation does not decay within the window (incomplete decorrelation); if it is an artefact of ROI-averaged normalization over a non-uniform Bragg profile, the true contrast is ~0.009 and the decay could be complete. The paper does not say which, and the main text's rule (g∞ = 1 when no plateau is reached) is not what SM Fig. 9 applies. The 200 K panel's lag axis also ends near ~600 s, shorter than the stated 1800 s series.

**Literature.** In [C-003] |F|² = 0 corresponds to g2 = 1 by definition.

**Alternatives.** Static speckle plus a small decaying fraction; normalization offset; intensity drift.

**Standard practice.** P-12, P-34: show raw g2 with g2 = 1 marked and state how β and g∞ were obtained.

**Strongest reading.** At 200 K a ~0.009 component of g2 decays within ~500 s on top of a non-decaying offset of ~0.085.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 9(d,e); Fig. 4(h); Sec. IV.C
- **Would settle it:** pixel-wise symmetric normalization of g2 (or per-pixel normalization before ROI averaging), showing whether g2(∞) returns to 1.

### D-09: τF increases from 200 to 220 K

**Claim (verbatim).** "Above 200 K, τF increases systematically toward T3D ≈ 225 K" (Sec. IV.C.2)

**Internal evidence.** Fig. 4(i) gives τF ≈ 220, 360, 390 and 620 s at 200, 210, 215 and 220 K, with small error bars, from one series each. These are fits to |F|² normalized with g∞ values that change from 1.085 to 1.002 across the same temperatures, and with g2(1) − 1 changing from 0.094 to 0.0065 between 200 and 215 K (SM Fig. 9); the paper does not discuss how this affects τF. At 170–190 K τF exceeds 10³ s (D-01), so τ(T) is non-monotonic: long, then ~220 s at 200 K, then rising.

**Literature.** Not needed.

**Alternatives.** Normalization changes (D-08); intensity loss toward T3D increasing the weight of static background.

**Standard practice.** P-14, P-17, P-34.

**Strongest reading.** Fitted τF rises by a factor ~3 between 200 and 220 K in single series per temperature.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(i); SM Fig. 9
- **Would settle it:** repeated series at each temperature with a fixed normalization procedure.

### D-10: Critical slowing down near the 3D ordering transition

**Claim (verbatim).** "indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition." (Sec. IV.C.2; abstract: "signatures of critical slowing down near the magnetic transition")

**Internal evidence.** Four τF values between 200 and 220 K, all below T3D ≈ 225–227 K, with no fit to a critical form (τ ∝ |T − Tc|^{−zν}) and no data at or above T3D. Below 200 K τF is longer, not shorter (D-01, D-09), which is the opposite of a monotonic approach to a critical point from below. Critical slowing down refers to the relaxation of order-parameter fluctuations on microscopic timescales; the times here (10²–10³ s) are those of domain configurations. The abstract places the effect "near the magnetic transition", while the data are 5–25 K below T3D and ~25–45 K below the paper's TN.

**Literature.** In [C-003] the slow domain times in Cr increase on cooling over two decades, i.e. away from the transition; domain dynamics need not follow critical scaling.

**Alternatives.** Normalization changes (D-08, D-09); domain coarsening or pinning changes unrelated to criticality; beam-induced effects [C-010].

**Standard practice.** P-7, P-20, P-30: a dynamic-scaling claim needs data spanning the transition and a fitted exponent with range dependence.

**Strongest reading.** Fitted relaxation times increase between 200 and 220 K, below T3D.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(i); SM Fig. 9; Sec. IV.C.2; C-003
- **Would settle it:** τF measured at finer steps through T3D and above, fitted to a dynamic-scaling form.

### D-11: (3 2 4̄) times and exponents comparable to (1 2 0) 3D-like ones

**Claim (verbatim).** "The characteristic relaxation times (τF) and compressed-exponential exponents (γ) extracted from the (3 2 4̄) reflection are comparable in magnitude to those associated with the predominantly 3D-like correlations of the (1 2 0) reflection" (Sec. IV.C.2)

**Internal evidence.** The (1 2 0) slow channel (100 K): τ ≈ 1000–3000 s, γ ≈ 1.5–2.15. (3 2 4̄) (200–220 K): τ ≈ 220–620 s, γ ≈ 1.7–2.1 (Fig. 4(i,j)). γ ranges overlap; τ differ by a factor 2–10 and are compared at different temperatures (100 K vs 200–220 K). At 170–190 K, closer in temperature, (3 2 4̄) τ exceeds the window, which is consistent in order of magnitude with (1 2 0) at 100 K.

**Literature.** Not needed.

**Alternatives.** Common instrumental contributions (D-06).

**Standard practice.** Comparison at a common temperature.

**Strongest reading.** γ values overlap; times are of the same order (10²–10³ s) across different temperatures.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(i,j)
- **Would settle it:** both reflections measured at the same temperatures.

### D-12: γ ≈ 1.7–2.1 signals jammed, spatially correlated, non-diffusive dynamics

**Claim (verbatim).** "The correlation curves are characterized by a compressed exponential with γ ≈ 1.7–2.1, signaling strongly jammed, spatially correlated, and non-diffusive dynamics [48, 54, 55]." (Sec. IV.C.2)

**Internal evidence.** Rests on D-06. The q-dependence of τ that distinguishes ballistic/stress-driven relaxation (τ ∝ 1/q) is not measured: the three ROIs are positions across one Bragg peak chosen by component weight, not a scan of |q − Q_Bragg|. γ ≈ 2 is also the value for uniform drift.

**Literature.** The interpretation follows [48], which offers jamming as an analogy for Cr domains [C-003]; the stress-dipole model behind γ = 3/2 predicts a specific q-dependence [C-006].

**Alternatives.** Drift and normalization (D-06, D-08); beam effects [C-010].

**Standard practice.** P-33, P-35.

**Strongest reading.** If intrinsic, the decays are steeper than exponential, which in the literature is associated with collective, non-diffusive relaxation; that mechanism is not tested here.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d, h, j); C-003; C-006
- **Would settle it:** τ measured as a function of |q − Q_Bragg| at fixed temperature, testing τ ∝ 1/q.

## Group D summary

- Verdicts: 3 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-06, D-12 (E-06, E-07, E-09)
- Registry changes made in this phase: none
