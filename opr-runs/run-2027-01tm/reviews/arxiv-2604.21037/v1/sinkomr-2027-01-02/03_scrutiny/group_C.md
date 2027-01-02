# Group C

### C-01: Two hole pockets in both

**Check.** Fig. 3d and 3g both show a contour around the zone centre and elongated features toward M, though the measured intensity is three-fold and much less sharp.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,g
- **Summary:** The two features can be identified in both maps.

### C-02: Trigonal symmetry of both Fermi surfaces

**Claim (verbatim).** "the measured (Fig. 3(d)) and computed (Fig. 3(g)) Fermi surfaces of (Sb2Te3)1(Sb2)2 exhibit the expected trigonal symmetry of the underlying crystal lattice" (Sec. V)

**Internal evidence.** The measured map (Fig. 3d) is three-fold. The computed map (Fig. 3g) is six-fold, and SI Sec. I B says it is built by rotating one K-Γ-K' sector five times 'following the hexagonal lattice symmetry', which imposes six-fold symmetry on it.

**Literature.** No outside source needed.

**Alternatives.** A six-fold contour is also invariant under three-fold rotation, and a P-3m1 crystal with time-reversal symmetry is expected to give one at kz = 0, so the computed map is compatible with the lattice. Because the symmetry was imposed, it does not test it. ARPES matrix elements or kz can make the measured intensity three-fold.

**Standard practice.** P-5.

**Strongest reading.** The measured map shows three-fold intensity, and the computed one is compatible with a trigonal lattice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,g; SI Sec. I B, Fig. S3
- **Would settle it:** Computed map without imposed rotation.
- **Summary:** Measured intensity is three-fold; the computed map has six-fold symmetry imposed by construction, so it does not test the lattice symmetry.

### C-03: Bulk and surface band assignment

**Check.** The assignment is worded as a suggestion. G and M appear in the bulk calculation; G' and M' do not. The photon-energy maps (Fig. S6) do not separate bulk from surface bands clearly, as the SI says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,h; Fig. S6
- **Summary:** A hedged assignment consistent with the bulk calculation.

### C-04: Saddle point at M

**Claim (verbatim).** "In addition to demonstrating the presence of a saddle point and associated van Hove singularity near the M-point" (Abstract (saddle point part); Sec. V)

**Internal evidence.** For n = 2, Fig. 3e shows an upward-curving M band with its minimum at M along Γ-M, and Fig. 3f shows intensity peaking at M along K-M-K with steep branches falling on both sides: the geometry of a saddle. Quantitatively it is weaker. In Fig. 5a the Γ-side points follow a parabola from E(M) = -0.255 eV (recomputed m = 1.66 me, rms 8 meV; a straight line gives rms 9 meV). The K-side points are fitted better by a straight line (rms 7 meV) than by a parabola with its vertex at M (11 meV), and the line reaches k = kM at -0.15 eV, 0.1 eV above the point plotted at M. How the point at M was obtained is not described. No EDC or MDC line cuts are shown.

**Literature.** Li et al. describe the general connection between a two-dimensional saddle point and a van Hove singularity [C-001]. The prediction the paper cites for Sb2Te3 could not be confirmed (F-06).

**Alternatives.** Two different bands (a Γ-side band with a minimum, and a steep band along M-K) could be joined by the single point at M; kz broadening, which the SI calls possibly significant, could also blend states. Neither is excluded by a line-cut analysis. Fig. 3f peaks at M, and by symmetry one band along K-M-K must be flat or gapped there, but the extracted points do not show the turnover.

**Standard practice.** P-16: a saddle is normally shown with second-derivative or line-cut data along both directions through the same k point.

**Strongest reading.** For n = 2, ARPES intensity is consistent with a saddle-like band at M near -0.25 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f; Fig. 5a
- **Would settle it:** EDCs and MDCs through M along both directions, showing one band that turns over at M.
- **Summary:** Saddle-like intensity is seen for n = 2, but a single band with zero slope both ways at M is not demonstrated.

