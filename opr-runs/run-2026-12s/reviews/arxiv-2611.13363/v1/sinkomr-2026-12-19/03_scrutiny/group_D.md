# Group D: Se M4,5 edge

### D-01: Feature assignment

**Claim (verbatim).** "We assign the transient reflectance changes at ~57.5 eV and ~59.3 eV to an XUV transition from the Se 3d3/2 core-level to the VBs and CBs, respectively." (p. 8)

**Internal evidence.** The BSE (Fig. 3c, S5) gives a hole-induced positive double structure at 55.5–57 eV and an electron-induced negative band at 58.5–60 eV, matching the observed positive band near 56.5–57.6 eV and negative dip at ≈59.3 eV (Fig. 3b). For the dynamics, the assignment is tested only by Fig. 3d: the 3d3/2→VB feature (57.5 eV) rises (τ = 0.7 ± 0.3 ps) while the 3d5/2→VB feature (56.5 eV), which should probe the same valence states, decays (τ = 0.9 ± 0.2 ps). Two core-level replicas of one final-state population should evolve in parallel; their opposite trends mean at least one trace contains another contribution. The text itself assigns the 58.1 eV bleach to 3d5/2→CB and says it "disappears" at later times, which would add positive signal to its low-energy neighbours. In Fig. 3b (0.07 ps) the feature at 58.1 eV is a local maximum near 58.3 eV after a minimum near 57.9 eV (±0.1 eV), and the BSE has no structure there. The static Se edge (Fig. S3b) is not well reproduced (experimental maximum at ≈57.7 eV absent in theory).

**Literature.** The spin–orbit spacing is cited to [36], which does not address Se 3d (D-02) [C-005].

**Alternatives.** Overlap of the decaying 58.1 eV bleach with the rising 57.5 eV feature (assuming widths of ≈1 eV); different final-state projections for 3d3/2 and 3d5/2.

**Standard practice.** Show the 3d5/2/3d3/2 replicas with a doublet-constrained fit (P-8, P-26).

**Strongest reading.** The static assignment of the negative band at ≈59.3 eV to electrons and the positive band near 56.5–57.5 eV to holes is reasonable; the doublet-resolved dynamics are not self-consistent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 3d, S3b, p. 8
- **Would settle it:** doublet-constrained global fit of the Se edge with a time-dependent hole and electron weight.
- **Summary:** Reasonable for the static bands; the two spin–orbit hole replicas evolve oppositely.

### D-02: Spin–orbit spacing and its citation

**Claim (verbatim).** "two spin-orbit separated Se 3 core levels, 3d3/2 and 3d5/2, with ~ 1 eV energy spacing" (p. 8)

**Check.** The cited source [36] concerns hard-x-ray Ir L-edge branching ratios in 5d compounds (and Re compounds), not Se 3d core levels [C-005]; it cannot support the number. The paper's own measured and BSE spectra (Fig. 3b dashed lines at 56.5 and 57.5 eV) are consistent with ≈1 eV; a Se 3d splitting of this order is standard knowledge that this review did not check against an opened source.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-005
- **Would settle it:** cite a Se 3d core-level measurement.
- **Summary:** The cited source does not contain Se 3d information; the value is probably right.

### D-03: Se-edge BSE best agreement

**Claim (verbatim).** "For lineouts following carrier thermalization (Fig. 3b, blue dashed line), BSE state-filling of an electron cutoff energy of 3.1 eV and a hole cutoff energy of 1.5 eV best agree with experiment." (p. 8)

**Internal evidence.** Fig. 3b (2.3 ps): both curves have peaks near 56.6 and 57.6 eV and a dip at ≈59.4 eV; the experiment has a shoulder near 58.2 eV and a different rising edge between 59.5 and 61 eV; theory peak intensities are lower. Four cutoff values (1.5, 2.0, 2.5, 3.1 eV) are tried for holes (Fig. S5c) and electrons are fixed at 3.1 eV; "best agree" is a visual choice among these without a misfit measure. At 0.07 ps the best hole cutoff is 2.5 eV (p. 8). The step between 3.1 and 2.5 eV is 0.6 eV, which is the "0.6 eV higher hole cutoff on Re sites" later quoted (E-01).

