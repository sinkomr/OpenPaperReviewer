# Group C: Anomalous Hall transport

Re-read: Methods p. 3; Results pp. 4–6; Figs. 3 and 4 (rendered at 400 dpi, values read from the axes); SI Notes 3–4, Tables S5–S6, Figs. S6–S7.

Plot readings used below (Fig. 3b: 0 T at pixel 450, 2247 px/T; Fig. 4b: 0 T at pixel 440, 1600 px/T). Zero crossings of ρH, mean of |B| on the two branches:
- Fig. 3(b), 300 K: x = 0.04 ≈ 65–80 Oe; x = 0.05 ≈ 20–30 Oe; x = 0.08 ≈ 710 Oe (−0.076 T, +0.067 T); x = 0.13 ≈ 545 Oe (−0.057 T, +0.052 T).
- Fig. 4(b), x = 0.08: 350 K ≈ 520 Oe; 300 K ≈ 590 Oe; 100 K ≈ 1030 Oe; 10 K: −0.111 T and +0.139 T (centre +0.014 T, half-width ≈ 1250 Oe).

### C-01: Non-monotonic zero-field AHE for x = 0.04

**Check.** Fig. 3(a): ρH(0) for x = 0.04 rises from ~2.6 µΩ cm at 5 K to a maximum ~4.4 µΩ cm near 210 K and falls to ~3.5 at 300 K. Fig. 4(a) independently gives loop amplitudes ~3.3 (100 K), ~4.4 (200 K), ~3.2 (300 K), consistent. Supported as an observation on one crystal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: The AHE of x = 0.04 has an intrinsic Berry-curvature origin

**Claim (verbatim).** "This comes from intrinsic Berry curvature [10, 31]"; "emphasising that the anomalous Hall effect in this sample has an intrinsic origin tied to Berry curvature." (pp. 4–5)

**Internal evidence.** The argument is similarity of the loop shape and T dependence to earlier Mn3Sn samples [1, 10]. ρxx is not reported anywhere, so σxy and its relation to σxx cannot be formed; no calculation for this composition is shown.

**Literature.** The standard way to separate intrinsic from skew-scattering AHE is the scaling of ρxy (or σxy) with ρxx (σxx) across samples or temperatures (Nagaosa et al., full text, C-008). That the AHE of Mn3Sn in general is intrinsic is well established (e.g. [4], [12]); the claim here is about this sample.

**Alternatives.** Extrinsic (skew or side-jump) contributions from Cr impurities; a T-dependent change of the octupole domain population. Nothing in the paper separates them.

**Standard practice.** P-46 departs: no σxy–σxx analysis, no comparison with a calculated σxy.

**Strongest reading.** The AHE of x = 0.04 behaves like that of earlier Mn3Sn samples whose AHE is attributed to Berry curvature; the intrinsic origin is assumed from that, not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(a), 4(a), no ρxx reported; C-008
- **Would settle it:** ρxx(T) of the same crystal and a σxy vs σxx analysis.

### C-03: Monotonic AHE for x = 0.08 and 0.13

**Check.** Fig. 3(a): x = 0.08 rises from ~2.4 (300 K) to ~4.9 µΩ cm (5 K); x = 0.13 from ~2.7 to ~6.3. Fig. 4(b, c) loop amplitudes increase on cooling, consistent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: ρH of 2.3–3.3 µΩ cm matches previous reports

**Claim (verbatim).** "Samples from both subgroup 2 and 3 show a significant spontaneous Hall resistivity between 2.3 to 3.3 µΩ · cm. This magnitude matches with previous reports [1, 10]." (p. 4)

**Internal evidence.** Table S5 lists 3.34, 2.34, 2.66, 2.60 µΩ cm; Fig. 3(b) agrees. The conversion from Hall voltage to resistivity is not described: the method is called van der Pauw, but the samples are bulk rods 0.7–1.7 mm across with current along c and two transverse probes (Note 3, Fig. S6), which is not a van der Pauw lamella, and no thickness is given (P-42). The absolute scale therefore carries an unknown geometric uncertainty. The two nearly identical compositions x = 0.04 and 0.05 (4.39 vs 4.74 % Cr) differ by 40 % in ρH, which suggests a sample- or geometry-dependent scale of that order.

