# Phase 3: Group D — Thermal conductivity and ZT

Passages re-read: Sec. 3 p. 10–14; Figs. 6–8 (values in `00_extraction.md`; κ read ±0.05 W m⁻¹ K⁻¹, ZT ±0.01); Eq. (1).

### D-01: Electronic κ is minimal

**Check.** Wiedemann–Franz with the nondegenerate Lorenz number L = 2(k_B/e)² = 1.49 × 10⁻⁸ W Ω K⁻² (acoustic-phonon scattering; my calculation): at 300 K, κ_e = Lσ T = 1.49 × 10⁻⁸ × 33 × 10³ × 300 ≈ 0.15 W m⁻¹ K⁻¹, 5–7 % of κ = 2.1–2.9; at 600 K, 82 nm, 1.49 × 10⁻⁸ × 15 × 10³ × 600 ≈ 0.13 W m⁻¹ K⁻¹, 13 % of 1.0. Even with the degenerate L = 2.44 × 10⁻⁸ the share stays below about 22 %. The paper gives no numbers, but the statement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A Wiedemann–Franz estimate from Fig. 4 gives κ_e of 0.13–0.15 W m⁻¹ K⁻¹, a small fraction of the measured κ.

### D-02: Films' κ significantly lower than bulk

**Claim (verbatim).** "The results indicate that the thermal conductivity of the films is significantly lower than the bulk value" (Sec. 3, p. 11)

**Internal evidence.** Fig. 7 against the He et al. curve: at 300 K, 2.1–2.9 vs 3.3 W m⁻¹ K⁻¹ (films 12–36 % lower, error bars ±10 %). At ≥ 500 K the 616 and 813 nm films equal the curve within error (500 K: 1.6, 1.6 vs 1.7; 600 K: 1.3, 1.4 vs 1.3); the 813 nm film is above it at 600 K. The paper itself says these films have κ "close to those of bulk materials" (p. 13). The film κ is cross-plane (TDTR) and its extraction is not shown to be reliable (A-06); the direction of the crystal data is not stated.

**Literature.** The benchmark is a hole-doped crystal [C-001]. Other bulk SnS values reported in C-003 (Fig. 3b, full text): calculated κ_L at 300 K of about 0.9 (a, the cross-plane axis), 2.35 (b) and 1.65 (c) W m⁻¹ K⁻¹; experimental single-crystal in-plane ≈ 1.7 and polycrystalline ≈ 1.25 W m⁻¹ K⁻¹ near 300–320 K (values read ±0.05 from that figure). The films' κ_L at 300 K (κ − κ_e ≈ 1.95–2.75) lies above both measured bulk values and well above the calculated cross-plane value.

**Alternatives.** The "lower than bulk" result depends on the choice of a high-κ benchmark; against polycrystalline SnS the films are higher.

**Standard practice.** P-15: the film values exceed the polycrystalline and single-crystal SnS values in C-003 without comment; P-22: the benchmark choice is not justified; P-26: directions differ.

**Strongest reading.** The films' cross-plane κ is below the plotted hole-doped crystal values at 300–450 K and equal to them at ≥ 500 K for the two thickest films. It is not below bulk SnS in general.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; p. 11, p. 13; C-001; C-003
- **Would settle it:** In-plane and cross-plane κ of the films and of a bulk SnS reference of known doping, all measured along stated crystal directions.
- **Summary:** Lower than the plotted crystal only below ~450 K, equal to it above, and higher than the other bulk SnS values in the literature opened.

### D-03: κ decreases with reduced thickness

