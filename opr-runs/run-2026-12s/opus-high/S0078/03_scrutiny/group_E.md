# Group E: Synthesis, interpretation and significance

Passages re-read: abstract (p. 2), pp. 3–5 (Introduction), pp. 16–19 (Discussion, Conclusion), p. 25 (O2 window), Fig. 9. Outside sources: [32] full text (C-001); [31] and [30] abstracts via Crossref (C-002, C-003); Mráz & Schneider 2006 abstract (C-004).

### E-01: A multiscale framework is established

**Claim (verbatim).** "Here, we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality in sputtered SiOx /Cu/SiOx -based systems." (abstract S2)

**Internal evidence.** The paper assembles four components: device statistics and clustering (Sec. II A), KDE yields and a regime-to-n_VO relabelling (Sec. II B), one plasma simulation and an MD map (Sec. II C). The reverse chain runs from measured I–V curves to n_VO only through hand-chosen parameter sets (C-01, C-05). The forward chain runs from one plasma condition, which is not mapped to the experimental 100–200 W powers, to MD at a single 35 eV energy (D-09, D-10). The two meet only in a directional comparison (D-09): no quantity is predicted forward and compared with a measurement. The framework is therefore a set of linked analyses whose junctions are qualitative.

**Standard practice.** P-12, P-14: "establish" implies that the connection makes testable predictions; none is tested (for example, a forward prediction of the yield at a power not used to build the model).

**Strongest reading.** The paper proposes, and partly populates, a multiscale workflow: statistical regime yields from a large device set, a model-based relabelling of regimes as effective defect densities, and plasma/MD simulations that are directionally consistent with the radial trend.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05, D-09
- **Basis:** paper: Secs. II B–C; pp. 26–27 (one plasma condition)
- **Would settle it:** one out-of-sample forward prediction (e.g., yields versus r at a power not used in the reconstruction) compared with measured wafers
- **Summary:** A workflow is proposed and partly populated, but its reverse and forward halves meet only qualitatively and no prediction is tested.

### E-02: Not deterministic, but a probabilistic cascade

**Claim (verbatim).** "we show that device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence." (abstract S3)

**Internal evidence.** Shown: at fixed recorded process parameters, regime outcomes are distributions (B-03, B-07), and regimes interleave from device to device (Fig. S2, SI p. 3), so no smooth or wafer-level process variable fixes an individual device's regime: the "not deterministic" half holds. Not shown: (1) that the residual variability is intrinsic rather than due to device-level protocol or classification effects, or how much of the occupation is set by unrecorded wafer-level variables (B-04; U_sweep chosen by device behaviour, p. 20; two wafers at identical nominal settings differing grossly, Fig. S2a/c); (2) any probabilistic link at the "defect formation" or "defect-state evolution" stages: the plasma and MD results are single deterministic maps without replica statistics (D-07), and the defect-state stage is a fixed per-regime label (C-01). The word "cascade" names a hypothesis that the paper has not tested stage by stage.

**Literature.** C-003 (same stack, abstract): SiOx and Cu thickness gradients determine switching, an example of a deterministic, position-dependent variable not recorded here.

**Alternatives.** Deterministic dependence on unrecorded variables (thickness, Cu loading, chamber history, measurement protocol): not excluded.

**Standard practice.** P-8, P-13: separating stochastic from hidden-variable variation needs within-device cycling statistics, spatial correlation of labels, and measured local film properties.

**Strongest reading.** Process conditions do not determine an individual device's regime; recorded conditions shift regime probabilities. That this arises from a probabilistic cascade through defect formation and defect-state evolution is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 20; Figs. 5, S2; C-003
- **Would settle it:** a spatial autocorrelation and repeat-cycling analysis showing that residual regime variability is uncorrelated with neighbours and with measured thickness
- **Summary:** Process conditions do not fix individual regimes and shift their probabilities, but no defect-formation or defect-state stage is shown to be probabilistic.

### E-03: Wafer position is the dominant source of systematic variability

**Claim (verbatim).** "Across these scales, wafer position emerges as the dominant source of systematic variability" (Sec. IV, p. 18)

**Internal evidence.** Fig. 9: r_wafer has the largest marginal yield sensitivity (≈ 15 %, against ≈ 6 % for the next parameter), and Fig. 5 shows tens-of-percent radial changes at every condition. The KDE bandwidth for r is the smallest (0.05, Table II). Among the recorded parameters, the statement holds by a factor of ≈ 2.5 in the cluster-mean sensitivity of Fig. 9. The ± RMS spreads across clusters overlap (r ≈ 7–23 %, t ≈ 2–10 %), so the lead holds on average, not necessarily for every regime.

