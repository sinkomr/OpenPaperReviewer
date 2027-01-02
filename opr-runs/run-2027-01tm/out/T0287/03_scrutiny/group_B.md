# Group B: Deconvolution and clustering

### B-01: The workflow

**Claim (verbatim).** "Here we demonstrate a data-driven workflow that integrates pixel-wise spectral deconvolution with machine-learning (ML) to analyze tunneling spectroscopy from FeTe0.55Se0.45, an intrinsic TSC." (Abstract)

**Internal evidence.** Figs. 2-4 show each stage applied to a grid at 40 mK and 2 T: fits (3b), embedding and clusters (3c), spatial scatter (3d-g), filtered maps (4).

**Literature.** The material is proposed as an intrinsic TSC in the work the paper cites; Wang et al. support that reading [C-001].

**Alternatives.** Not an interpretive claim.

**Standard practice.** Parameters needed to repeat it are not in the main text (P-1, P-4); that affects reuse, judged under E-04.

**Strongest reading.** The pipeline was built and run on FTS vortex spectra.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2-4
- **Summary:** The figures show the pipeline applied to measured grid spectra.

### B-02: Lorentzian line shape

**Claim (verbatim).** "Lorentzian line shapes reflect quasiparticle lifetime broadening in tunneling spectroscopy (Supplementary Information 3)." (p. 6)

**Internal evidence.** The justification is deferred to Supplementary Information 3. In Fig. 3b the sum of Lorentzians follows the data with visible misfit at the −0.45 mV minimum and at both window edges.

**Literature.** Machida et al. also fit Lorentzians [C-002]; that shows precedent, not that lifetime sets the width here.

**Alternatives.** Thermal, modulation and instrumental broadening also set widths, and have other line shapes.

**Standard practice.** State which broadening dominates against the measured resolution (P-8, P-11).

**Strongest reading.** Lorentzians are a common practical choice for fitting vortex spectra.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Supplementary Information 3, with widths compared with the measured resolution.
- **Summary:** The justification is in supplementary material that could not be opened.

### B-03: Quality of the multi-Lorentzian description

**Claim (verbatim).** "confirming subgap conductance near vortex cores is well described by multiple Lorentzian fittings (Supplementary Information 3)." (p. 7)

**Internal evidence.** One example fit is shown (Fig. 3b), with R² only in the supplement. Fig. 3c shows fitted centres piling up at the window limits: in C1 and C2 the two edge bins are the tallest, about 2-4 times the tallest interior bar, and C0 has small bars there too. Centres stopping at ±0.75 mV are set by the window, not by a measured level. The window edge also sits at the expected ±0.74 meV level [C-001]. In Fig. 3b the data maximum is at −0.08 mV (±0.03) and is represented by two components, at 0.00 and −0.15 mV, so what counts as the zero-bias peak depends on the decomposition.

**Literature.** Machida et al. fit multiple Lorentzians and report peak energies with a stated resolution [C-002].

**Alternatives.** Edge components may stand for coherence-peak tails or a background (no background term is stated). A high R² does not show the decomposition is unique. The authors can reply that the window is deliberately narrow (p. 7), that the edge pile-up is mostly in C1 and C2, which the filter discards, and that the sum tracks the example curve. The edge components are still fitted jointly with the central ones, so they can move weight into or out of C0, and C0 itself has edge entries.

**Standard practice.** Report peak number, bounds, background, residuals and the fraction of parameters at a bound, and show stability (P-4, P-11).

**Strongest reading.** A sum of Lorentzians can reproduce the example spectrum approximately. That individual components are physical levels is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 3c; C-001
- **Would settle it:** Refit with a wider window and stated background; report R², bound-hit fraction and how C0 maps change.
- **Summary:** The sum reproduces an example curve, but many fitted centres sit at the window bounds and component uniqueness is not shown.

### B-04: Spatial coordinates excluded

**Check.** Stated in the methods sentence and consistent with the feature list (centre, amplitude, width, zero-bias proximity, symmetry). So spatial localization of C0 is not built in by position. Full feature definitions are in Supplementary Information 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Summary:** The stated feature set contains no positions.

### B-05: Energy distribution by cluster

**Check.** Fig. 3c histograms show C0 peaked at zero and C1, C2 broad with a dip at zero. Zero-bias proximity is among the clustering features, so this is a description of the clusters, not a test of them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** The histograms show exactly this.

### B-06: Where C0 peaks lie

**Check.** Fig. 3e shows dense groups of C0 points at the vortex positions and near zero bias, with a sparse scatter elsewhere in space and energy. Position was not a feature, so the spatial grouping is not built in.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 3e
- **Summary:** C0 points cluster at vortex positions in the plot.

### B-07: Robust separation of ZBPs by clustering

**Claim (verbatim).** "This cluster separation demonstrates that the unsupervised clustering can robustly distinguish ZBPs from other subgap states" (p. 8)

**Internal evidence.** Fig. 3c shows three well separated groups in one UMAP embedding of one data set. C0 centres are near zero, which is expected when zero-bias proximity is an input feature. C0 nevertheless contains some peaks at the window edges, and a few C0 points sit inside the C2 region of the embedding. No variation of hyperparameters, features, outlier cut or data set is shown in the main text, and "robustly" is not quantified.

**Literature.** No cited work validates this clustering for this purpose.

**Alternatives.** A threshold on fitted centre energy (with width and amplitude cuts) could give much the same C0; nothing compares them. UMAP separations depend on settings.

**Standard practice.** Test stability to parameters, compare with a simple baseline, and validate on synthetic spectra with known components (P-12).

**Strongest reading.** With the chosen features, HDBSCAN returns a cluster of mostly near-zero fitted components that groups at vortex cores. Robustness and advantage over a threshold are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c-g, p. 6
- **Would settle it:** Re-run across UMAP/HDBSCAN settings and with zero-bias proximity removed, and compare C0 with an energy-window selection.
- **Summary:** One clustering run isolates a near-zero group; robustness and advantage over a simple energy cut are not shown.

### B-08: Isolating and mapping the ZBP contribution

**Claim (verbatim).** "This demonstrates that the ML workflow can effectively isolate and map the ZBP contribution from complex LDOS spectra (Supplementary Information 5)." (p. 7)

**Internal evidence.** Fig. 2g,h shows a 10 × 10 crop with components coloured by cluster and then only C0 kept. Removing non-C0 components is what the filter does by construction; it shows the output, not that the output is the true ZBP. The fit concerns of B-03 carry through.

**Literature.** None offered.

**Alternatives.** Overlapping near-zero components can trade weight between C0 and neighbours (Fig. 3b).

**Standard practice.** A synthetic-data or injected-peak test would show recovery (P-11, P-12).

**Strongest reading.** The workflow produces maps of fitted near-zero components.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2g-h, 3b
- **Would settle it:** Recovery of known peaks from synthetic spectra with realistic noise and broadening.
- **Summary:** The filter yields maps of near-zero fit components; accuracy of the isolation is untested.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03, B-07, B-08
- Registry changes made in this phase: none