**Literature.** The Introduction quotes |ρH| = 6 µΩ cm jump (i.e. ±3) for Mn3Sn; [1]'s abstract gives σ ≈ 20 Ω⁻¹ cm⁻¹ at room temperature (C-001), which cannot be compared without ρxx.

**Alternatives.** Geometric error in thickness or contact placement; misalignment mixing ρxx into ρH (removed by antisymmetrisation).

**Strongest reading.** The measured ρH values are of the same order (±3 µΩ cm) as reported for Mn3Sn; agreement at a level better than a few tens of percent cannot be assessed without the geometry.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S5, Note 3, Fig. S6; C-001
- **Would settle it:** sample dimensions and the formula used to convert resistance to ρH, with ρxx.

### C-05: Bc = 80 Oe (x = 0.04) and 20 Oe (x = 0.05)

**Claim (verbatim).** "we find that small amounts of Cr doping, x = 0.04 and 0.05, in stoichiometric Mn3Sn results in Bc values of 80 Oe and 20 Oe respectively" (p. 4)

**Internal evidence.** Fig. 3(b) readings agree (65–80 Oe and 20–30 Oe); Table S5 gives ~84 and ~20 Oe. Each value comes from one loop on one crystal at 300 K (x = 0.05 is measured only in Fig. 3b). No uncertainty is given (P-3). Field step near zero, sweep range and sweep rate are not stated (P-61).

**Literature.** In superconducting magnets, flux trapped in the windings leaves a field at the sample opposite to the last large field, reaching ~30 Oe in a 70 kOe magnet; plotted against the nominal field this produces an apparent loop narrower than the true one ("negative" hysteresis) (Sawicki et al., full text, C-007). The paper does not say whether the PPMS field was reset, measured or corrected (P-59). The size of the offset depends on the field history: after a magnet reset and sweeps of only ±0.15–0.25 T (the plotted ranges) it would be much smaller than 30 Oe, but the same set-up was also used for ±7 T field-cooling (Methods), and the history before each loop is not stated.

**Alternatives.** (i) Trapped-field offset of order tens of Oe: comparable to the 20 Oe value and a quarter of the 80 Oe value; it would make the apparent Bc smaller than the true one. (ii) Sample-to-sample variation in domain nucleation: x = 0.04 and 0.05 have nearly the same composition but Bc differing by a factor ~4.

**Standard practice.** sample-environment item 1 (P-59) departs: coercive fields of tens of Oe need the remanent field measured or shown to be much smaller.

**Strongest reading.** The 80 Oe value for x = 0.04 is robust to a correction of a few tens of Oe in order of magnitude; the 20 Oe value for x = 0.05 is of the same size as a possible trapped-field offset and is established only as "below ~50 Oe".

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Table S5, Methods p. 3; C-007
- **Would settle it:** the remanent field of the PPMS magnet measured (paramagnetic reference or Hall probe) under the same field history, and repeated loops on x = 0.05.

### C-06: Order-of-magnitude reduction of Bc to a record value

**Claim (verbatim).** "Small doping levels of x ≈ 0.04 ... greatly reduce the coercive field for switching the anomalous Hall effect by an order of magnitude, to a record value for this family of compounds." (Abstract)

**Internal evidence.** No undoped crystal of this work is measured by AHE (Fig. 3b has x = 0.04–0.13 only), so the reduction is relative to literature values plotted in Fig. 3(c). There, [10] ~650 Oe, [14] ~450 Oe, [19] ~450 Oe, [20] ~300 Oe and the undoped Bi-flux crystal [21] ~80 Oe. Ratios: x = 0.04 (80 Oe) gives no reduction relative to [21] and a factor 4–8 relative to the others; x = 0.05 (20 Oe) gives a factor 4 relative to [21] and 15–33 relative to the others. The Results text states the x = 0.05 value is "at least two-thirds smaller than those of native Mn3Sn" (consistent with 20 vs 80 Oe = 75 %), which is weaker than the abstract's "order of magnitude". The abstract attributes the reduction to "x ≈ 0.04", whose value equals the undoped Bi-flux value. The text also quotes "Bc = 80 Oe reported by Nakatsuji et al." (C-07), which would again make x = 0.04 no lower than prior work.