**Alternatives.** That r carries the effect of an unrecorded radial variable (thickness, Cu loading) does not change this claim, which is about position, not mechanism (E-04).

**Strongest reading.** As stated, for the recorded parameters.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9, Fig. 5, Table II
- **Summary:** Fig. 9 shows radial position as the leading marginal sensitivity by ≈2.5×, and Fig. 5 shows large radial changes.

### E-04: Through plasma-induced gradients in stoichiometry and ion-to-particle ratio

**Claim (verbatim).** "through plasma-induced gradients in SiOx stoichiometry and the ion-to-deposited-particle ratio" (Sec. IV, p. 18; also Sec. III p. 16)

**Internal evidence.** The mechanism rests on one plasma simulation (5 % O2, V_rf = 250 V), whose absolute stoichiometry is not validated (D-03); the Si-flux radial profile, needed for the ion-to-deposited-particle ratio, is not shown; and MD reproduces the direction but not the size of the reconstructed trend (D-09). Two observations in the paper sit uneasily with stoichiometry as the driver. (1) The O2 flow fraction (5–25 %) has the weakest effect of all eight parameters (Fig. 9, B-09), yet the 5 % simulation gives a strongly sub-stoichiometric film (x = 1.25–1.7) with a partly unpoisoned racetrack (x ≈ 0.9 at the target, p. 12); the paper calls 5–25 % a "poisoned-mode process window" (p. 25) without showing that x is unchanged across it. (2) Deposition time ranks second in Fig. 9; time at fixed rate is film thickness, a non-plasma variable.

**Literature.** The same group, in the same stack on a 4-inch wafer, found that "The findings highlight the importance of SiOx and Cu thickness in determining switching behavior" [C-003, abstract]. Sputter-deposited thickness and the sub-monolayer Cu loading (p. 20) are both expected to vary radially, and neither is measured or included here. Energetic negative oxygen ions in reactive magnetron sputtering include a population "with energies corresponding to the target potential" [C-004, abstract]; with a self-bias of ≈ −110 V (SI p. 4), such ions would reach the substrate with ≈ 100 eV, about four times the 25–28 eV mean Ar+ energy (Fig. 7c), and their flux at the substrate is not reported although O− is simulated (p. 26).

**Alternatives.** (a) Radial SiOx thickness and Cu-loading profiles: not excluded; consistent with t_SiOx ranking second. (b) O− bombardment: not examined. (c) Unrecorded wafer-level variables: not excluded (B-04).

**Standard practice.** P-8, P-13, P-27: measured thickness and composition maps (ellipsometry, XPS or RBS) on centre and edge, and the plasma model validated against the measured rate profile.

**Strongest reading.** A plasma-gradient mechanism is a plausible hypothesis that agrees in sign with the reconstructed radial trend; it is not established over ordinary alternatives that the authors' earlier work identifies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, p. 12, p. 25, pp. 26–27; C-003; C-004
- **Would settle it:** measured SiOx thickness, Cu loading and composition versus r on several wafers, included as covariates in the yield model
- **Summary:** The plasma-gradient mechanism is a plausible hypothesis; thickness, Cu-loading and O− alternatives are not tested, and the O2 insensitivity is unexplained.

### E-05: Ensemble integration across heterogeneous subdomains explains large-area variability

**Claim (verbatim).** "Furthermore, macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices." (abstract S6)

**Internal evidence.** No subdomain is measured or simulated: the CIC model is 1D (p. 25), and no defect-correlation length is given (E-06). The argument has a quantitative problem. If a device integrates N independent subdomains, the device-to-device spread of an averaged response scales as 1/√N, so integration reduces variability; going from 100 to 2500 µm² multiplies N by 25 and should cut the spread about fivefold. The paper reports a "weak dependence on device area" (p. 18), and A_device has almost no effect on yields (Fig. 9, ≈ 0.8 %). That pattern fits variability set by device-scale or wafer-scale variables, or by a few dominant paths (the filament case the paper mentions, p. 17), more naturally than averaging over many independent subdomains. Ensemble integration may describe how a device conducts; it does not explain why large devices vary.

**Literature.** [31] (C-002, abstract) describes Cu-PC pathways recruited "into a parallel conduction ensemble", supporting parallel conduction inside a device, not an account of device-to-device variability. [46] was not opened.

**Alternatives.** Device-to-device variability from local film properties (C-003) or from dominant single pathways: not excluded.