**Literature.** As D-01.

**Alternatives.** Other combinations of cutoffs, broadening, offsets.

**Standard practice.** Fit with a defined metric and report cutoff uncertainty (P-20, P-21).

**Strongest reading.** Among the four hole cutoffs computed, 1.5 eV looks closest at 2.3 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, S5, p. 8
- **Would settle it:** a quantitative fit over a finer cutoff grid.
- **Summary:** Visual best match on a coarse four-point grid.

### D-04: Electron thermalization at the Se edge

**Claim (verbatim).** "The lack of a clear Se M4,5 edge thermalization signal and our BSE modeling indicates that electronic thermalization is not readily resolved at the edge." (p. 9)

**Internal evidence.** Fig. 3d shows the electron 3/2 trace (59.3 eV) going from ≈ −2.5 × 10^-4 to ≈ −1.3 × 10^-4 (a decrease of ≈48 ± 12% in magnitude), fit with τ = 0.8 ± 0.4 ps, labelled in the caption "a thermalization time constant". The BSE with Ee fixed at 3.1 eV predicts a constant negative feature (Fig. S5c: identical at 59.4 eV for all hole cutoffs), so the observed decay is not accounted for by the model. The statement says no thermalization is resolved, whereas the figure caption assigns a thermalization time constant to the same trace; a decaying blocking signal can also come from carrier loss. A peak shift of the dip at 59.3 eV is not shown.

**Literature.** [C-007] (Auger recombination in this material) is not discussed.

**Alternatives.** Auger or other recombination at ≈1 pair/cell; electron energy relaxation; heating.

**Standard practice.** Peak-position and amplitude traces for the electron band with a loss model (P-10, P-23).

**Strongest reading.** No spectral shift of the electron dip is shown, while its amplitude decays by about half in ≈1 ps; the cause is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, S5c, p. 9; C-007
- **Would settle it:** peak position and area of the 59.3 eV dip versus delay and versus fluence.
- **Summary:** Text says electron thermalization is not resolved while Fig. 3d fits one to a decaying electron signal.

### D-05: Se edge probes different conduction bands

**Claim (verbatim).** "this suggests the Se M4,5 edge’s is sensitive to different CBs than the Re edge" (p. 9)

**Internal evidence.** Best agreement needs Ee = 2.0 eV at Re and 3.1 eV at Se, a 1.1 eV (3.1 − 2.0) difference, said to arise from element-specific projected densities (SI p. 19). No calculation shows that the Se-projected conduction DOS at 3.1 eV differs from the Re-projected DOS in a way that explains it; Fig. 3e/1c show Se weights in the CB that are small. The explanation is made after the fact to remove a discrepancy between the two edges, and the text also says (p. 9) "photoexcited electrons are distributed on both Re and Se atoms".

**Literature.** None cited.

**Alternatives.** The fixed Ee is not a fitted parameter; a common electron distribution would fit both edges if Ee were allowed to vary, or the models are insensitive to Ee over that range.

**Standard practice.** Test by fitting both edges with a common electron distribution (P-7, P-26).

**Strongest reading.** The best-agreeing electron cutoffs differ between edges; the reason is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 8–9, SI p. 19
- **Would settle it:** a joint fit of both edges with one electron distribution, and element-projected CB DOS at the relevant energies.
- **Summary:** An after-the-fact explanation of an Re/Se discrepancy with no calculation.

### D-06: Evolution of the Se spectrum

**Check.** Fig. 3b (2.3 ps) shows a new peak at ≈57.6 eV that is absent at 0.07 ps, where the curve decreases through 57.5 eV; the 58.1 eV region is a minor structure at 0.07 ps. The statement is an accurate description of the spectral change, with the caveat in D-01 that the 58.1 eV "reduced absorption" is a weak local feature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A peak near 57.6 eV appears by 2.3 ps (Fig. 3b).

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06
- Registry changes made in this phase: none