**Literature.** [21]'s abstract (C-003) reports Bi-flux Mn3+xSn1−x with x = 0.01 but does not give Bc; the ~80 Oe value is from the paper's Fig. 3(c). [1]'s abstract gives switching "with a small magnetic field of around a few hundred oersted" (C-001).

**Alternatives.** The low Bc may reflect stoichiometric Bi-flux growth rather than Cr ([21] already shows ~80 Oe undoped); sample-to-sample variation (x = 0.04 vs 0.05, C-05); trapped-field offset (C-05). The record comparison covers six literature points and "this family of compounds" (e.g. Mn3Ge, Mn3Ga) is not surveyed.

**Standard practice.** P-6 departs (no undoped control measured the same way); P-56, P-58 depart (one crystal, comparison with other labs without their spread); P-11 departs (abstract stronger than the body).

**Strongest reading.** Bi-flux crystals with 4–5 % Cr have room-temperature AHE switching fields of ~20–80 Oe, lower than most Mn3Sn crystals plotted (300–650 Oe) and, for x = 0.05, about a quarter of the one undoped Bi-flux value shown; whether Cr rather than growth route is responsible, and whether the 20 Oe value is a record after field correction, is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b, c), Table S5, p. 4; C-001; C-003
- **Would settle it:** AHE loops on the undoped Bi-flux crystal A and on several x ≈ 0.04–0.05 crystals in the same set-up with the remanent field corrected.

### C-07: Nakatsuji et al. reported Bc = 80 Oe

**Claim (verbatim).** "In most cases, Bc values range from 300 - 700 Oe other than Bc = 80 Oe reported by Nakatsuji et al. [1] in self-doped crystals (containing excess Mn)." (p. 4)

**Internal evidence.** The paper's own Fig. 3(c) plots [14], which is the same work as [1] (reference list), at ~450 Oe, not 80 Oe. Fig. 3(c) plots ~80 Oe for [21], not [1].

**Literature.** The abstract of [1] (C-001) states that the weak moment allows "us to switch the sign of the Hall effect with a small magnetic field of around a few hundred oersted", inconsistent with 80 Oe.

**Alternatives.** A different sample in [1] might have a lower Bc; the full text could not be opened. The likely source of the discrepancy is a mislabelled reference ([21] for [1]); this review does not assume either.

**Strongest reading.** [1] reports switching fields of a few hundred Oe, as Fig. 3(c) shows; the 80 Oe attribution in the text is inconsistent with both.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 vs Fig. 3(c) and reference list ([1] = [14]); C-001
- **Would settle it:** the Bc value and figure in [1] that the 80 Oe refers to.

### C-08: Bc of x = 0.08 doubles from 350 K to 100 K

**Claim (verbatim).** "Whereas the Bc increases slightly with decreasing temperature in x = 0.13, x = 0.08 shows a sharp increase from roughly 500 Oe at 350 K to twice that value at 100 K." (p. 5)

**Internal evidence.** Fig. 4(b) readings: ~520 Oe at 350 K and ~1030 Oe at 100 K, a factor 2.0; 10 K gives ~1250 Oe. Fig. 4(c), x = 0.13: ~500 Oe (350 K) to ~700 Oe (100 K), "slightly". The loops at different temperatures have clearly different shapes and noise, so they are separate measurements (P-16). The trend (factor 2) is much larger than any plausible trapped-field offset (tens of Oe).

**Alternatives.** A field-sweep-rate or field-history effect would not produce a monotonic T dependence of this size; temperature-dependent anisotropy or domain-wall pinning are interpretations, not alternatives to the observation.

**Standard practice.** One crystal; sweep rate not stated (P-61, optional here given the effect size).

**Strongest reading.** As written, for one crystal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b, c)

### C-09: Table S5 Bc values for x = 0.08 and 0.13 at 300 K

**Claim (verbatim).** "Table S5 summarizes the coercive field (Bc ) and anomalous Hall amplitude of different crystals at room temperature (T = 300 K) from Figure 3(b) in the main text." (SI Note 3; Table S5: x = 0.08 "∼ 504" Oe, x = 0.13 "∼ 434" Oe)