**Standard practice.** P-13: the variance of regime-defining features as a function of device area, at fixed process conditions.

**Strongest reading.** It is plausible that a large device's conduction is a parallel sum over laterally heterogeneous regions (C-002); that this explains the observed variability is argued, not shown, and the area data point the other way.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 17, p. 18, Fig. 9; C-002
- **Would settle it:** device-to-device variance of regime features versus area (100 vs 2500 µm²) at fixed process conditions and radius
- **Summary:** No subdomain is measured; averaging over independent subdomains should reduce variability with area, which the weak area dependence does not show.

### E-06: Devices exceed defect-correlation lengths by several orders of magnitude

**Claim (verbatim).** "Given that the lateral dimensions of the investigated devices exceed plausible defect-correlation lengths by several orders of magnitude" (p. 17)

**Internal evidence.** No correlation length is stated or measured. Devices of 100–2500 µm² have sides of 10–50 µm; against the ≈ 100 nm Cu-particle diameter cited from [31] (p. 4, not verified here), the ratio is 100–500, 2.0–2.7 orders of magnitude. The statement is plausible but untestable as written.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 17, p. 20 (device areas)
- **Would settle it:** a measured lateral correlation length (e.g., from conductive-AFM maps or Cu-particle spacing in TEM)
- **Summary:** No correlation length is given; against ≈100 nm Cu particles the ratio is 2–2.7 orders, so the statement is plausible but untested.

### E-07: Weak area dependence means devices are above the correlation scale

**Claim (verbatim).** "The weak dependence on device area within the investigated 100–2500 µm2 range suggests that even the smallest studied geometries remain above characteristic defect-correlation scales [31]." (p. 18)

**Internal evidence.** The weak dependence of yields on area is shown (Fig. 9, A_device ≈ 0.8 %). The inference does not follow. Weak dependence of regime fractions on area is consistent with any correlation length if the regime is set by device-scale or wafer-scale properties; and in the ensemble picture the spread, not the fractions, should change with area (E-05). [31] reports "area-scaling analyses" (C-002, abstract) but the abstract does not give their result; the full text could not be reached.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, p. 18; C-002
- **Would settle it:** variance versus area at fixed conditions, as for E-05
- **Summary:** Weak area dependence of yields is shown, but it does not measure a correlation length.

### E-08: Smaller devices should be more deterministic

**Claim (verbatim).** "whereas scaling toward smaller active volumes is expected to reduce ensemble averaging and promote more deterministic functional specialization." (p. 18)

**Internal evidence.** No device below 100 µm² is studied. On the paper's own ensemble picture, less averaging means larger device-to-device fluctuations, so smaller devices would be less predictable from process conditions, though each might sit in a purer single state. The statement does not say which is meant and is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 18
- **Would settle it:** measurements on sub-µm² devices from the same wafers, comparing regime purity and device-to-device spread
- **Summary:** An untested prediction; reduced averaging would increase device-to-device spread, so "more deterministic" needs definition.

### E-09: A shift toward probabilistic defect-state design

**Claim (verbatim).** "These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design and establish a physically grounded framework for understanding and controlling functional variability" (abstract S7)

**Internal evidence.** The paper shows that recorded process parameters shift regime probabilities (B-07, E-03), which is a useful engineering finding: yield maps of this kind are a practical tool. "Physically grounded" rests on the latent descriptor (C-05) and the forward link (D-09), both of which hold only in narrower form; "controlling" is not demonstrated: no wafer was fabricated to a predicted target distribution.

**Standard practice.** P-12, P-14.

**Strongest reading.** Large-scale regime-yield mapping gives an empirical, probabilistic description of how recorded process parameters shift switching-type occupation in this stack, with a proposed physical interpretation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05, D-09
- **Basis:** paper: Secs. II–IV
- **Would settle it:** a fabrication run in which conditions are chosen from the framework to hit a target regime distribution, then measured
- **Summary:** An empirical probabilistic yield description is shown; "physically grounded" and "controlling" outrun the qualitative forward link and untested predictions.

### E-10: Earlier work showed time- and temperature-dependent Cu clustering

**Check.** [31] (C-002, abstract) reports "the controlled thermal evolution of embedded copper into laterally extended, pancake‐like nanoparticles (Cu‐PCs)", observed by in situ TEM, which supports the cited content. The ≈ 100 nm diameter could not be checked, because only the abstract was reachable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The abstract of [31] confirms thermal evolution of Cu into pancake-like particles; the 100 nm size was not checked.

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
