# Group G: Dimensionality, overall conclusions, literature context and significance

### G-01: "can be treated as a quasi two-dimensional superconductor"

**Claim (verbatim).** "Since the phase coherence length extracted from the MC analysis at 68 K (ℓφ ≈ 277 nm) is much larger than the film thickness, and the R(T) analysis together with the non-linear I–V characteristics exhibit BKT behavior, the BSCCO thin film can be treated as a quasi two-dimensional superconductor." (p. 4)

**Internal evidence.** Two arguments. (i) ℓφ(68 K) ≫ t: ℓφ is 278 nm as printed and ≤ 200 nm under the paper's bounds (C-04), against t = 35–40 nm (A-03); in the HLN window ℓφ ≈ 22–35 nm ≈ t (D-09). (ii) BKT behaviour, which is itself a 2D concept, so (ii) assumes what is being concluded. A BKT transition in a film of up to 5 mm requires the Pearl length Λ = 2λ²/d to be comparable to the sample size [C-003]. With λ_ab(0) ≈ 0.2–0.3 µm (a recalled value for Bi2212, not opened in this run) and d = 35 nm, Λ ≈ 2.3–5 µm, three orders of magnitude below the bar (at most 5 mm: the substrate size; the bar dimensions are not given); Λ ≈ 1 mm would need λ ≈ 4 µm. The stiffness gives the same message: k_B T_BKT = (π/2)J_s with J_s = Φ0² d/(4π² µ0 λ²) [C-003] gives T_J ≈ 3.8 × 10³ K for λ = 0.3 µm and d = 35 nm, and still ≈ 160 K for a single 1.5 nm bilayer, above any Tc here. The measured T_BKT/Tc of 0.60 (B08D) requires λ_eff ≈ 3 µm, about ten times the recalled value, which points to a strongly suppressed or inhomogeneous stiffness. These are estimates from a recalled λ; T_J scales as 1/λ², so a factor-3 error in λ changes T_J by ×9.

**Literature.** [C-003] (criterion and inhomogeneity). [19], [20] (BSCCO quasi-2D) not opened.

**Alternatives.** A layered, Josephson-coupled 3D superconductor with granular inhomogeneity.

**Standard practice.** Show λ or the superfluid density, the Pearl length against sample size, and finite-size or ac-response checks (P-26, P-28).

**Strongest reading.** In the fluctuation regime near Tc ℓφ exceeds t; the paper does not show that the films are 2D in the BKT sense.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4, 6; Figs. 2b–g, S1a; C-003
- **Would settle it:** the superfluid stiffness from a penetration-depth measurement, with the Pearl length against the Hall-bar size.
- **Summary:** ℓφ > t holds near Tc only; BKT is used as both premise and evidence, and Pearl length and stiffness estimates argue against a BKT transition in a 35 nm film on a 5 mm substrate.

### G-02: "the BKT regime" between T_BKT and Tc

**Check.** For B08D the band 40–66.6 K is labelled "BKT" in Fig. 2h. It rests on the T_BKT parameter of B-08 and on Tc from the SF fit (B-01-type, window 72–80 K). Nothing measured in this band is analysed: Fig. 2a gives only normalised R(B)/R(2 T) with no model, there is no I–V for B08D, and R is 2–30 Ω there, so it is a resistive, not a zero-resistance, state. For B18 the SI says the cusp below Tc "can be attributed to vortex-driven transport" (p. 12) without analysis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** I–V and an MC model in the 40–66 K band on B08D.
- **Summary:** the band is a label from two fit parameters; no transport data in it are analysed.

### G-03: "primarily governed by superconducting-fluctuation and vortex-dynamics physics"

**Claim (verbatim).** "Together, these observations establish that magnetotransport in BSCCO thin films near the superconducting transition is primarily governed by superconducting-fluctuation and vortex-dynamics physics" (Abstract)

**Internal evidence.** The statement joins three parts. (a) SF govern the MC at 68–100 K: partly shown (C-05, Partially Supported, Major). (b) Vortex dynamics govern transport below Tc: no model of vortex-dynamics magnetoresistance is fitted anywhere; the evidence is the labelling of 40–66 K as "BKT" (G-02, Unsupported) and R(B)/R(2 T) curves in Fig. 2a with no analysis. The Hall discussion (F-02–F-04) is qualitative. (c) "Establish": the SF-MC evidence is one sample in detail (B08D, three isotherms) and one in outline (B18); reproducibility is overstated (E-04); the sample-to-sample windows differ by 10–25 K.

**Literature.** [C-006], [C-005] make SF near Tc plausible; none addresses these films.

**Alternatives.** As C-05; and for the vortex part, flux-flow MR with a clear resistive onset field, which Fig. 2a's R(B) curves resemble.

**Standard practice.** A vortex-dynamics claim needs a model of flux-flow or TAFF MR and an I–V or critical-current check (P-8, P-12, P-13).

**Strongest reading.** Near Tc (68–78 K in B08D, to about 100 K in B18) the negative MC is fitted by fluctuation formulae; a vortex-dynamics origin below Tc is conjectured and not analysed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Figs. 2a–d, 2h; G-02; E-04
- **Would settle it:** a flux-flow or TAFF analysis of R(B, T) below Tc, with SF-model fits that survive the tests listed in C-05.
- **Summary:** SF-type fits describe the MC near Tc; the vortex-dynamics half and the word "establish" are not supported.

### G-04: quantum interference "at most a subordinate, non-universal role"

**Claim (verbatim).** "with quantum interference playing at most a subordinate, non-universal role confined to a narrow precursor regime" (Abstract)

