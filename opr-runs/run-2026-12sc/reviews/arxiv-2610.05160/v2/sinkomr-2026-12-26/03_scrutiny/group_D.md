# Phase 3: Group D: Exact-diagonalization calculations

### D-01: Theory accurately reproduces the dependence on wave vector

**Claim (verbatim).** "accurately reproduce the observed wave vector dependence and directional variation in the Brillouin zone" (Abstract)

**Internal evidence.** x = 0: ED 359, 344, 411 meV against 287, 261, 328 meV at (0.25,0.25), (0.25,0), X (25–32% high). Doped (ED x = 0.125, data x = 0.10): (0.125,0.125) 104 against about 190 meV; ED rises to 155 at (0.25,0.25) while the data are flat within error (about 190 and 185). Sec. IV A itself says 'qualitative agreement' and that softening 'is then systematically overestimated'.

**Literature.** Not needed.

**Alternatives.** Doping mismatch (0.125 against 0.10) and cluster size do not obviously account for a factor of 1.8 at x = 0.10.

**Standard practice.** 'Accurately' needs a quantitative comparison within stated uncertainties (P-14).

**Strongest reading.** The calculation reproduces qualitatively that softening is much larger along (h,h) than at X.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a,b, Sec. IV A
- **Would settle it:** A table of ED and experimental peak energies with a stated tolerance.
- **Summary:** Calculation and data differ by up to a factor of 1.8; from (0.125,0.125) to (0.25,0.25) the calculation rises while the data are flat; only qualitative anisotropy agrees.

### D-02: Theory captures nodal softening and no softening at X

**Claim (verbatim).** "both the softening at the zone center (0.25, 0.25) and the absence of softening at X are well reproduced" (Sec. V; Sec. III D)

**Internal evidence.** ED softening 0 → 12.5%: (0.25,0.25) 204 meV (57%), (0.25,0) 86 meV, X 46 meV (11%). Measured at x = 0.10: about 100–110, 35–45 and 0 ± 15 meV. The doped X spectrum is broad and double-peaked on the 16q0 cluster (Fig. 17b) and cluster maxima span about 0.27–0.41 eV (Fig. 18d).

**Literature.** Ref. 17 found zone-boundary paramagnons insensitive to hole doping in a related model [C-002].

**Alternatives.** Cluster-size and twist effects may set the X value.

**Standard practice.** Finite-size stability shown for the peak position used (P-27).

**Strongest reading.** A much larger softening at (0.25,0.25) than at X comes out without retuning parameters.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a,b, Fig. 17b, Fig. 18
- **Would settle it:** Larger clusters or DQMC for the same parameters, with peak positions and spread.
- **Summary:** Anisotropy is reproduced, but the softening is about twice the measured one and X softens by about 45 meV in the calculation.

### D-03: Softening overestimated in simulations