**Internal evidence.** Read from Fig. 3(b), the x = 0.08 loop crosses zero at about −0.076 T and +0.067 T (mean ≈ 710 Oe), and x = 0.13 at about −0.057 and +0.052 T (≈ 545 Oe). The 300 K loop of x = 0.08 in Fig. 4(b) gives ≈ 590 Oe. Table S5's 504 and 434 Oe are 20–30 % lower than the figure it says it summarises; the two 300 K loops of x = 0.08 (Figs. 3b and 4b) also differ by ~120 Oe. Plot reading carries an error of perhaps ±50 Oe, smaller than the differences.

**Alternatives.** Bc may have been defined differently (e.g. from a fit or from the steepest point), or the table taken from another run.

**Strongest reading.** Bc for x = 0.08 and 0.13 at 300 K is ~500–700 Oe; the tabulated values do not match the figure as read.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. 4(b), Table S5
- **Would settle it:** the definition of Bc and the loop each tabulated value comes from.

### C-10: Exchange bias at 10 K in x = 0.08

**Claim (verbatim).** "Additionally, this sample also demonstrates an exchange bias at 10 K indicating a coexistence of FM and AFM domains." (p. 5)

**Internal evidence.** The 10 K loop in Fig. 4(b) is offset by about +0.014 T (crossings −0.111 T and +0.139 T), roughly 10 % of its half-width. The paper does not state the field-cooling history before this loop (the ±7 T field-cooling protocol is described only for the zero-field AHE of Fig. 3a), the maximum sweep field, or whether the loop is saturated; the rising branch is still rising at +0.25 T, the edge of the plot. A single loop is shown; no reversed cooling field.

**Alternatives.** A minor (unsaturated) loop gives an apparent shift; a trapped-field offset of tens of Oe; training effects.

**Standard practice.** P-60 departs: exchange bias is normally shown by loops after cooling in opposite fields, with the shift reversing sign.

**Strongest reading.** The 10 K loop is offset by ~140 Oe; whether this is exchange bias is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); Methods p. 3
- **Would settle it:** full loops to saturation at 10 K after cooling in +B and −B, showing a shift that reverses with the cooling field.

### C-11: x = 0.08 lies close to a phase boundary

**Claim (verbatim).** "These results indicate that the x = 0.08 crystal remains unique and we argue that it may lie close to a phase boundary of some kind." (p. 5)

**Internal evidence.** The basis is the T dependence of Bc (C-08) and the 10 K loop offset (C-10). No compositions between 0.05 and 0.13 other than 0.08 were measured, and the boundary is unspecified ("of some kind"), so the statement cannot be tested as written; the authors themselves call for more compositions.

**Strongest reading.** x = 0.08 differs from x = 0.04 and 0.13 in the T dependence of Bc. To be testable the claim would need to name the boundary (e.g. Cmc′m′/C2′/c′ at zero field) and predict how Bc(T) changes across it.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 5
- **Would settle it:** Bc(T) and χ(T) for several compositions between x = 0.05 and 0.13.

### C-12: Carrier density ~10^20 cm⁻³ for x = 0.13, lower than typical Mn3Sn

**Claim (verbatim).** "we estimate a Hall carrier density of 1020 cm−3 indicating a lower density than a typical Mn3Sn system [14, 32]." (p. 6; "1020" is 10^20 in the PDF)

**Internal evidence.** Table S6: 1.218 × 10²⁰ (100 K) and 3.528 × 10²⁰ cm⁻³ (200 K), from linear fits to the high-field branches in Fig. S7 with n = 1/(eR). The values change by a factor 2.9 between 100 and 200 K, and the SI itself notes "a clear sign of non-linearity of the Hall response at 100 K in higher magnetic field, which implies a breakdown of the single-band approximation". The fit range sits where the magnetisation of x = 0.13 still rises linearly with field (Fig. S5b), so a field-linear anomalous contribution is folded into R0.

