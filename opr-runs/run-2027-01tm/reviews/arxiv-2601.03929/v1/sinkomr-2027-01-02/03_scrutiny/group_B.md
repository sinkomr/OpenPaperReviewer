# Phase 3: Group B, Spectroscopy

### B-01: Stated energy resolution

**Claim (verbatim).** "a superconducting Nb tip is employed in order to characterize the LDOS of the prepared samples with enhanced energy resolution (smaller than 100 µeV [39], see Methods section)." (Sec. 2.3; Methods 4.2)

**Internal evidence.** Methods give Vmod = 80 µV r.m.s., an amplitude A = 113 µV (226 µV peak to peak). A lock-in derivative is the true derivative averaged over a semicircular window of half-width A, with full width at half maximum √3·A = 196 µV (reviewer's calculation). That alone exceeds 100 µeV, before temperature (0.3 K) and tip broadening. For two peaks about 260 µeV apart the transmitted contrast is 2J1(kA)/(kA) ≈ 0.32; for 200 µeV apart ≈ 0.06. The deconvolution of Eqs. (4)–(8) has no modulation term, so it does not undo this. The coherence peaks of the bare-Nb curves in Fig. 4 are about 0.2–0.3 meV wide at half height (reading from the figure), which fits the stated modulation rather than a much smaller one.

**Literature.** Ref. [39] reports an instrument resolution of about 100 µeV [C-004] (abstract read); it does not set the resolution at this modulation.

**Alternatives.** The 80 µV may be a misprint, or differ from the value used for Figs. 4 and 5. Nothing in the paper says so.

**Standard practice.** The resolution quoted for a measurement should include its own modulation (P-21).

**Strongest reading.** The instrument can reach about 100 µeV with small modulation; with the stated settings the resolution is nearer 0.2 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods 4.2, Vmod (r.m.s.) of 80 µV; C-004
- **Would settle it:** The modulation actually used for each data set, and the bare-Nb coherence-peak width.
- **Summary:** The stated 80 µV r.m.s. modulation alone broadens by about 0.2 meV, above the quoted resolution.

### B-02: Deconvolution retrieves the LDOS

**Claim (verbatim).** "to retrieve the actual LDOS of the sample, we perform a well-established numerical deconvolution of the measured dI/dV spectra." (Methods 4.3)

**Internal evidence.** The procedure multiplies by an approximate matrix inverse, written [ρS] ∼ A⁻¹[dI/dV]; no regularization, conditioning, noise test or uncertainty in Δtip is given. The control in the same figure fails at the energy that matters: the deconvolved bare-Nb curve, which should be zero inside the gap, sits at about −0.025 arb. u. (a negative density of states) and has a bump of about 0.03 arb. u. centred at E = 0, about ±0.2 meV wide. The dip on the islands is about 0.04–0.08 arb. u. deep (Fig. 4d). The modulation is not in the kernel (B-01).

**Literature.** Deconvolution of SIS spectra is used elsewhere, including on Mn chains on Nb(110) [C-010]; that does not validate these settings.

**Alternatives.** Structure within ±0.2 meV could partly come from the inversion, an error in Δtip or the omitted modulation. The island feature is a dip where the substrate artefact is a bump, so the artefact does not simply create it, but it shows the scale of the error there.

**Standard practice.** A forward fit or a regularized inversion, tested on clean Nb and with Δtip and Γ varied, would be expected (P-9, P-22).

**Strongest reading.** The deconvolution recovers the broad in-gap structure; features narrower than about 0.3 meV near EF are not validated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d–f; paper: Methods 4.3
- **Would settle it:** Deconvolution repeated with regularization and varied Δtip, Γ and modulation term, showing a flat substrate gap and the surviving dip.
- **Summary:** The substrate control shows negative values and a zero-energy bump on the scale of the claimed feature.

### B-03: Hard gap on bare Nb

**Claim (verbatim).** "The brown curve is the LDOS at the bare Nb(110) surface, showing the expected hard superconducting gap with coherence peaks at ±∆Nb = ±1.5 meV." (Sec. 2.3, Fig. 4)

**Internal evidence.** The raw spectra (Fig. 4b,c) are flat at zero inside |eV| < Δtip and the coherence peaks are at ±1.5 meV. The deconvolved brown curve is not a hard gap: it is slightly negative and has a bump at zero (the consequence for B-02 is judged there).

**Literature.** A hard gap for Nb is established.

**Alternatives.** The bump is most plausibly a processing artefact, since raw current is absent there.

**Standard practice.** The caption or text should say so. (P-16, P-22)

**Strongest reading.** The raw data show the expected Nb gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** A deconvolved substrate spectrum that is zero in the gap, or an explanation of the bump.
- **Summary:** Raw data show the gap, but the plotted deconvolved curve has a zero-energy bump the text does not mention.

### B-04: In-gap states at all energies

**Check.** Raw spectra on five islands show dI/dV structure between |eV| = Δtip and Δtip + ΔNb, and the deconvolved curves are finite throughout.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Summary:** Raw and processed spectra on five islands show a filled gap.

### B-05: Double peak at ±100 µeV

**Claim (verbatim).** "we consistently see a double-peak feature around the Fermi level, E = EF, with peak positions at about E = ±100 µeV" (Sec. 2.3; Abstract, Fig. 4d–f)

**Internal evidence.** In the deconvolved curves a narrow minimum near EF is present in all ten spectra and in the averages, and is a dark line along the whole island part of Fig. 5b. The "double peak" is the pair of broad shoulders beside it. Their positions vary: read from Fig. 4d–f they lie between about 0.1 and 0.3 meV, the guide lines and averages are near ±0.13–0.15 meV, and in some curves (for example islands 5 centre, 1 and 3 edge) one side is a shoulder or the maxima are at 0.2 meV or beyond. The minimum sits slightly above zero. No uncertainty is given. The raw spectra (Fig. 4b,c) show single peaks at ±Δtip with no resolved splitting, so the feature appears only after deconvolution.

**Literature.** None needed.

**Alternatives.** Processing artefact (B-02), modulation and tip-gap error, or a generic soft minimum of a broad Shiba band. The recurrence on five islands argues against noise, not against a systematic from processing or a common tip.

**Standard practice.** Raw-data signature or processing robustness, positions with uncertainty, and a second tip (P-8, P-9).

**Strongest reading.** Deconvolved spectra of five islands, one preparation and apparently one tip, show a shallow minimum near EF flanked by maxima at roughly ±0.15 meV (scatter 0.1–0.3 meV).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d–f; paper: Fig. 4b,c
- **Would settle it:** Spectra with a few µV modulation, or a normal-metal tip at lower temperature, showing the minimum without deconvolution.
- **Summary:** A shallow minimum near EF recurs in processed spectra; positions scatter beyond ±100 µeV and raw data do not resolve it.

### B-06: Feature strongest at edges

**Check.** In the averaged curves the edge shoulders and low-energy level exceed the centre ones, and the minimum-to-shoulder height is larger at the edge (about 0.05–0.08 against 0.04 arb. u.). All spectra are set-point normalized at 4 mV, and edge and centre sampling points are one per island; these are caveats.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Averaged and most individual spectra are higher near EF at the edge; set-point normalization is a caveat.

### B-07: Edge enhancement in maps

**Check.** The maps at ±(Δtip + 0) show bright rims, bright spots along the interior dislocation line and around holes. This is raw dI/dV of one island.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Summary:** Maps show the enhancement at edges and interior defects.

### B-08: Maps confirm the double peak

**Claim (verbatim).** "for biases V − |∆tip /e| ≈ ±100 µV, the dI/dV maps show a maximal LDOS at the edges, confirming the enhancement of the double-peak feature around the island’s edges" (Sec. 2.3, Fig. 5c)

**Internal evidence.** The maps at Δtip + 0.1 mV show edge enhancement. They are almost indistinguishable from those at Δtip + 0 mV, the two biases lie within one modulation window (B-01), and raw SIS dI/dV at these biases is not the LDOS.

**Literature.** None needed.

**Alternatives.** The same rim at both biases is what a featureless edge enhancement near EF would give, with or without a double peak.

**Standard practice.** Deconvolved maps at 0 and at the shoulder energy would separate the two. (P-21, P-23)

**Strongest reading.** Low-bias conductance is enhanced at the edges at both settings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; paper: Methods 4.2
- **Would settle it:** Deconvolved LDOS maps at E = 0 and E = ±0.15 meV.
- **Summary:** The maps show edge enhancement but cannot separate a double peak from a single low-energy enhancement.

### B-09: Waterfall shows edge enhancement

**Claim (verbatim).** "The obtained LDOS spatial evolution is consistent with the experimental observations for other Co islands reported in Fig. 4, showing a double-peak feature around EF that is enhanced near the edge of the Co island." (Sec. 2.3, Fig. 5b)

**Internal evidence.** Fig. 5b shows a dark line at EF across the island part. On the colour scale used, no clear strengthening of the flanking intensity towards the edge (near y = 6–7 nm) can be seen.

**Literature.** None needed.

**Alternatives.** The edge trend may be too weak for this colour scale.

**Standard practice.** Line spectra or a low-energy intensity profile against y. (P-16)

**Strongest reading.** The minimum at EF persists along the line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** Intensity at ±0.15 meV and 0 plotted against distance from the edge.
- **Summary:** The waterfall shows the minimum at EF, but edge enhancement of a double peak is not discernible.

### B-10: Bulk states at higher bias

**Check.** At these biases the rim is darker than the interior in the maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Summary:** Maps show interior-weighted intensity at higher bias.

### B-11: Confinement interference pattern

**Claim (verbatim).** "single, double, and triple maxima along the [110] direction are observed at ∆tip /e + 0.78 mV, ∆tip /e + 1.00 mV, and ∆tip /e + 1.18 mV, respectively." (Sec. 2.3, Fig. 5c)

**Internal evidence.** A single spot at +0.78 mV and two bands at +1.0 mV in the lower lobe are visible; a triple structure at +1.18 mV cannot be made out at the resolution of the figure. No line profile is shown.

**Literature.** None needed.

**Alternatives.** Noise or topography at the weakest intensity.

**Standard practice.** A line profile. (P-16)

**Strongest reading.** One and two maxima at the first two energies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Would settle it:** Line profiles along [1-10] through the lower lobe at the three biases.
- **Summary:** Single and double maxima are visible; the triple maximum is not discernible in the figure.

### B-12: Co adatoms show no YSR states

**Check.** Küster et al. report that no YSR state is detected for V and Co adatoms on Nb(110) [C-002] (preprint read).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The cited work reports no YSR state for Co adatoms.

## Group B summary

- Verdicts: 5 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: splits or merges, or none: none
