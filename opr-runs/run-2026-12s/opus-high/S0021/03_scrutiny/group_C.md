# Phase 3: Group C — Electrical conductivity and power factor

Passages re-read: Sec. 3 p. 8–10; Figs. 4 and 5 (values in `00_extraction.md`, σ read ±1 × 10³ S/m, PF ±0.5 μW cm⁻¹ K⁻²); Eq. (5).

### C-01: Films' σ below bulk

**Check.** Fig. 4: every film lies below the He et al. curve at every temperature (31–35 vs 69 × 10³ S/m at 300 K; 11–15 vs 17 × 10³ S/m at 600 K). The benchmark is a hole-doped crystal [C-001], which bears on the interpretation (C-02), not on this observation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** In Fig. 4 all four films have lower σ than the plotted crystal at every temperature.

### C-02: Lower σ due to far lower mobility

**Claim (verbatim).** "The confined grain size and high density of lattice defects in the films cause strong carrier scattering. This results in carrier mobility that is far lower than that of the bulk material, thereby significantly reducing electrical conductivity[30]." (Sec. 3, p. 8–9)

**Internal evidence.** No mobility or carrier concentration is measured, and no grain size or defect density is given. The paper's own S and σ point the other way under the simplest model. With a single parabolic band, nondegenerate statistics and the same m* and scattering exponent for film and crystal (derivation in `group_B.md`), Fig. 3 and Fig. 4 at 300 K give p_crystal/p_film = exp[(318 − 210)/86.17] ≈ 3.5 for the 616 nm film, and μ_film/μ_crystal = (33.5/69) × 3.5 ≈ 1.7. For the 82 nm film, p_crystal/p_film = exp(56/86.17) ≈ 1.9 and μ_film/μ_crystal ≈ (33/69) × 1.9 ≈ 0.92. So on this reading the films' lower σ is due to a lower hole concentration, and their mobility is similar to or higher than the crystal's, not "far lower". The reading fails if the films' m* or scattering mechanism differs from the crystal's, or if filtering raises S at fixed p (B-03); the paper gives no data to decide.

**Literature.** [30] (Se-doped SnS nanostructures, record title) was not opened. The benchmark is a hole-doped crystal [C-001], so a higher p in the crystal is expected.

**Alternatives.** Lower carrier concentration in the films than in the doped crystal, which the S data support.

**Standard practice.** Hall p and μ (P-27).

**Strongest reading.** The films have lower σ than the doped crystal; whether this comes from lower mobility or lower carrier concentration is not measured, and the S data favour the latter under ordinary assumptions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3–4; p. 8–9; C-001
- **Would settle it:** Hall mobility and carrier concentration of each film and of the benchmark.
- **Summary:** Mobility is not measured, and the paper's own S and σ imply, under the same band model, a lower carrier concentration and similar or higher mobility than the crystal.

### C-03: σ falls with T because of phonon scattering

**Check.** Fig. 4: σ falls monotonically with T for every film and for the crystal (e.g. 616 nm from 33.5 to 12 × 10³ S/m). Phonon-limited mobility in a doped semiconductor with roughly constant carrier concentration is the textbook cause, and the crystal behaves the same way. μ(T) is not measured, so the cause is inferred rather than shown, but no ordinary alternative fits better. The term "metal-like" (p. 9) describes the sign of dσ/dT only; S of 266–406 μV/K shows the films are nondegenerate. The citation [45] is to a high-throughput study of "cold metals" (record title) and its article number is misprinted (47 for 78).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** σ falls with T in every film as in the crystal, which is the ordinary signature of phonon-limited mobility.

### C-04: 616 nm σ from 34.2 to 11.8 × 10³ S/m

**Check.** Fig. 4 reads 33.5 ± 1 at 300 K and 12 ± 1 × 10³ S/m at 600 K for the 616 nm film, consistent with the stated 34.2 and 11.8; the 199 nm film reads 11 ± 1 at 600 K against the stated 10.9. Ratios σ(300 K)/σ(600 K): 616 nm 2.9, 199 nm 2.8, 813 nm 2.7, 82 nm 2.2, so "most sensitive" holds narrowly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted σ values match Fig. 4 within the reading uncertainty.

### C-05: PF minima of 13.8 and 15.2 at 600 K

**Check.** Fig. 5 reads 13.8 (82 nm) and 15.3 (199 nm) μW cm⁻¹ K⁻² at 600 K. Recomputed from Figs. 3–4: 82 nm, (303 μV/K)² × 15 × 10³ S/m = 1.38 × 10⁻³ W m⁻¹ K⁻² = 13.8 μW cm⁻¹ K⁻²; 199 nm, (373)² × 11 × 10³ = 15.3 μW cm⁻¹ K⁻² (my calculation). The plotted PF is consistent with the plotted S and σ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted PF values match Fig. 5 and S²σ recomputed from Figs. 3–4.

