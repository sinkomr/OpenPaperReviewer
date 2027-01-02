# Phase 3: Group C, The gap under circular driving

### C-01: Existence of the light-induced gap

**Claim (verbatim).** "Here we directly observe this light-induced Dirac gap in monolayer graphene." (Abstract)

**Internal evidence.** At K and 0 fs the EDC has a minimum near 0 eV between maxima near -0.17 and +0.2 eV (Fig. 3f,h, Fig. 4j); at 200 fs and under linear pumping it is one peak at 0 (Figs. 3g, 4j). A gapless cone with replicas at +/-0.31 eV would peak at 0.

**Literature.** Gap size is of the order expected from Floquet theory [C-002].

**Alternatives.** Matrix elements: shared with the linear and 200 fs spectra only in part, but a single-geometry artefact would not switch with pump polarization. Volkov states: replicate the initial bands and do not empty the K point by themselves at normal incidence. Space charge and heating: expected for linear pumping too.

**Standard practice.** One flake, no stated repeats (P-8); resolution not stated (P-10). These are gaps but do not remove the contrast.

**Strongest reading.** A gap of order 0.2 eV at the K point during the circular pump.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,f,h; paper: Fig. 4j
- **Summary:** A dip at the Dirac energy appears only at overlap under circular pumping, which a gapless cone with replicas would not give.

### C-02: Recovery after the pulse

**Check.** Figs. 2e and 3a show a single cone without replicas or suppression at K. The two panels differ in left-right intensity balance, which does not affect the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2e, 3a
- **Summary:** Shown directly.

### C-03: Confinement to overlap

**Check.** The R2 and R3 traces in Fig. 2k are peaked at zero delay and flat beyond about 150 fs, unlike the conduction-band trace R1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2k
- **Summary:** Fig. 2k traces return to baseline outside the overlap.

### C-04: What the Dirac-point suppression shows

**Claim (verbatim).** "Their similar temporal evolution further identifies the intensity suppression near the Dirac point as a coherent Floquet response associated with the light-induced Dirac gap." (p. 9)

**Internal evidence.** R3 follows R2 in time.

**Literature.** Not needed.

**Alternatives.** Transfer of spectral weight into sidebands lowers the intensity at K under any pump polarization, with or without a gap. No R3 trace is shown for linear pumping.

**Standard practice.** The same trace for linear pumping (P-3).

**Strongest reading.** The suppression is coherent with the pump field. The gap evidence comes from the EDCs and polarization contrast.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2k
- **Would settle it:** R3 against delay under linear pumping.
- **Summary:** Timing shows a field-driven effect, not that the loss is due to a gap.

### C-05: Timing of the gap

**Claim (verbatim).** "Time- and angle-resolved photoemission spectroscopy reveals that the gap emerges simultaneously with the optical field" (Abstract)

**Internal evidence.** Panels at -25, 0 and 31 fs show suppression at K; -200 and 200 fs do not. Gap size against delay is not extracted, so “simultaneously” means within the cross-correlation of about 140 fs.

**Literature.** Not needed.

**Alternatives.** A fast electronic process shorter than the pulses would look the same.

**Standard practice.** A gap-versus-delay series would be stronger (optional).

**Strongest reading.** As written, at the time resolution of the experiment.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-e,k
- **Summary:** Gap signatures are present at overlap and absent at +/-200 fs, within about 140 fs resolution.

### C-06: Suppression at K at overlap

**Check.** The K EDC in Fig. 3f has a minimum near 0 eV that the 200 fs EDC lacks. The separate branches are broad; their positions are treated under C-07 and C-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,f
- **Summary:** Visible in the image and the EDCs.

### C-07: Extraction of the dispersion

**Claim (verbatim).** "Tracking the momentum-dependent peak positions allows us to extract the gapped dispersion (tick marks in Fig. 3f)" (p. 9)

**Internal evidence.** The inner ticks at K (about +/-0.10 eV) sit on the flanks of the broad maxima near -0.17 and +0.2 eV. The text does not say how ticks away from the fitted momenta were placed.

**Literature.** Not needed.

**Alternatives.** Tick positions guided by the Floquet calculation.

**Standard practice.** Full fit parameters and constraints (P-7).

**Strongest reading.** A dispersion consistent with the six-band Floquet model, not one read from separate peaks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f,h
- **Would settle it:** Report the fit model, starting values, constraints and parameters for each EDC.
- **Summary:** Several marked positions, including the gap-defining pair, are fit components rather than visible maxima.

### C-08: Gap magnitude and its uncertainty

**Claim (verbatim).** "Fitting these peak positions gives the gap value ∆0 = 203 ± 30 meV (Fig. 3h)." (p. 11)

**Internal evidence.** Refit of the data points plotted in Fig. 3h at K (77 points; unweighted least squares, free constant offset). Best-fit inner splitting: six Lorentzians 0.27 eV (0.20-0.32 eV among solutions within 10% of the best residual), five 0.28 eV, six Gaussians 0.33 eV, four Lorentzians or Gaussians 0.37 eV. The corrected Akaike criterion separates these five models by at most 6 units. With six Lorentzians, fixing the splitting anywhere from 0.20 to 0.30 eV changes the root-mean-square residual by about 2%. A trace of the line in Fig. 3f gives the same pattern (0.21-0.37 eV). The stated uncertainty covers fit statistics and integration window, not the model. The text says the value comes from fitting “peak positions”, the Methods from fitting each EDC.

**Literature.** The six-peak model matches the level scheme of Floquet theory [C-002], which is a reasonable prior but makes the value model-assisted.

**Alternatives.** Different peak number or line shape, above. The authors can answer that Floquet theory fixes six levels (Methods, p. 16) and predicts 0.216 eV; that makes the value conditional on the theory it is compared with.

**Standard practice.** Model comparison and stated constraints (P-7, P-9).

**Strongest reading.** A gap of roughly 0.2-0.4 eV, about 0.2-0.3 eV if the six-band Floquet level scheme is assumed. Digitization limits the precision of this refit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3h; paper: p. 16
- **Would settle it:** Refit the raw EDCs with stated constraints and report the spread across peak number, line shape and background.
- **Summary:** Acceptable refits give 0.20-0.37 eV, a range much wider than the stated 30 meV.

### C-09: Calculation reproduces the spectra

**Claim (verbatim).** "Floquet calculations reproduce both the gap and the accompanying sidebands (Fig. 3c,d), supporting their light-induced origin." (p. 9)

**Internal evidence.** Independent check: the exact rotating-frame result at K, Delta = sqrt((hbar omega)^2 + 4 g^2) - hbar omega with g = v_F e E0/omega = 0.212 eV, gives 0.216 eV. The agreement depends on the field of B-03.

**Literature.** Consistent with Floquet theory [C-002].

**Alternatives.** None for the calculation itself.

**Standard practice.** The calculation does not include broadening beyond the pulses.

**Strongest reading.** As written, at E0 = 1.0e8 V/m.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d
- **Summary:** At the stated field the model gives about 0.22 eV, as shown.

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
