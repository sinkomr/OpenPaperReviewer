# Group C: Crystallography (GI-XRD)

Re-read: §2 (XRD), §3.2 (pp. 6–7), §4; Fig. 2 viewed at 300 and 600 dpi. Values read from Fig. 2(b) at 900 °C: 111 ≈ 4.2385, 200 ≈ 4.2418, 220 ≈ 4.2433 Å. Fig. 2(c): 111 FWHM 1.42° (as-deposited) then 1.03–1.13°; 200: 1.62, 1.59, 1.39, 1.42, 1.43, 1.39, 1.36°; 220: 2.05, 2.00, 1.83, 1.82, 1.68, 1.81, 1.62°.

### C-01: All peaks rocksalt TiN, no secondary phases

**Claim (verbatim).** "All diffraction peaks are indexed to rocksalt TiN, and no secondary crystalline phases are observed, indicating that no detectable crystalline titanium oxide or silicide forms upon annealing at temperatures up to 900 °C." (§3.2, p. 6)

**Internal evidence.** In Fig. 2(a) the 400 °C pattern has a narrow, unlabelled peak at 2θ ≈ 39.5–40°, clearly separate from TiN 111 (≈36.5°) and 200 (≈42.4°), and a weaker feature near the same angle appears in the 500 °C pattern. It is not indexed or discussed. No reference card is named (P-31), and no detection limit for secondary phases is stated (P-32); a 60 nm film in GI geometry with broad peaks (1–2° FWHM) would hide a few-percent minority phase or an amorphous oxide (the paper concedes the latter on p. 8).

**Literature.** Not needed for the observation.

**Alternatives.** The extra peak could be a substrate or sample-stage artefact (a sharp peak from a single-crystal Si wafer at a chance orientation, or a holder reflection), or a minority crystalline phase at 400–500 °C that disappears at higher temperatures. Nothing in the paper decides between these.

**Standard practice.** Index every observed peak against a named reference and state the sensitivity (P-31, P-32).

**Strongest reading.** For 600–900 °C, all visible peaks are rocksalt TiN; at 400 and 500 °C there is an unassigned peak; minority or amorphous phases below a few percent are not excluded.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), 400 °C and 500 °C traces near 2θ ≈ 39.5–40°
- **Would settle it:** a repeat GI-XRD scan of the 400 °C sample and of a bare annealed Si piece, with the peak indexed or shown to be an artefact.

### C-02: Reduced broadening and smaller lattice parameter with annealing

**Claim (verbatim).** "Grazing-incidence X-ray diffraction reveals reduced peak broadening, a smaller lattice parameter … with increasing annealing temperature." (abstract)

**Internal evidence.** Fig. 2(b): all three apparent lattice parameters fall from 4.266–4.277 Å to 4.238–4.243 Å, mostly monotonically. Fig. 2(c): all three FWHMs are smaller after annealing, though the 111 width drops entirely between as-deposited and 400 °C and then fluctuates (1.03–1.13°), and the paper says "some non-monotonic variations are observed". Instrumental broadening is not removed and the angle scale is not calibrated against a standard (P-34, P-35), but the comparisons are relative within one geometry.

**Literature.** Not needed for the trend.

**Alternatives.** Specimen height displacement differing between pieces shifts peak positions by amounts comparable to the 0.01 Å changes; the systematic, three-reflection trend makes random displacement an unlikely explanation for the whole change, though it could affect individual points.

**Standard practice.** An internal standard or displacement correction would make absolute values reliable (P-34); optional for the trend.

**Strongest reading.** As written, with "with increasing annealing temperature" holding for the series as a whole rather than at each step.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: Lattice parameter values

**Claim (verbatim).** "decrease from 4.277, 4.269, and 4.266 Å in the as-deposited film to 4.231, 4.239, and 4.239 Å after annealing at 900 ◦C" (§3.2, p. 6)

**Internal evidence.** The as-deposited values match Fig. 2(b). The 900 °C values do not: the figure shows ≈4.2385 Å (111), ≈4.2418 Å (200) and ≈4.2433 Å (220). No point in Fig. 2(b) lies near 4.231 Å; the axis tick at 4.23 Å is below all data. The figure's 900 °C values, unlike the text's, are all at or slightly above the 4.240 Å reference except 111. No uncertainties are given (P-3).

**Literature.** Not needed.

**Alternatives.** The text values could come from a different fit than the plotted one; nothing says so.

**Standard practice.** One value per quantity (P-16).