### C-05: Same saddle structure for n = 2-4

**Claim (verbatim).** "ARPES data reveal similar electron energy band dispersions across the antimony telluride homologous superlattice series with 2 to 4 antimonene layers, i.e. (Sb2)n (n = 2, 3, 4), including two hole pockets derived from the bulk G and M bands (Supplementary Material) and the saddle point at M." (Sec. VI)

**Internal evidence.** Figs. 5b,c and S7 show broadly similar spectra. For n = 3 and 4 the M-side intensity at the plotted points is faint and featureless in Fig. 5b,c, and no line cuts are shown. The K-side points lie on a nearly straight line (rms 7.5 and 2.6 meV) that reaches M at -0.076 and -0.030 eV, against -0.095 and -0.065 eV plotted at M.

**Literature.** No outside source needed.

**Alternatives.** As for C-04: separate bands on the two sides of M.

**Standard practice.** P-11, P-16.

**Strongest reading.** The three compounds show similar dispersive intensity, with steep bands along M-K and shallower ones toward Γ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c; Fig. S7
- **Would settle it:** Line cuts at and around M for n = 3 and 4.
- **Summary:** Dispersions look similar, but the saddle for n = 3 and 4 rests on extracted points without visible line-cut evidence.

### C-06: Calculation reproduces the saddle

**Claim (verbatim).** "The behavior is largely reproduced in our scGW calculations, although the calculated feature is flatter than the point-like feature observed in ARPES." (Sec. V)

**Internal evidence.** The claim concerns negative curvature along K-M-K at M. In Fig. S1 the computed peak positions are about -0.27 eV at M and -0.25 eV within ±0.12 Å-1, falling only farther out on the K side: M is slightly below its neighbours, not a maximum. On a wider scale (Fig. 3i) the band is a flat-topped dome that falls steeply beyond about ±0.12 Å-1. Tracing the ridge in Fig. 3b gives the same (M about -0.24 eV, rising to about -0.23 eV toward K before falling), and Fig. 3i has a small central dip. Along Γ-M the calculation rises toward Γ as the measurement does. The 0.6 eV rigid shift was chosen to align with ARPES at Γ and M, so agreement in energy is not a test.

**Literature.** No outside source needed.

**Alternatives.** The paper itself states that the calculated feature is flatter. The 10-30 meV dip could be a numerical artefact of the analytic continuation; then the calculation is flat at M along K-M-K, which is still not the sharp maximum the ARPES analysis reports.

**Standard practice.** P-19: convergence and spin-orbit coupling are not addressed.

**Strongest reading.** The calculation gives negative curvature along K-M-K on a scale of a few tenths of Å-1 and rises toward Γ, as the paper's 'flatter' wording allows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; Fig. 3b,i; Methods
- **Would settle it:** A converged calculation with spin-orbit coupling giving the sign of the curvature at M along both directions.
- **Summary:** A flat-topped dome along K-M-K with a slight dip at M: saddle-like only on a broad scale, with no maximum at M itself.

### C-07: DOS peak from the saddle

**Claim (verbatim).** "the sharp peak in the DOS slightly below EF in Fig. 3(c) likely corresponds to the saddle point observed in ARPES." (Sec. V, Fig. 3c)

**Internal evidence.** Fig. 3c is described as summed along Γ-M-K-Γ. A sum along a line weights whatever is flat on that line and is not a density of states, which integrates over the zone. The curve has many peaks of similar or greater height, and the marked one is not singled out by any analysis.

**Literature.** A saddle point in two dimensions gives a divergence of the zone-integrated DOS [C-001].

**Alternatives.** The peak can come from any flat segment of the path.

**Standard practice.** P-5, P-8.

**Strongest reading.** The path sum has a peak where the computed band is flat near M.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c caption; Sec. V; C-001
- **Would settle it:** A k-integrated DOS with the contribution of the region around M shown.
- **Summary:** A sum along a k-path cannot identify a van Hove singularity.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