**Literature.** In [1], the ordinary Hall coefficient was separated from the anomalous term by plotting ρH/B against M/B (Extended Data Fig. 2 caption, read on the [1] page, C-001); no such separation is made here.

**Alternatives.** Field-linear AHE from the induced magnetisation; multiband compensation; either biases the estimate in a direction the paper does not determine.

**Standard practice.** P-44 departs (single-carrier model assumed and, by the SI's own account, not valid).

**Strongest reading.** A single-band estimate of the high-field Hall slope of x = 0.13 corresponds to 1–4 × 10²⁰ cm⁻³; neither the value nor the comparison with Mn3Sn is established as a carrier density.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S6, Fig. S7, SI Note 4, Fig. S5(b); C-001
- **Would settle it:** separation of ordinary and anomalous Hall terms using M(H) measured on the same crystal (ρH/B vs M/B) or a two-band fit with ρxx.

### C-13: Lower density due to Fermi-level tuning by doping

**Check.** Rests on C-12, which does not establish a carrier density; no ARPES or calculation for x = 0.13 is shown (the SI suggests them as future work). [12] (C-004) computes Fermi-level shifts with Cr in the VCA but not carrier densities.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-12
- **Basis:** paper: SI Note 4; C-004
- **Would settle it:** a two-band analysis with ρxx, or a calculated carrier density for x = 0.13.

### C-14: Zhang et al.'s x = 0.0417 enhancement may explain the observed behaviour

**Claim (verbatim).** "recent first-principles calculations by Zhang et al. on Cr-doped Mn3Sn pinpoint x = 0.0417 as a unique composition with increased anomalous Hall conductivity ... We argue that this could also be the underlying cause for the behaviour we observe in the same doping regime." (p. 4)

**Internal evidence.** The cited prediction is an increase of σxy relative to undoped Mn3Sn. The paper reports ρH, not σxy (ρxx absent), and measures no undoped crystal by AHE, so an increase cannot be seen. Of the two crystals near 4.17 %, x = 0.05 (4.74 %) has the lowest ρH of all (2.34 µΩ cm) and x = 0.04 (4.39 %) the highest (3.34).

**Literature.** [12] (full text, C-004) finds in the VCA an "optimal concentration window ... around β = 4.17%, where the AHC at EF reaches 603 S cm−1", from Berry-curvature hotspots realigned toward EF. The citation is accurate.

**Strongest reading.** The prediction is cited correctly; the paper's data neither show the predicted enhancement nor test it. As written ("could also be") the claim is a hypothesis; it becomes testable with σxy of undoped and doped crystals measured alike.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, Table S5; C-004
- **Would settle it:** σxy(T) of undoped and x ≈ 0.04–0.05 Bi-flux crystals from the same set-up.

### C-15: AHE decoupled from the magnetisation; band-structure origin confirmed

**Claim (verbatim).** "We therefore confirm that AHE in this material is decoupled from the sign of the magnetisation up to a certain threshold value and is not immediately driven by it. This observation confirms the origin of the AHE as an independent band structure property" (p. 6)

**Internal evidence.** The argument is that the AHE coercive field is "orders of magnitude larger" than the field at which the magnetisation reverses (Fig. S5). No magnetisation coercive field is given. In the Fig. S5 insets the points near zero field are spaced ~500 Oe apart (−1000, −500, 0 Oe), so a magnetisation coercive field anywhere below a few hundred Oe, i.e. comparable to the AHE Bc of 500–1000 Oe, cannot be excluded or measured. Magnetisation (H⊥c, in-plane direction unstated) and transport (B∥[01-10]) may also differ in in-plane direction and crystal piece (P-30).

**Literature.** The paper cites [4] and [33] for the general point; neither was opened in this run, and the general point cannot be confirmed by this comparison.

**Alternatives.** Different sweep rates, orientations or specimens for M(H) and ρH(B).

**Strongest reading.** Magnetisation and AHE loops were measured on x = 0.08 and 0.13 but at field resolutions that do not allow their coercive fields to be compared.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5 insets, p. 6
- **Would settle it:** M(H) and ρH(B) on the same crystal, same field direction and sweep, with ≤ 10 Oe steps near the switching field.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06, C-08
- Registry changes made in this phase: none
