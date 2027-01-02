# Group B: bulk transport

### B-01: RRR up to three times the previous record

**Claim (verbatim).** "Our HFT-grown WTe2 crystals have residual resistivity ratios (RRRs) of up to three times the previous record" (p.2)

**Internal evidence.** Fig. 1e and S7.1: RRR up to 12418 (1.7 K base) and 12200 (0.1 K, Fig. 1c). Fig. 1c is flat below about 2 K, so the two base temperatures are comparable.

**Literature.** Aharon-Steinberg et al. report RRR "over 3,000" [C-005]; 12200/3250 = 3.8. Ali et al. 2015 report 1250 [C-004]. A 2026 letter appearing after this preprint is said by a search summary to report about 4000 [C-006, unverified]; 12200/4000 = 3.1. Either way the claim holds.

**Alternatives.** Different RRR definitions: the base temperatures used here lie on the saturated part of rho(T).

**Standard practice.** Adequate (P-12).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c,e; C-005
- **Summary:** The highest RRR values exceed the best earlier values read by a factor of three or more.

### B-02: rho/rho0 = 7.8e5 at 13 T

**Claim (verbatim).** "The ratio 𝜌/𝜌0 reaches 7.8 × 105 at 𝐵 = 13 T" (p.2)

**Internal evidence.** Read from Fig. 1d, rho(13 T) is (3.5-3.75)e4 uOhm cm (oscillations). With the caption's rho0 = 0.040 uOhm cm this gives (8.8-9.4)e5; with rho0 = 0.043 read from Fig. 1c it gives (8.1-8.7)e5. The quoted 7.8e5 would need rho = 3.1e4 at 0.040. The order of magnitude and "approaching a million-fold" are shown.

**Literature.** Not needed.

**Alternatives.** Value taken at an oscillation minimum, or rho0 differing between the two figures; the paper does not say.

**Standard practice.** State rho0, rho(13 T) and the averaging over oscillations, with the geometry-factor uncertainty, which cancels in the ratio (P-4, P-16).

**Strongest reading.** rho/rho0 of about 8e5 to 9e5 at 13 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,d and caption
- **Would settle it:** The numerical rho(13 T) and rho0 used.
- **Summary:** The ratio is near 1e6 as shown, but the quoted value does not follow from the plotted curve and quoted rho0.

### B-03: Largest magnetoresistance reported in a metal

**Claim (verbatim).** "At low temperatures these crystals exhibit the largest magnetoresistance reported in a metal." (Abstract; Introduction says "the largest ever reported for a metallic solid"; p.2)

**Internal evidence.** rho/rho0 of 8e5 to 9e5 at 13 T (B-02). No table across materials is shown. The Introduction ("approaching a million-fold at 13 T, the largest ever reported for a metallic solid") and p.2 (the ratio at 13 T exceeds "that for any other metallic solid ever reported.29,30") attach a field; the Abstract does not.

**Literature.** Kumar et al. report WP2 MR of 2e8 % (2e6 as a ratio) at 63 T and 2.5 K, and 4.2e6 % (4.2e4) at 9 T and 2 K [C-001]. The review the paper cites as ref. 30 lists the 2e8 % value [C-002]. So a metal with a larger reported MR exists. At matched field the claim is strong: with MR going as B^1.94, WP2 would be about 9e4 at 13 T, some nine times smaller than this work; other entries read in the review's table at 9-14 T are at or below about 1.5e5, and Aharon-Steinberg et al. report 1.4e5 at 14 T for WTe2 [C-005].

**Alternatives.** The authors may mean "at comparable fields". The 13 T in the Introduction and p.2 supports that reading, but neither says the comparison is at matched field, the Abstract gives no field, and a million-fold ratio is not the largest in absolute terms (WP2, 2e6).

**Standard practice.** Record MR is compared at stated B and T (P-18).

**Strongest reading.** The unqualified wording is contradicted by an opened source; what stands is the largest MR found in this check among metals at fields up to about 13 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** A table of MR at matched field and temperature against the best reported metals.
- **Summary:** WP2 has a larger reported ratio at 63 T; the record holds only at comparable, lower fields.

### B-04: Approximately quadratic MR