**Check.** Fig. 7: the 82 and 199 nm films lie below the 616 and 813 nm films at every temperature (300 K: 2.1 ± 0.2 and 2.5 ± 0.25 vs 2.8 ± 0.3 and 2.9 ± 0.3; 600 K: 1.0 and 1.2 vs 1.3 and 1.4). The 82 nm vs 813 nm difference (~28 %) exceeds the error bars; 616 and 813 nm cross and cannot be ordered. The ordering is robust to a common bias in the TDTR inputs, though not to thickness-dependent ones (A-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** In Fig. 7 the two thinnest films have lower κ than the two thickest at every temperature, beyond the error bars for 82 vs 813 nm.

### D-04: Boundary scattering in thinner polycrystalline films

**Claim (verbatim).** "This phenomenon is mainly attributed to the classical phonon size effect: as thickness decreases, boundary scattering of phonons is enhanced due to the polycrystalline nature of the films[52]." (Sec. 3, p. 11)

**Internal evidence.** No grain size is measured (Fig. 1 suggests larger columnar grains in thicker films). Two checks against the paper's data. (1) Temperature dependence: boundary-limited transport flattens κ(T), yet the 82 nm film's κ falls by a factor 2.1 from 300 to 600 K, the same as the 813 nm film (2.1) and close to the crystal (2.5). The thickness-dependent part therefore does not behave like boundary scattering. (2) Magnitude: see Literature.

**Literature.** C-003 (full text): in bulk SnS "heat is mainly carried by phonons with MFPs ranging from 1 to 30 nm", the median is ~5 nm at 300 K, and the accumulation reaches ~1 by ~50–80 nm (Fig. 4b there). Film boundaries at 82 nm would then remove only a few per cent of κ_L, and at 199–813 nm almost nothing, not the observed 28 %. If the boundaries meant are grain boundaries, the tens-of-nm grains of the thinner films (Fig. 1a–b) could remove of order 10–25 % on this spectrum (my estimate: phonons with MFP above 10–20 nm carry roughly 10–30 % of κ_L in Fig. 4b there), so magnitude alone does not exclude them; but such a reduction should shrink at high T as intrinsic MFPs shorten, whereas the 82 nm film is 28 % below the 813 nm film at 300 K and 29 % below at 600 K. [52] models in-plane κ of columnar films [C-008], not the cross-plane quantity TDTR measures.

**Alternatives.** Thickness-dependent grain size, porosity, stoichiometry or phase (A-03); thickness-dependent TDTR inputs (interface conductance or substrate contribution for the thinner films, A-04, A-06).

**Standard practice.** P-8: no alternative is tested; grain size by XRD or TEM would be the minimum.

**Strongest reading.** The thinner films have lower measured cross-plane κ; the cause is not established, and the stated mechanism does not fit the SnS phonon spectrum or the κ(T) shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 (κ(T) shape); Fig. 1; C-003; C-008
- **Would settle it:** Grain size and porosity for each film, with a Boltzmann-transport estimate of boundary scattering using a calculated SnS MFP spectrum.
- **Summary:** SnS phonon MFPs are mostly below 30 nm, so 82–813 nm film boundaries cannot give the drop; grain boundaries might, but the drop does not shrink at high T as boundary scattering would.

### D-05: 70–80 % of SnS κ from MFP < 200 nm, peak 50–150 nm

**Claim (verbatim).** "Specifically, at room temperature, approximately 70%—80% of the thermal conductivity of SnS is contributed by phonons with mean free paths less than 200 nm. Among these, phonons with mean free paths in the 50—150 nm range make the most significant contribution" (Sec. 3, p. 12)

**Internal evidence.** Citation only.

**Literature.** [56] could not be opened beyond its record [C-007]. A first-principles study read in full reports for bulk SnS at 300 K that heat is "mainly carried by phonons with MFPs ranging from 1 to 30 nm" with "50% κL accumulation" at "only ~ 5 nm"; its Fig. 4b shows the accumulation close to 1 below ~100 nm along all three axes [C-003]. On that spectrum essentially 100 % of κ comes from MFPs below 200 nm, and the 50–150 nm range contributes almost nothing. Calculated MFP spectra depend on method, so another calculation could differ, but by more than an order of magnitude in the dominant MFP would be unusual.

**Alternatives.** [56] may refer to bilayer SnS (its title names monolayer, bilayer and bulk), whose spectrum could differ from bulk.

**Standard practice.** Not applicable.

**Strongest reading.** None for bulk SnS as stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** The cumulative κ(MFP) curve for bulk SnS from [56], compared with C-003.
- **Summary:** A full-text first-principles study gives dominant SnS phonon MFPs of 1–30 nm, median ~5 nm, not 50–150 nm.

### D-06: 82 nm truncates the dominant phonons

**Claim (verbatim).** "The 82 nm film thickness effectively truncates the portion of phonons that contribute most to thermal conductivity, leading to a significant drop in thermal conductivity." (Sec. 3, p. 13)

**Internal evidence.** The argument rests entirely on D-05. With dominant MFPs of 1–30 nm (C-003), an 82 nm boundary leaves those phonons almost untouched. The κ(T) shape of the 82 nm film is not boundary-limited (D-04).

**Literature.** C-003; [57], [58] concern GaP nanowires and nano-engineered films (record titles); not opened.

**Alternatives.** As in D-04.

**Standard practice.** P-8.

**Strongest reading.** The 82 nm film has the lowest κ (D-03); that thickness truncation of phonons causes it is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** C-003; paper: Fig. 7
- **Would settle it:** As for D-04.
- **Summary:** Depends on an MFP distribution that a full-text calculation contradicts; with 1–30 nm MFPs an 82 nm film truncates little.

### D-07: Thick films' κ close to bulk

**Claim (verbatim).** "In contrast, the 616 nm and 813 nm film thicknesses are sufficiently large to allow most heat-carrying phonons to undergo diffusive transport, resulting in thermal conductivity values close to those of bulk materials." (Sec. 3, p. 13)

**Internal evidence.** Fig. 7: the 616 and 813 nm films match the He et al. curve within error at ≥ 450 K and are 0.4–0.5 W m⁻¹ K⁻¹ below it at 300 K. The statement holds for the plotted benchmark at high T. That most heat-carrying phonons are unaffected at these thicknesses is consistent with C-003 (and would hold for the 82 and 199 nm films as well). The statement sits uneasily with D-02 ("significantly lower than the bulk value").

**Literature.** C-003.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** At ≥ 450 K the thick films' cross-plane κ equals the plotted crystal's.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** The same comparison with a bulk reference measured in the same direction.
- **Summary:** True against the plotted crystal at high temperature, 12–15 % lower at 300 K; inconsistent with D-02's wording.

### D-08: κ reduced more than electrical performance

**Claim (verbatim).** "Notably, although thickness modulation significantly reduces thermal conductivity, electrical performance is not compromised to the same extent, as evidenced by the power factor results (Figure 5)." (Sec. 3, p. 11)

**Internal evidence.** Comparing the thinner films with the 813 nm film (Figs. 5 and 7): 82 nm, κ −28 % (2.1 vs 2.9) and PF −32 % (23.3 vs 34.5) at 300 K; κ −29 % (1.0 vs 1.4) and PF −34 % (13.8 vs 21.0) at 600 K. 199 nm, κ −14 % and PF −14 % at 300 K; κ −14 % and PF −27 % at 600 K. The PF falls at least as much as κ in every case, so ZT gains nothing from thinning (E-01).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-18.

**Strongest reading.** None: Figs. 5 and 7 show the opposite.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; Fig. 7
- **Would settle it:** Nothing further is needed; the figures decide it.
- **Summary:** Thinning lowers the power factor by as much as or more than κ (e.g. 82 nm: PF −32 %, κ −28 % at 300 K).

### D-09: κ decreases with T by phonon–phonon scattering

**Check.** Fig. 7: κ falls with T for every film (82 nm 2.1 → 1.0; 813 nm 2.9 → 1.4 W m⁻¹ K⁻¹), roughly as T⁻¹, which is the ordinary Umklapp behaviour and matches the crystal. Values rest on the TDTR extraction (A-06), but the trend is the expected one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 7 shows κ falling roughly as 1/T for every film, the ordinary signature of phonon–phonon scattering.

### D-10: Steeper κ decline drives the ZT rise

**Claim (verbatim).** "Although both the power factor and thermal conductivity decrease with increasing temperature, the more pronounced decline in thermal conductivity leads to an increase in the ZT value." (Sec. 3, p. 13)

**Internal evidence.** ZT = (PF/κ) T. From 300 to 600 K, PF/κ rises by a factor 1.24 (616 nm: 12.4 → 15.3), 1.24 (82 nm), 1.26 (813 nm) and 1.08 (199 nm), while T doubles (Figs. 5, 7; my calculation). The ZT rise (616 nm: 0.37 → 0.915, ×2.5) is mostly the explicit factor T; the steeper fall of κ contributes 8–26 %.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-17.

**Strongest reading.** κ falls slightly faster than PF, adding 8–26 % to the ZT rise; most of the doubling comes from T itself.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5, 7, 8
- **Would settle it:** Nothing further is needed; the decomposition follows from the figures.
- **Summary:** True only for a 8–26 % part of the rise; the doubling of T accounts for most of the ZT increase.

### D-11: ZT 1.01 at 550 K, 1.5× bulk

**Claim (verbatim).** "Notably, the 616 nm thin film sample achieved a ZT value of 1.01 at 550 K, representing an approximately 1.5-fold improvement over bulk materials." (Sec. 3, p. 13)

**Internal evidence.** Recomputed: 27.8 × 10⁻⁴ W m⁻¹ K⁻² × 550 K / 1.5 W m⁻¹ K⁻¹ = 1.02; crystal 19 × 10⁻⁴ × 550 / 1.56 = 0.67; ratio 1.52 (Figs. 5, 7; my calculation). The arithmetic holds. No ZT uncertainty is given (P-4). With κ ±10 % (Fig. 7) and an assumed ±5 % on each of S and σ (not stated), ZT carries about ±15 % (√(0.10² + 0.10² + 0.05²) ≈ 0.15), so 1.01 ± 0.15. The 550 K value is a single point: the 616 nm PF at 550 K (27.8) sits between 29.4 at 500 K and 19.9 at 600 K, and ZT drops to 0.915 at 600 K. The value combines in-plane PF with cross-plane κ (D-13).

**Literature.** Benchmark is a hole-doped crystal [C-001]; SnS cross-plane κ_L is 40–60 % below in-plane [C-003].

**Alternatives.** Directional mismatch (D-13): if the films' in-plane κ is 1.7–2.5× the cross-plane value (cross-plane 40–60 % below in-plane, as C-003 gives for bulk SnS), the in-plane ZT at 550 K would be 0.61–0.41, below the crystal's 0.67. One-point fluctuation in PF.

**Standard practice.** A ZT near 1 in a film is normally supported by same-direction measurements, uncertainty, and repeat runs or heating/cooling cycles (P-4, P-12, P-26).

**Strongest reading.** The product S²σT/κ formed from in-plane ZEM-3 data and cross-plane TDTR data is 1.0 ± ~0.15 at 550 K for the 616 nm film, 1.5× the same product for the plotted doped crystal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 7, 8; p. 13; C-003
- **Would settle it:** In-plane κ of the 616 nm film (e.g. by beam-offset TDTR, or a suspended-film or 3ω method), measured on the same film as S and σ, with uncertainties.
- **Summary:** The arithmetic reproduces 1.01, but the value has no uncertainty, rests on one point, and mixes in-plane PF with cross-plane κ.

### D-12: ZT ≈ 0.9 for thick films at high T

**Check.** Fig. 8: 616 nm 0.92 (500 K), 1.015 (550 K), 0.915 (600 K); 813 nm 0.93, 0.905, 0.90. The values are as stated, but they carry the directional mismatch of D-13 and no uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-13
- **Basis:** paper: Fig. 8
- **Would settle it:** As for D-13.
- **Summary:** The plotted values are ~0.9, but they are mixed-direction products without uncertainty.

### D-13: ZT calculated from measured data

**Claim (verbatim).** "Based on the measured experimental data for electrical and thermal transport, we calculated the thermoelectric figure of merit for SnS thin films, as shown in Figure 8." (Sec. 3, p. 13)

**Internal evidence.** The calculation reproduces: ZT recomputed from Figs. 5 and 7 matches Fig. 8 to ±0.01 at every point checked (616 nm 300 K: 34.6 × 10⁻⁴ × 300/2.8 = 0.37; 82 nm 600 K: 13.8 × 10⁻⁴ × 600/1.0 = 0.83; 813 nm 500 K: 0.93; 199 nm 500 K: 0.78). The inputs are the issue. S and σ come from ZEM-3, which on a film measures in-plane; κ comes from TDTR, which measures cross-plane [C-005]. Every film carries an Al transducer (Fig. 1), and the measured σ (~3 × 10⁴ S/m) excludes an Al overlayer during the ZEM-3 runs (A-05), so S and σ were measured on uncoated films or before the Al was deposited; the paper does not say whether they are the films measured by TDTR. SnS is strongly anisotropic, with cross-plane κ_L 40–60 % below the in-plane values and hole masses of 1.35 m₀ (a) vs 0.21–0.36 m₀ (b, c) [C-003]; the texture of the films is unknown (A-03).

**Literature.** C-003, C-005.

**Alternatives.** Not applicable.

**Standard practice.** P-26: ZT of an anisotropic film needs S, σ and κ along one direction, or a stated argument that the material is isotropic.

**Strongest reading.** Fig. 8 correctly combines the plotted S, σ and κ; the result is a mixed-direction product, not an established ZT along any one direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1, 5, 7, 8; Sec. 2 p. 5–6; C-003; C-005
- **Would settle it:** In-plane κ measured on the same films as S and σ, plus XRD texture.
- **Summary:** The arithmetic is right, but in-plane S and σ are combined with cross-plane κ in a strongly anisotropic material.

## Group D summary

- Verdicts: 3 Supported, 6 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (E-03, E-06), D-04 (E-06), D-08 (E-07), D-11 and D-13 (E-01, E-02, E-03)
- Registry changes made in this phase: none