**Strongest reading.** Lattice parameters fall from 4.266–4.277 Å to ≈4.238–4.243 Å.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** a table of fitted peak positions with uncertainties.

### C-04: Reference 4.240 Å and 0.9% expansion

**Claim (verbatim).** "approaching the reported the reported relaxed lattice parameter of stoichiometric TiN (4.240 Å) [25, 26]. The as-deposited film therefore exhibits an apparent lattice expansion of up to approximately 0.9% relative to this reference value." (§3.2, p. 6)

**Internal evidence.** 4.277/4.240 = 1.0087, so ≈0.9% is correct arithmetic. The comparison is between an uncalibrated GI-XRD position (no standard, no displacement or refraction correction stated, P-34) and an absolute reference value; an offset of ≈0.05° in 2θ changes a by ≈0.005 Å. The paper calls it "apparent", which is appropriate. Text has a duplicated "the reported".

**Literature.** Shin et al. give 4.240 Å for TiN1.00 [C-003]; [26] is a Nb-ternary paper whose abstract does not mention lattice parameters [C-004]. Shin et al. also show N vacancies decrease a0, while the measured N/Ti here is ≈0.82 throughout (Fig. 3(e)).

**Alternatives.** The as-deposited expansion could be compressive in-plane stress from the RF-biased plasma step (in GI geometry each reflection probes a different tilt, so stress gives reflection-dependent d-spacings), relaxed by annealing (P-41); the paper lists "residual strain" among its explanations but does not test it.

**Standard practice.** Calibrate with a standard; separate stress with a sin²ψ measurement (P-34, P-41).

**Strongest reading.** As written, as an "apparent" expansion relative to [25]'s value.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Spread between reflections narrows

**Check.** Fig. 2(b): spread ≈0.011 Å as-deposited, ≈0.005 Å at 900 °C. Consistent with the text.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: Narrowing attributed to crystallite growth, microstrain relaxation and defect reduction

**Claim (verbatim).** "This narrowing is attributed to a combination of crystallite growth, microstrain relaxation, and the reduction of structural defects [28, 29]." (§3.2, p. 6)

**Internal evidence.** Peak narrowing (C-02) is shown. No crystallite size or strain value is extracted; instrumental broadening is not removed (P-35); the paper later says the three-reflection analysis "cannot uniquely separate crystallite-size, strain, and planar-defect contributions" (§4).

**Literature.** [28] and [29] (records only) are the standard sources for the broadening mechanisms.

**Alternatives.** These three are essentially all the sources of physical broadening; the statement excludes nothing, and the relative weight is untested.

**Standard practice.** Instrument-corrected size-strain separation with more reflections or a profile analysis (P-35).

**Strongest reading.** Narrower peaks indicate larger coherently diffracting domains and/or less microstrain or fewer defects; which dominates is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); §4
- **Would settle it:** an instrument-corrected Williamson–Hall or Warren–Averbach analysis with higher-order reflections.

### C-07: Excess (200) broadening at ≤400 °C disappears at ≥500 °C

**Claim (verbatim).** "The as-deposited and 400 ◦C films exhibit strongly reflection-dependent broadening, most notably an excess broadening of the (200) reflection. … Upon annealing at 500 ◦C and above, this excess broadening disappears and the data follow an approximately linear trend" (§3.2, p. 7)

**Internal evidence.** The Williamson–Hall plot is Fig. S5, not supplied. Fig. 2(c) shows part of the signature: the 200 FWHM drops from 1.59° to 1.39° between 400 and 500 °C while 111 stays near 1.1°; the 220 width also drops (2.00 → 1.83°). Whether the W–H points become "approximately linear" cannot be checked.

**Literature.** Not needed for the observation.

**Alternatives.** A single-sample jump between 400 and 500 °C of 0.2° could include fit scatter; 220 fluctuates by ±0.1° between neighbouring temperatures, which gives a scale for that scatter.

**Standard practice.** Show the W–H plot with uncertainties (P-35, P-47).

**Strongest reading.** The 200 width drops between 400 and 500 °C by more than the 111 width; the W–H linearity is not visible here.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); Fig. S5 not supplied
- **Would settle it:** Fig. S5 with fitted widths and uncertainties.

### C-08: Stiffness argument points to stacking faults

**Claim (verbatim).** "Because TiN is elastically stiffest along ⟨100⟩, anisotropic strain broadening alone would be expected to make the (200) reflection narrower rather than broader. The excess (200) broadening is therefore more consistent with stacking faults" (§3.2, p. 7)