**Check.** Fig. 1d and its log-log inset show near B^2 behaviour from about 0.01 T to 13 T, with visible departure only at the lowest fields (P-5). Near-quadratic MR is the known behaviour [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** The log-log plot shows the stated dependence.

### B-05: Mobility parameter 70 m2/Vs

**Claim (verbatim).** "fitting it to 𝜇2 𝐵2 (red dashed line) yields a value for the mobility parameter 𝜇 of 70 T-1" (p.2)

**Internal evidence.** (70 x 13)^2 = 8.3e5; with rho0 = 0.040 the fit would give 3.3e4 uOhm cm at 13 T, but the drawn dashed line reaches about 3.9e4. Fig. S7.1 gives mu = 107.59 for JC2943 S03 with RRR 12418, whereas Fig. 1e plots a point near (12400, 70) and no point near mu = 108 (its highest is about 91). At mu = 107.59 the MR at 13 T would be about 2e6, if quadratic; S7.1 shows that curve only to about 8 T. Fit range and uncertainty are not given.

**Literature.** mu_avg = sqrt(MR)/B is the usual estimate for a compensated metal [C-004].

**Alternatives.** S7.1 may use a different field or formula for some samples; not stated.

**Standard practice.** One value per sample with fit range (P-3, P-16).

**Strongest reading.** mu_avg of order 70 m2/Vs for the Fig. 1d crystal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e; Fig. S7.1
- **Would settle it:** A table of rho0, MR at a common field and mu for every crystal.
- **Summary:** The value is of the right size, but the fit line, rho0 and the per-sample values in S7.1 and Fig. 1e do not all agree.

### B-06: Quantum mobility about 3000 cm2/Vs, similar to flux-grown

**Claim (verbatim).** "estimating the quantum mobility from the lowest magnetic field where Shubnikov-de Haas (SdH) oscillations are visible (about 3 T) gives only ~0.3 T-1 = 3000 cm2V-1s-1, similar to that for flux-grown crystals1." (p.2)

**Internal evidence.** Unit conversion is right. Fig. S7.5 LK values are 0.1-0.6 m2/Vs (1000-6000), consistent.

**Literature.** Ref. 1 shows SdH oscillations that "become visible by 6 T" and extracts no quantum mobility [C-013]. By the same onset rule that is about 1700 cm2/Vs, on different samples and noise floor.

**Alternatives.** The onset field depends on signal-to-noise.

**Standard practice.** Compare LK values obtained the same way.

**Strongest reading.** Quantum mobility of a few thousand cm2/Vs, of the same order as in earlier crystals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2, Fig. S7.5; C-013
- **Would settle it:** A Dingle analysis of a flux-grown crystal under the same conditions.
- **Summary:** The estimate stands; the cited paper gives no quantum mobility to compare with.

### B-07: Large mobility ratio is precedented

**Check.** Liang et al. report a transport lifetime 1e4 times the quantum lifetime in Cd3As2 [C-014].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-014
- **Summary:** The cited semimetal shows a far larger ratio.

### B-08: Quantum mobility independent of transport mobility

**Claim (verbatim).** "the quantum mobility remains nearly constant across crystals spanning a wide range of transport mobilities (SI7), implying that the two are limited by distinct scattering mechanisms." (p.2)

**Internal evidence.** Fig. S7.5: eight crystals, four pockets, no trend of mu_q with mu over roughly a factor of several in mu; effective masses are steady. No error bars; scatter in mu_q is about ±25%.

**Literature.** Forward- versus large-angle weighting is standard [C-014].

**Alternatives.** Field inhomogeneity or FFT-filtering limits on mu_q would also make it constant; these are not discussed.

**Standard practice.** Uncertainties on mu_q and an instrumental check (P-16).

**Strongest reading.** Whatever limits mu_q does not track what limits the transport mobility in these crystals.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7.5
- **Summary:** The plotted data show no correlation, which is what the statement says.

### B-09: Most crystals exceed previous record

**Check.** In Fig. 1e all but about six of the visible points exceed the black square in both mu and RRR or at least in one; the large majority exceed it in mu. Scatter is visible. The black square matches Aharon-Steinberg's values in order of magnitude [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Summary:** Read directly from the plot.

### B-10: Number of crystals

**Claim (verbatim).** "We characterized 30 HFT-grown WTe2 crystals from four batches" (p.2)

**Internal evidence.** SI7 says 32 samples and Fig. S7.1 has 32 panels. JC3075 S1 and JC3075 S3 carry identical labels (RRR = 4998, mu = 60.99). Fig. 1e shows 31 distinguishable points.

**Literature.** Not applicable.

**Alternatives.** A duplicated entry, a relabelled sample, or an identical pair by chance (unlikely at four and two-decimal agreement).

**Standard practice.** A sample table (P-3, P-6, P-14).

**Strongest reading.** About thirty crystals from four batches.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2; SI7; Fig. S7.1
- **Would settle it:** Raw files for JC3075 S1 and S3.
- **Summary:** The count is 30 in the text and 32 in the SI, and two SI entries carry identical values.

### B-11: MR alone probes bulk mobility

**Claim (verbatim).** "Therefore, the MR solely serves as a good probe to characterize WTe2 mobility in the bulk." (SI7)

**Internal evidence.** One crystal (JC2943 S4): two-band mu_e = 570536, mu_h = 578322 cm2/Vs, sqrt(MR)/B = 568800; densities differ by 0.025%. The fits shown span a few tesla. The printed rho_xx formula lacks a square on (n_h - n_e) in the denominator.

**Literature.** Standard two-band result for compensation.

**Alternatives.** In less pure or less compensated crystals sqrt(MR)/B is not the mobility.

**Standard practice.** Show the agreement across several crystals (P-14).

**Strongest reading.** For nearly compensated crystals like the one fitted, sqrt(MR)/B approximates the mean mobility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI7, Fig. S7.2
- **Would settle it:** Two-band fits with Hall data for several crystals spanning the mobility range.
- **Summary:** Shown for one compensated crystal.

## Group B summary
- Verdicts: 5 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
