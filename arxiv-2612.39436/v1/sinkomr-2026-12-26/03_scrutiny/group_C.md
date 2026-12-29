# Group C: Edge enhancement and dynamics

### C-01: title

**Claim (verbatim).** "Atomic scale visualization of edge photocurrent in topological crystalline insulator Pb1-xSnxSe" (Title)

**Internal evidence.** The ΔI maps (Figs. 2e, 3a, 4a) are nanometre-resolution: the edge feature is about 8 to 10 nm wide (Fig. 3b) and no atomic periodicity appears in any ΔI image. Atomic resolution is shown only in static topography (Supp. Fig. 1). The measured quantity is the delay-dependent pair-pulse component ΔI, not a photocurrent as such.

**Literature.** Sessi et al. [C-001] find the static edge state itself about 10 nm wide, so the ΔI width is consistent with it.

**Alternatives.** Tip shape: the step in Fig. 3b is spread over about 10 nm, much broader than in Supp. Fig. 1d, so the lateral resolution in these scans may be set by the tip.

**Standard practice.** Resolution of the ΔI channel should be shown (P-2).

**Strongest reading.** Nanometre-scale mapping of a delay-dependent light-induced current at step edges.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; Fig. 2e; Supp. Fig. 1
- **Would settle it:** ΔI maps with a sharp tip and pixel size below the lattice constant, or wording of nanometre scale.
- **Summary:** Mapping is at nanometres, not atomic scale, and of a pair-pulse signal.

### C-02: edge-enhanced sub-ps current

**Claim (verbatim).** "Local USTM measurements on step edges of the non-trivial x=0.3 compounds show an edge-enhanced transient current which decays within a picosecond." (Abstract)

**Internal evidence.** Seen on three x = 0.3 samples at odd steps (S1 Fig. 2, S3 Fig. 4, S4 Supp. Fig. 9), peak ratios 1.45 to 1.78 at -75/-80 mV; decay to the noise level by about 1 ps (Fig. 2g).

**Literature.** No earlier work is needed.

**Alternatives.** Static edge LDOS or tip geometry at the step would also give an enhancement; that bears on the interpretation (D-03, D-04), not on the observation.

**Standard practice.** Three samples is good replication for STM (P-8); no uncertainties are quoted.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2f,g; 4b; Supp. Fig. 9b
- **Summary:** Reproduced across samples; decays within 1 ps.

### C-03: 40% enhancement

**Check.** Fig. 3b peak 1.45 and Fig. 2f 5.6/3.85 = 1.45. The number depends on conditions: 1.2 to 1.65 with fluence (Supp. Fig. 4) and up to 1.78 on S4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Fig. 2f
- **Summary:** Correct for S1 at these settings.

### C-04: simple exponential decay

**Claim (verbatim).** "The time evolution of ΔI exhibits a simple exponential decay" (p. 4, Fig. 2g)

**Internal evidence.** The normalized data of Fig. 2h have a shoulder at 0.4 to 0.45 ps (0.975 at 0.44 ps). From 0.5 ps a single exponential with no offset fits well (rms 0.012) with τ = 0.17 ps; over 0.4 to 1.4 ps the rms is 0.044.

**Literature.** Not needed.

**Alternatives.** The shoulder can be instrument response or a finite rise.

**Standard practice.** State fit function and window (P-5).

**Strongest reading.** Approximately exponential decay after about 0.5 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g,h
- **Would settle it:** The tabulated ΔI(td) and the fit function.
- **Summary:** Exponential only after an initial shoulder.

### C-05: decay constant 0.33 ps

**Claim (verbatim).** "showing the same decay time constant of ≈ 0.33 ps" (Fig. 2h caption)

**Internal evidence.** Digitized Fig. 2h (about ±0.02): 0.42 at 0.6 ps, 0.02 at 1.0 ps, 0.01 from 1.1 to 1.4 ps. A 0.33 ps exponential from 1 at 0.4 ps would give exp(-0.6/0.33) = 0.16 at 1.0 ps, seven times the data. Least squares: τ = 0.21 ps (0.4-1.4 ps, no offset), 0.24 ps (with offset), 0.16 ps (from 0.5 ps). An exponential with a free offset fitted to 0.4-0.96 ps does give about 0.35 ps, but with an offset of -0.28, which the data at 1.1-1.4 ps (+0.01) do not have. The drawn grey line crosses zero near 0.95 ps, as such a fit would.

**Literature.** Not needed.

**Alternatives.** The stated value is probably a fit with a negative offset over the early window; the paper gives no fit function.

**Standard practice.** Fit function, window, offset and uncertainty (P-2, P-5).

**Strongest reading.** The signal falls to 1/e about 0.2 ps after the first point; 0.33 ps needs a baseline the data do not show.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h
- **Would settle it:** The fit function and parameters; refit over the full window with the response deconvolved.
- **Summary:** With the plotted baseline the data give about 0.16-0.24 ps; 0.33 ps needs a negative offset.

### C-06: same relaxation mechanism

**Claim (verbatim).** "The identical decay time constants on the terrace and edge indicates that the relaxation back to equilibrium proceeds by the same mechanisms in both cases." (p. 4)

**Internal evidence.** The normalized curves overlap within the spread (Fig. 2h). The maps do not agree as well: in Fig. 2f the edge-peak/terrace ratio is about 1.45 at 0.4 ps and 1.9 at 0.7 ps, and its 0.7 ps levels (0.55 and 1.07 pA) are well below those in Fig. 2g (about 0.9 and 1.6 pA).

**Literature.** Not needed.

**Alternatives.** A common instrument-limited decay (B-01) would also make all positions identical, whatever the mechanism.

**Standard practice.** Instrument response (P-10).

**Strongest reading.** The line data show closely similar terrace and edge decays; the maps suggest the edge may fall somewhat more slowly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f-h
- **Would settle it:** Cross-correlation measurement showing the decay is slower than the response.
- **Summary:** Same curve shape does not show same mechanism, and Fig. 2f's edge/terrace ratio changes with delay.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