### C-06: "800 nm" film PF of 29.8 near 500 K

**Claim (verbatim).** "Notably, although the 800 nm film generally shows a declining trend, it maintains excellent performance near 500 K, with a PF value as high as 29.8 μW·cm-1·K-2." (Sec. 3, p. 10)

**Internal evidence.** Fig. 5 shows the 813 nm film at 29.8 ± 0.5 μW cm⁻¹ K⁻² at 500 K, so the value is right for that film. No 800 nm film exists in the sample list; the label also appears for the 813 nm curve on p. 8. The 616 nm film has nearly the same PF at 500 K (29.4).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-16: one name per sample.

**Strongest reading.** The 813 nm film has PF ≈ 29.8 μW cm⁻¹ K⁻² at 500 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5; p. 8, p. 10
- **Would settle it:** Correcting the label to 813 nm.
- **Summary:** The value is right for the 813 nm film, which the text calls an 800 nm film.

### C-07: PF trend from competition of S and σ

**Check.** PF = S²σ (Eq. 2), so any change in PF is by definition the net of the changes in S² and σ. The described sequence (decrease, recovery near 500 K, decline) is visible in Fig. 5 for the 616 and 813 nm films; for the 82 nm film PF falls monotonically. The statement is true of the films it describes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The PF trend follows from PF = S²σ and the plotted S and σ, and the recovery near 500 K is visible for the two thick films.

### C-08: PF of 199, 616, 813 nm generally above bulk

**Claim (verbatim).** "Most critically, as shown in Figure 5, the PF values of the 199 nm, 616 nm, and 813 nm SnS films are generally higher than those of the bulk material in the 300—600 K range." (Sec. 3, p. 10)

**Internal evidence.** Fig. 5: the 616 and 813 nm films are above the He et al. curve at every temperature (34.6 and 34.5 vs 31 at 300 K; 19.9 and 21.0 vs 16 at 600 K). The 199 nm film is below it at 300 K (29.6 vs 31), 550 K (16.4 vs ~19) and 600 K (15.3 vs 16), and above it at 350–500 K. The 82 nm film is below the crystal at every temperature (not claimed).

**Literature.** Benchmark is a hole-doped crystal [C-001].

**Alternatives.** Not applicable to the observation.

**Standard practice.** No PF uncertainty is given (P-3), so 1–2 μW cm⁻¹ K⁻² differences cannot be judged (P-21).

**Strongest reading.** The 616 and 813 nm films have PF above the plotted crystal throughout; the 199 nm film only between 350 and 500 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Would settle it:** PF uncertainties, which would show whether the 199 nm film differs from the crystal at all.
- **Summary:** Holds for the 616 and 813 nm films; the 199 nm film is above the crystal only at 350–500 K.

### C-09: Band structure and filtering break the trade-off

**Claim (verbatim).** "This confirms that at the nanoscale, optimizing the band structure[49] and leveraging the energy filtering effect[50] can effectively break the trade-off between thermoelectric parameters, thereby yielding thermoelectric performance superior to that of bulk materials." (Sec. 3, p. 10)

**Internal evidence.** The evidence is that the thick films' PF exceeds that of the doped crystal (C-08). The films have higher S and lower σ than the crystal, which is the trade-off itself, moving along the Pisarenko relation: on the single-band reading in C-02 they have about 3.5× fewer holes. A higher PF at a different carrier concentration is what doping optimisation gives without any change of band structure. Neither band-structure optimisation nor filtering is measured (B-03, B-04).

**Literature.** [49] (MCoSb alloys) and [50] (TiNiSn) are other materials (record titles); not opened.

**Alternatives.** The film carrier concentration happening to lie nearer the PF optimum than the crystal's.

**Standard practice.** "Breaking the trade-off" is shown by S above the Pisarenko line at measured p with σ maintained (P-27).

**Strongest reading.** The two thickest films reach a PF 10–45 % above that of a hole-doped crystal; that band-structure optimisation or filtering is responsible is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03, B-04
- **Basis:** paper: Figs. 3–5; p. 10
- **Would settle it:** A Pisarenko plot of S against Hall p for the films and bulk SnS.
- **Summary:** Higher S with lower σ is the ordinary trade-off; nothing measured shows that band structure or filtering broke it.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (E-05), C-08 (E-03)
- Registry changes made in this phase: none
