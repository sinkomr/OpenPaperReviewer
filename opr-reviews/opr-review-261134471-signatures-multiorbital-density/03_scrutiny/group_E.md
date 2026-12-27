# Group E: Energy scales of the Raman peaks

Re-read: Abstract, Sec. III pp. 6–7, Sec. IV, Fig. 2, Fig. 3 (500 dpi; scale lines located by pixel scan against the 0.1/0.2/0.3 grid lines, about 176 px per 0.1 tz⊥).

Measured scale-line positions (tz⊥): Fig. 3(a) (Mz2+Mx2)/2 = 0.074, 0.078, 0.081, 0.086, 0.090 for ΔCO/U = 0–6%; Fig. 3(e) sqrt(Mz2^2+Mx2^2) = 0.108, 0.113, 0.119, 0.125, 0.131. Fig. 3(b) = 0.090, 0.104, 0.112, 0.116 and Fig. 3(f) = 0.131, 0.151, 0.162, 0.169 for P = 0–1.4 GPa. The ratio of the two lines is 0.686–0.689 in every case measured (lines in Fig. 3(c,g) were not measured). With r = (1+x)/(2·sqrt(1+x²)), x = Mx2/Mz2, this means x ≈ 0.6 throughout the model calculations. The ratio of the computed peaks is about 0.62 (Fig. 3(d)), which inverts to x ≈ 0.3.

### E-01: B2g peak at (Mz2+Mx2)/2, from weakly hybridized bands

**Claim (verbatim).** "the B2g response exhibits a peak at the energy scale (Mz2+Mx2)/2, associated with SDW gap openings in weakly hybridized bands." (Abstract; Sec. III; Sec. IV)

**Internal evidence.** In Fig. 3(b,c) the B2g peak lies close to the line (e.g. 0 GPa: peak about 0.088–0.09, line 0.090). In Fig. 3(a), however, the line moves from 0.074 to 0.090 tz⊥ (+22%) as ΔCO/U goes 0 → 6% while the peak stays at about 0.083: the peak sits above the line at 0% and below it at 6%. Because x = Mx2/Mz2 stays near 0.6 in every calculation whose lines were measured (Fig. 3(a,b,e,f)), any combination proportional to Mz2 (e.g. 0.8·Mz2, or 1.33·Mx2) would track the peaks equally well; the calculations do not discriminate (Mz2+Mx2)/2 from other combinations. No derivation is offered, and the Mz2, Mx2 values are not tabulated. The attribution to "weakly hybridized bands" rests on Fig. 2(a) arrows and the vertex maps (C-05); no momentum- or band-resolved decomposition of the B2g intensity is shown. Whether a particle–hole peak across a gap of order M should sit at M- or 2M-type energies is not discussed (P-21); with Eq. (5) the splitting at a simple crossing is 2|M|.

**Literature.** The standard result for density-wave and superconducting gaps is a Raman threshold or peak at 2Δ for the relevant region [C-006]; the paper's scales carry no factor 2, which is consistent only if M here denotes the full splitting, which is not stated.

**Alternatives.** The peak could be set by a single crossing whose gap is a weighted average of Mz2 and Mx2, or by van Hove structure of the folded bands; nothing shown excludes these.

**Standard practice.** Varying x = Mx2/Mz2 independently (e.g. via JH or U) and showing that the peak follows the stated formula and not others (P-6, P-14); band-resolved Raman weight.

**Strongest reading.** In the model at the shown parameters, the B2g peak lies within about ±10% of (Mz2+Mx2)/2 and scales with the SDW order parameters; the specific combination and the band attribution are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 3(a–c), Fig. 2(a,c); C-006
- **Would settle it:** peak positions for calculations in which Mx2/Mz2 is varied over a wide range (e.g. 0.1–1), with Mz2, Mx2 tabulated.

### E-02: B1g dominant peak at sqrt(Mz2^2 + Mx2^2)

**Claim (verbatim).** "the dominant peak in the B1g channel emerges at the multiorbital energy scale (Mz2^2 + Mx2^2)^1/2, reflecting the strongly hybridized character of the relevant electronic states." (Abstract; Sec. III; Sec. IV)

