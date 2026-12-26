# Phase 3: Group C (Cryogenic tunneling)

### C-01: Junctions show S-I-S tunneling

**Claim (verbatim).** "All devices demonstrate electrical tunneling behavior that is characteristic of unshunted S-I-S junctions" (p. 8; Fig. 5a,d)

**Internal evidence.** Fig. 5a,d shows, for all four curves, a zero-voltage branch, hysteresis, a sharp rise at 1.0–1.4 mV and a linear branch above it. Sub-gap current is small (C-03). The gap feature closes with temperature (Fig. 5b,e).

**Literature.** No outside source is needed for the identification of a gap-edge rise as quasiparticle tunneling.

**Alternatives.** A metallic pinhole would give a shunted, non-hysteretic curve with large sub-gap current; the data exclude that as the main path.

**Standard practice.** Four devices are shown, two per seed; the number tested is not stated (P-7). The resistance temperature dependence is not shown (P-13), which is optional here given the gap structure.

**Strongest reading.** The junctions measured are S-I-S tunnel junctions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Hysteresis and sharp sum-gap rise appear in all curves shown.

### C-02: Alpha-Ta carries the gap

**Check.** The Nb-seeded value of 1.42 mV matches the bulk 1.40 ± 0.05 mV [C-002]. The TaNx value of 1.07 mV is 76% of bulk, and a Nb layer (higher Tc) beside the barrier could raise the Nb-seeded gap, as the paper itself notes for the proximity effect (p. 10). The agreement therefore does not show which layers set the gap, above all for TaNx.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 8, 10; C-002
- **Would settle it:** Junctions with different buffer and re-seed thicknesses.
- **Summary:** Matches bulk for Nb seed only; proximity layers are not separated.

### C-03: Sub-gap to normal resistance ratios

**Claim (verbatim).** "for the Nb-seeded junctions studied in this work we observe an average 𝑅𝑠𝑔 /𝑅𝑁 of 42.5, while the TaNx-seeded junctions exhibit an average 𝑅𝑠𝑔 /𝑅𝑁 of 15.2." (p. 8)

**Internal evidence.** Current at 0.8 mV and V/I at 2 mV digitized from Fig. 5a,d give ratios of about 45 and 59 (Nb, 18 and 20 s) and 12 and 19 (TaNx). These agree with the stated averages of 42.5 and 15.2 within the reading precision of currents of 0.02–0.1 μA.

**Literature.** Face and Prober report very small sub-gap leakage for Ta-base junctions with Pb-alloy counterelectrodes [C-007]; the abstract gives no number to compare.

**Alternatives.** 0.8 mV is 0.56 of the Nb-seeded sum gap but 0.75 of the TaNx one, so the fixed voltage puts TaNx nearer its gap edge and may enlarge the contrast.

**Standard practice.** The number of devices in each average and their scatter are not given (P-3, P-7).

**Strongest reading.** For the devices shown, the Nb-seeded junctions leak less than the TaNx-seeded ones.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,d
- **Summary:** Digitized curves reproduce the stated ratios approximately.

### C-04: Gap-edge widths

**Check.** The 0.25 K curves of Fig. 5a,d rise more sharply than the 2 K curves, and sharper for Nb than TaNx. The widths are consistent with the plots; the point spacing limits a 0.04 mV width and no uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Curves show the stated sharpening.

### C-05: BCS-like fits to the gap

**Claim (verbatim).** "we find that such two-parameter fits of the sum-gap voltages provide an excellent description of both the Nb and TaNx data sets" (p. 10; Fig. 5c,f)

**Internal evidence.** The fit lines of Fig. 5c,f pass through the data from 2.0 to 4.0 K (Nb) and 2.0 to 3.5 K (TaNx) and reach 1.42 and 1.07 mV. The fitted Tc is not reported; the curves end near 4.66 K and 4.20 K (digitized). The Nb value is above the film Tc of 4.30 K and above bulk α-Ta, 4.48 K. With fitted Tc, 2Δ/kBTc = 1.42/(0.086173 × 4.66) = 3.54 (Nb) and 1.07/(0.086173 × 4.20) = 2.96 (TaNx), so the Nb fit does not give the ratio above 3.53 that motivated freeing Δ(0).

**Literature.** The interpolation form is cited to textbooks, a paper and a web forum; the forum was not opened.

**Alternatives.** A proximity layer of Nb (higher Tc) would raise the apparent Tc and change the temperature dependence, so a single BCS form need not apply.

**Standard practice.** Fit parameters with uncertainties are normally reported (P-2, P-3).

**Strongest reading.** The function describes the measured points and extrapolates close to the 0.25 K values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c,f; p. 10
- **Would settle it:** Report both fitted parameters with uncertainties and measure the device Tc.
- **Summary:** Fits follow the points, but the unreported Nb fit Tc is 4.66 K.

### C-06: Gap difference exceeds Tc difference

**Claim (verbatim).** "this difference in sum-gap voltages between the Nb-seeded and TaNx-seeded samples cannot be explained solely by the differences in Tc noted earlier" (p. 10; Supp. Fig. 4)

**Internal evidence.** Sum gaps differ by 1.07/1.42 = 0.75, film Tc by 4.05/4.30 = 0.94 (Supp. Fig. 4). Even with the fitted Tc ratio, 4.20/4.66 = 0.90, the gap difference is larger.

**Literature.** The proximity-effect reference was not opened; no verdict here depends on it.

**Alternatives.** Different device Tc from film Tc is covered by the fitted-Tc check.

**Standard practice.** Direct values from two seeds, measured at 0.25 K and by extrapolation (P-9).

**Strongest reading.** The difference in Tc does not account for the difference in sum gap. Its cause is left open by the paper.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5, Supp. Fig. 4
- **Summary:** Gap ratio 0.75 against Tc ratios of 0.90-0.94.

### C-07: Alpha-Ta gap above weak coupling

**Check.** Townsend and Sutton give 1.40 ± 0.05 meV [C-002], which with Tc = 4.48 K is 2Δ/kBTc = 3.63 ± 0.13, under one standard deviation above 3.53. The thin-film sources ([23], [50]) and the single-crystal description were not verified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; C-002
- **Would settle it:** Read the thin-film sources, or quote 2Δ/kBTc with uncertainty.
- **Summary:** The opened source puts the excess within its uncertainty.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-06
- Registry changes made in this phase: none