**Internal evidence.** The argument is qualitative and hedged ("more consistent with"). It depends on C-07, partly in missing Fig. S5.

**Literature.** That TiN is stiffest along ⟨100⟩ (Zener anisotropy below 1) and that fcc stacking faults broaden 200 more than 111 are standard results the reviewer recalls; no source for either was opened in this run, and the paper cites none for them, so this check is unverified.

**Alternatives.** The paper itself notes that in GI geometry each reflection samples a different grain population; anisotropic grain shape (columnar grains) or different size distributions in the differently oriented populations can also make one reflection broader. Nothing in the paper excludes these.

**Standard practice.** Stacking-fault probabilities need peak shifts and asymmetries of several reflection pairs, or TEM (P-8, P-35).

**Strongest reading.** Elastic anisotropy alone does not explain the excess 200 broadening; stacking faults are one candidate, alongside orientation-dependent size effects.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** C-07
- **Basis:** paper: §3.2 p. 6 (sampling of different grains)
- **Would settle it:** TEM of as-deposited and 500 °C films showing planar-defect densities.

### C-09: (111) shows the most pronounced narrowing and gains relative intensity

**Check.** Fig. 2(c): 111 narrows by ≈25% (1.42 → ≈1.07°), 200 by ≈16%, 220 by ≈21%; Fig. 2(a) shows 111 weak relative to 200 as-deposited and comparable after annealing. Both changes happen mainly between as-deposited and 400 °C. Supported as an observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-10: Stronger (111) preferred orientation (abstract)

**Claim (verbatim).** "Grazing-incidence X-ray diffraction reveals … a stronger (111) preferred orientation with increasing annealing temperature." (abstract)

**Internal evidence.** The body says the intensity change "may reflect an increased fraction of grains whose {111} planes are inclined by approximately 17°", and "Confirming a (111) preferred orientation would require additional symmetric θ–2θ scans or pole-figure measurements" (p. 7); the Conclusion says it "suggests texture evolution". So the abstract states as revealed what the body says is unconfirmed. In GI geometry the 111 reflection probes grains tilted by ≈17° (θ111 − 1° ≈ 17.4°, reviewer check), so even a higher 111 intensity there is not a (111) out-of-plane texture. The intensity change occurs mainly between as-deposited and 400 °C, not progressively "with increasing annealing temperature" (Fig. 2(a)).

**Literature.** Not needed.

**Alternatives.** Changes in grain statistics or in the fraction of crystalline vs amorphous material also change relative GI intensities (P-33).

**Standard practice.** Texture needs symmetric scans, rocking curves or pole figures (P-33, P-36), as the paper itself says.

**Strongest reading.** The relative 111 intensity in GI-XRD increases after annealing, which may indicate texture change in tilted grains.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-09
- **Basis:** paper: §3.2 p. 7; §4 p. 9
- **Would settle it:** pole figures or symmetric θ–2θ scans of the as-deposited and 900 °C films.

### C-11: Structural change coincides with the Tc increase and narrowing near 500 °C

**Claim (verbatim).** "the evolution of the apparent lattice parameters, peak broadening, and crystallographic texture, particularly the disappearance of the possible stacking-fault signature near 500 ◦C, coincides with the increase in superconducting transition temperature and the narrowing of the transition width" (§3.2, p. 7)

**Internal evidence.** Tc rises by 0.12 K between 400 and 500 °C (Fig. 1(b)), the step that coincides with the 200 width change. But ΔT changes little in that interval (≈33 → 31 mK) and most between 500 and 600 °C (≈31 → 25 mK), and between 800 and 900 °C (≈21 → 17 mK). The texture change occurs mainly before 400 °C. Each point is one sample with no uncertainty (P-20, P-21).

**Literature.** Not needed.

**Alternatives.** Co-occurrence over a 100 °C window in single samples is also expected for any thermally activated process; O/Ti also falls in the same window (0.305 → 0.283).

**Standard practice.** Finer temperature steps and repeat samples.

**Strongest reading.** The 400 → 500 °C step in Tc coincides with the drop in 200 width; the narrowing of the transition does not coincide with it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Fig. 2(a,c), Fig. 3(e)
- **Would settle it:** repeat samples at 400, 450, 500 and 550 °C with Tc, ΔT and XRD uncertainties.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-07 (E-01, E-03, E-08)
- Registry changes made in this phase: none