**Internal evidence.** The B1g main peak lies close to the line in Fig. 3(e,f) (e.g. 0 GPa: peak about 0.13, line 0.131; 1.4 GPa: peak about 0.17, line 0.169). In Fig. 3(e) the lines move +22% across ΔCO while the peak moves about +11%. As for E-01, x is near 0.6 throughout, so sqrt(Mz2^2+Mx2^2) ≈ 1.17·Mz2 cannot be told apart from other combinations; the gap scale itself is asserted (C-03). The ωB1g arrow in Fig. 2(b) sits at a different crossing from the gaps labelled with this scale.

**Literature.** As E-01 [C-006].

**Alternatives.** As E-01.

**Standard practice.** As E-01.

**Strongest reading.** In the model the dominant B1g peak lies close to sqrt(Mz2^2+Mx2^2) at the shown parameters and arises where the B1g vertex weights strongly mixed-orbital Γ–M states; the specific functional form is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 3(e–g), Fig. 2(b,d)
- **Would settle it:** as for E-01.

### E-03: Independently determined scales track the peaks

**Claim (verbatim).** "Remarkably, these independently determined combinations of the orbital-dependent SDW order parameters track the characteristic spectral features in the corresponding symmetry channels." (Sec. III, p. 6)

**Internal evidence.** Tracking is good across pressure (Fig. 3(b,f)) and temperature (Fig. 3(c,g)), where both lines and peaks move with the order parameters; it fails across ΔCO in B2g (line +22%, peak about constant, Fig. 3(a)) and is partial in B1g (line +22%, peak +11%, Fig. 3(e)). Tracking across pressure and temperature is expected for any quantity proportional to the order parameters.

**Strongest reading.** Peaks and scale lines move together with pressure and temperature; across ΔCO they do not.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b,c,e,f,g)
- **Would settle it:** a plot of peak position against each scale over all computed parameter sets.

### E-04: Peaks not identifiable with a single SDW gap

**Claim (verbatim).** "Raman peak positions in the SDW state cannot generally be identified with a single SDW gap" (Abstract)

**Internal evidence.** The claim is an existence statement: one model in which the peaks are not at a single order parameter suffices. In the calculations the B2g and B1g peaks sit near 0.8·Mz2 and 1.17·Mz2 (from x ≈ 0.6), i.e. at neither Mz2 nor Mx2, and the two channels peak at different energies for one SDW state. This holds even though the specific formulas are not established (E-01, E-02).

**Alternatives.** If "single SDW gap" means a single band gap at one crossing (rather than a single order parameter), the model does not exclude it; the claim is read here, as the abstract's context suggests, as a single order parameter.

**Strongest reading.** As written, as a model counter-example.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 2

### E-05: Line shapes from dispersive vs flat bands

**Claim (verbatim).** "The dominant B2g response is associated with transitions between relatively dispersive bands ... giving rise to a comparatively sharp spectral feature. In contrast, the higher-energy B1g response receives substantial contributions from transitions involving a flatter band" (Sec. III, p. 7)

**Internal evidence.** No band- or momentum-resolved decomposition of the Raman intensity is shown; the flat band is not identified in Fig. 2. In the calculated spectra the B1g main peak is itself fairly sharp (Fig. 3(e,f)), and it sharpens with pressure (D-04).

**Strongest reading.** The computed B2g peak is sharp with a high-energy tail; the attribution of line shapes to particular bands is asserted.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 7, Fig. 3
- **Would settle it:** the Raman intensity resolved by band pair and momentum.

### E-06: Channel difference not an overall coupling enhancement

**Claim (verbatim).** "This indicates that the difference between the two channels is not simply an overall enhancement of the Raman coupling, but is closely connected to the additional electronic transitions involving strongly hybridized multiorbital states." (Sec. III, p. 7)

**Internal evidence.** The premise, that the B1g shoulder "has an intensity comparable to the corresponding B2g response", is approximate: shoulder about 0.14–0.16 eV^-1 vs B2g peak about 0.08–0.10 (factor about 1.6). The different spectral shapes (extra high-energy peak in B1g) do show more than a uniform scaling.

**Strongest reading.** B1g contains an additional higher-energy peak absent in B2g, so the difference is not a uniform scale factor; the link to strongly hybridized states depends on E-02.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 3(a,e)
- **Would settle it:** the Raman intensity resolved by band pair (as E-05).

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02 (F-03, F-08, F-10, F-11, G-01, G-02, G-03)
- Registry changes made in this phase: none