**Check.** ED softening exceeds the measured softening at (0.25,0.25), (0.25,0) and X (values in D-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a,b
- **Summary:** Agrees with the values in Fig. 6.

### D-04: Linear spin-wave overestimate

**Claim (verbatim).** "the strong-coupling limit of this model in linear spin-wave theory already shows a slight overestimation of the magnon dispersion at zero doping, in particular at q = (0.25, 0.25), see Fig. 6" (Sec. IV A)

**Internal evidence.** Fig. 6 shows data, a Heisenberg fit to the undoped data and ED points. No curve computed from t, t′, t′′, U is shown.

**Literature.** Not checked.

**Alternatives.** The sentence may mean the dashed fit, which lies above the data at (0.25,0.25) but is not the model's strong-coupling limit.

**Standard practice.** A cited calculation should be shown.

**Strongest reading.** The ED itself overestimates the undoped energies.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Would settle it:** Plot the linear spin-wave curve from the model parameters.
- **Summary:** Fig. 6 shows no spin-wave calculation from the model's parameters; the dashed line is a fit to data.

### D-05: Larger clusters would not change much

**Claim (verbatim).** "we do not expect major changes of the DSSF for larger clusters." (Sec. III D)

**Internal evidence.** Fig. 18b: (0.25,0.25) doped maxima about 0.11–0.19 eV; Fig. 18d: X about 0.27–0.41 eV.

**Literature.** The cited study [46] finds short-range correlations in a strong-coupling regime, but at finite temperature and U up to 8t, and itself reports substantial finite-size effects on small lattices [C-014]. It does not bound the error in zero-temperature peak positions.

**Alternatives.** Stripe tendencies at 1/8 doping, which the paper mentions, may be size dependent.

**Standard practice.** Size dependence shown (P-27).

**Strongest reading.** Qualitative broadening and nodal softening appear on every 16-site cluster shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 18b,d; C-014
- **Would settle it:** A calculation on larger systems.
- **Summary:** Only 16-site clusters are computed, and their doped peak positions differ by 0.1 eV or more.

### D-06: Transferability across clusters

**Claim (verbatim).** "For nearly all clusters, we observe a very good transferability for the different dopings and momentum transfer vectors." (App. E 5)

**Internal evidence.** Undoped curves nearly coincide in position (except 16h6 at X); doped maxima differ, as in D-05. Undoped heights differ by up to nearly a factor of two at X and (0.25,0).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Quantify the spread.

**Strongest reading.** Overall shapes are similar across clusters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 18
- **Would settle it:** Quote the spread in peak position.
- **Summary:** Good for undoped cases apart from one cluster; doped peak positions scatter by up to 0.14 eV.

### D-07: Effect of t′′ at (0.25,0.25)

**Claim (verbatim).** "with doping, the softening of the paramagnon peak is significantly reduced (going from ∼ 0.2 eV to ∼ 0.1 eV) at q = (0.25, 0.25)" (App. E 4; Sec. V)

**Internal evidence.** Fig. 17a: undoped peak 0.36 eV; doped 0.17 eV with t′′, about 0.23 eV without. Softening 0.19 → 0.13 eV. The doped peaks are broad and only the 16q0 cluster is shown.

**Literature.** Not applicable.

**Alternatives.** The cluster-to-cluster spread (Fig. 18b) is comparable to the effect.

**Standard practice.** Cluster-averaged comparison (P-27).

**Strongest reading.** On the 16q0 cluster t′′ increases the softening by about 0.06 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 17a
- **Would settle it:** The same comparison averaged over all clusters.
- **Summary:** Fig. 17a gives about 0.19 to 0.13 eV on one cluster.

### D-08: t′′ leaves the X peak position unaffected

**Claim (verbatim).** "while the peak position is unaffected at q = (0.5, 0.0)." (App. E 4; Fig. 17 caption)

**Internal evidence.** Fig. 17b, doped: with t′′ maxima at 0.40 (0.197) and 0.17 eV (0.167); without t′′ at 0.14 (0.205) and 0.40 eV (0.195). The global maximum, which is the paper's ω_max, switches peak.

**Literature.** Not applicable.

**Alternatives.** The two maxima are nearly equal, so the maximum is an unstable descriptor of this spectrum.

**Standard practice.** Quote positions of both features.

**Strongest reading.** The 0.40 eV feature does not move; the spectrum is double-peaked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 17b
- **Would settle it:** Cluster-averaged spectra without t′′ at X.
- **Summary:** The 0.40 eV feature does not move, but without t′′ the highest maximum at X is the lower one, near 0.14 eV.

### D-09: t′′ explains the difference from earlier work

**Claim (verbatim).** "This also explains the difference between our findings and previous works on the t−t′−U Hubbard model, where the paramagnon softening was much smaller" (Sec. IV A)

**Internal evidence.** Without t′′ the softening on 16q0 is still about 0.13 eV (D-07).

**Literature.** Ref. 17 uses U = 8t, t′ = −0.3t and reports that zone-boundary paramagnons 'show relatively little change with hole doping' [C-002]; the paper uses U ≈ 10t, t′ ≈ −0.16t.

**Alternatives.** Differences in U/t, t′, temperature (DQMC against zero-temperature ED), cluster and peak definition.

**Standard practice.** Change one ingredient at a time up to the earlier parameter set.

**Strongest reading.** t′′ is one contributor on this cluster.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 17a; C-002
- **Would settle it:** Run the paper's code with the Ref. 17 parameters.
- **Summary:** Removing t′′ leaves most of the softening, and Ref. 17 differs in U, t′, method and temperature too.

### D-10: Three-site terms are less important here

**Claim (verbatim).** "As a consequence, the overall effect of the three-site terms [17] on the reduction of the hole-delocalization energy is therefore less important" (Sec. V; Sec. IV A)

**Internal evidence.** Only the Hubbard model with and without t′′ is computed. Three-site terms are not an adjustable part of it, and no kinetic-energy decomposition is shown. t′ is never varied.

**Literature.** Ref. 17 discusses three-site terms in a t–J type analysis [C-002]; it does not test the t′, t′′ argument.

**Alternatives.** t′′ may act through band structure and Fermi-surface shape.

**Standard practice.** Compare models with and without the term, or decompose the energy.

**Strongest reading.** t′′ changes the computed nodal softening on one cluster.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV A, Fig. 17
- **Would settle it:** t–t′–t′′–J calculations with three-site terms switched on and off.
- **Summary:** No calculation isolates three-site terms or hole-delocalization energy; the mechanism is a verbal argument.

### D-11: Enhanced broadening reproduced

**Check.** Fig. 7: doped ED curves are far broader than undoped ones, as in experiment. This is qualitative; an artificial 0.1 eV Lorentzian is included.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** The doped computed spectra are clearly broader than the undoped ones.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