**Internal evidence.** The claim is a ceiling on QI. What the data allow: in the 68–78 K SF fits no QI term was included (Eq. 17 has none), and the fits look adequate, so no QI contribution was needed there. In 80–90 K the paper itself says QI "dominate the low-field transport" (D-07), so "subordinate" holds only in the sense that this window is narrow (10 K). The WAL window differs between samples (80–90 K for B08D, 100–110 K for B18), which the paper reads as "non-universal"; it is equally what a sample-dependent non-WAL mechanism would give. Whether QI exists at all is not established (D-06). The ceiling itself is therefore weakly tested: a joint SF+QI fit would show the allowed QI share.

**Literature.** [C-005] shows WL and SF contributions with fitted individual weights, a test the paper did not run.

**Alternatives.** A non-negligible QI term inside the SF regime absorbed by C and τφ.

**Standard practice.** Joint fit with both terms and bounds on the QI share (P-8, P-12).

**Strongest reading.** QI was not needed to fit 68–78 K; the HLN form was used in 80–90 K, where it is a fit that does not show a quantum-interference origin.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05, D-06
- **Basis:** paper: Eq. 17, Fig. 2; D-06, D-07
- **Would settle it:** a joint SF+HLN fit across 68–110 K with the QI share bounded.
- **Summary:** QI was not fitted in the SF range, and its role in 80–90 K is not established, so "at most subordinate" is untested in both directions.

### G-05: the call for new theory

**Check.** "Motivate theoretical treatments that prioritize … superconducting correlations … over quasiparticle interference" follows from C-05 and G-04, both Partially Supported. The data are consistent with including SF terms in an analysis of cuprate MC near Tc; the stronger "over quasiparticle interference" depends on G-04.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-05, G-04
- **Would settle it:** the tests listed for C-05 and G-04.
- **Summary:** the recommendation is only as strong as the SF-dominance and QI-ceiling claims it rests on.

### G-06: SF in BSCCO "spectroscopic rather than via electronic transport"

**Claim (verbatim).** "the measurement methods are spectroscopic rather than via electronic transport [25, 26], our work aims to address this lacunae." (p. 2)

**Internal evidence.** The paper's own SI Table S1 (p. 17) lists transport studies of BSCCO: row 4 "Heine et al. 1999, single crystal, magnetoresistance, suppressed superconducting fluctuations", row 9 "Latyshev et al. 1995, whisker, magnetoresistance, suppressed 2D superconducting fluctuations", and row 11 (a BKT study in thin films). The text also cites [34], "Possible dominance of the Maki–Thompson process in the fluctuation conductivity of Bi-2212 superconducting whiskers" (p. 3, for τ and τφ ranges): a fluctuation-conductivity paper on the same material. The opened [C-006] reports spectroscopic, thermodynamic and magnetic evidence (resistivity used for Tc and anisotropy, no fluctuation conductivity analysis), so the citation supports the narrower statement. The works of Table S1 and [34] were not opened in this run; the contradiction rests on the paper's own table and reference list.

**Strongest reading.** To the authors' knowledge, an MC analysis with AL, MT and HLN terms in sputtered BSCCO films has not been reported; the claim as written (SF in BSCCO known only spectroscopically) is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; Table S1, p. 17; ref. [34], p. 3
- **Would settle it:** a statement that restricts the novelty to thin-film magnetoconductance.
- **Summary:** Table S1 and ref. [34] of the paper itself list transport studies of fluctuations in BSCCO.

### G-07: films "readily suitable" for cryogenic devices

**Check.** Nothing is fabricated or measured toward a device. The R(T) transitions are 35–60 K wide (Figs. 1d, 2h), Tc ranges from 66.5 to 82 K across samples (Table S3), the bars were cut by mechanical scribing, and the samples are 5 mm × 5 mm substrates. "Practical route" is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** a patterned device on these films with uniformity statistics.
- **Summary:** a prospective statement with no supporting measurement.

### G-08: crossover reported in NbN, TiN and Sn1−xInxTe

**Claim (verbatim).** "A crossover from WAL/WL-like feature to a rapidly growing SFs contribution has been reported in ultra-thin conventional s-wave superconductors such as NbN [24], TiN [5] and Sn1−x Inx Te [7]." (p. 2)

**Check.** [C-005] (TiN): supported (SF-driven positive MR just above Tc, WL negative MR at higher T, with the dominance tracked by fitted coefficients). [C-002] (NbN): supports in part. The paper's sentence does not say magnetoconductance; the source's supplement fits G(T) above Tc0 with AL and MT fluctuation terms plus weak-localisation and interaction corrections, with a resistance maximum marking the crossover from the WL/interaction rise to the SF drop. It reports no WAL and no magnetoconductance crossover (its magnetoresistance is used for BKT scaling and B_c2); see ref_24. [7]: not opened (duplicates [6]). One of three citations is verified as supporting, one in part, one not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-005
- **Summary:** TiN supports it; the NbN source supports it in part (R(T), WL not WAL); the third source was not opened.

### G-09: BSCCO background citations

**Check.** [18] is a proximity-effect study of topological insulators on BSCCO, not a source on correlations, anisotropy or the Fermi surface of BSCCO (see ref_18); [16] and [17] were not opened. The statement is general knowledge and the mismatch does not affect any conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** one of three citations does not cover the statement; background only.

### G-10: SF can dominate the MC near Tc

**Check.** In the opened TiN study [C-005], SF dominate the MR just above Tc; [C-006] finds fluctuations in overdoped Bi2212 well above Tc. The generic statement is standard and the abstract states it as background.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** established generally, with an opened source for a related system.

## Group G summary

- Verdicts: 1 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-01 (D-09), G-02 (G-03), G-03 and G-04 (G-05)
- Registry changes made in this phase: none
