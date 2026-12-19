# Group C: Thickness dependence and comparison with other polymorphs

### C-01: k rises from 1.83 to 2.26 W/m·K between 159 and 689 nm

**Claim (verbatim).** "The thermal conductivity increases from 1.83 +0.19 −0.18 W/m·K to 2.26 +0.35 −0.40 W/m·K as the thicknesses increase from 159 nm to 689 nm." (Abstract; p. 3; Figs. 2c, 3)

**Internal evidence.** Fig. 2(c) shows phase-vs-frequency data with fits for the six films; the curves are well separated and ordered by thickness. Values read from Fig. 3 (±0.05) are 1.82 (159 nm) and 2.26 (689 nm), and the upper error-bar ends read 2.01 and 2.60, in agreement with 1.83 + 0.19 = 2.02 and 2.26 + 0.35 = 2.61. The numbers are the same in the abstract, p. 3 and p. 5. The quoted values are medians of Bayesian posteriors with 5th–95th percentile limits (p. 3). They are the effective k of the κ plus transition region (B-04), which the abstract does not say. The 90% intervals of the two end films, 1.65–2.02 and 1.86–2.61, overlap (C-02 examines the trend).

**Literature.** None needed for the numbers.

**Alternatives.** The medians as such are reported measurements; the alternatives matter for what the numbers mean (series resistance, transition layer, B-04, C-02).

**Standard practice.** Repeat measurements and thickness uncertainty are not described in the main text (P-18, P-25); the SI Table S1 may hold the latter.

**Strongest reading.** The posterior medians for the effective k of the layered region are 1.83 and 2.26 W/m·K at 159 and 689 nm, with 90% intervals as stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two medians and intervals are as read from Fig. 3; they are effective values, and the increase they describe is examined in C-02.

### C-02: Size dependence present but weaker than in β and γ

**Claim (verbatim).** "The size dependence in the thermal conductivity of κ-Ga2 O3 is present ... but less prominent than β - and γ-Ga2 O3 ." (p. 3; Abstract "This weak thickness dependence")

**Internal evidence.** The six read medians are 1.82, 1.82, 1.90, 1.97, 2.22, 2.26 W/m·K (159–689 nm), with 90% half-widths of 0.18–0.40. With σ = half-width/1.645 and independent errors, a constant fit gives 1.92 ± 0.06 with χ² = 6.6 for 5 degrees of freedom (p ≈ 0.25): the six values are consistent with no thickness dependence. A weighted fit of k against ln L gives 0.26 ± 0.11 W/m·K per e-fold of thickness (2.3σ). Errors shared by all films (r_spot, C) cancel in a trend, so it is likely more significant; the paper gives no test. k(689)/k(159) is 1.23 (90% range about 1.0–1.5).

**Confound (calculation).** A thickness-independent series resistance R_s (G23 and any excess of the 20–60 nm transition layer [C-003], A-06) inside k_eff leaves a film-only k = L/(L/k_eff − R_s). With R_s in 10^−9 m²K/W:

| R_s | 0 | 5 | 10 | 20 |
|---|---|---|---|---|
| k(159 nm) | 1.83 | 1.94 | 2.07 | 2.38 |
| k(689 nm) | 2.26 | 2.30 | 2.34 | 2.42 |
| ratio | 1.23 | 1.18 | 1.13 | 1.02 |

R_s of 3–10 is the G23 range of B-05 (assumed scale); 10–20 is possible with a transition layer of half the film's k. The increase could be partly or wholly a series term.

**Comparison with β and γ (calculation).** Log slope d ln k/d ln L: κ (this work) 0.14 ± 0.06; γ (Park) 0.25 (2.3 → 3.5, 75–404 nm); β (Song) 0.20 (6.3 → 10.8, 164–2500 nm); β (Park) ≈ 0.03 (read 5.0 → 5.1, 175–355 nm); β (Szwejkowski) scattered between 140 and 900 nm. The κ slope differs from γ by about 0.7σ and from Song's β by 0.9σ; Park's β is flatter.

**Literature.** [C-008] (abstract): γ films rise "from 2.3[−0.5/+0.9] to 3.5±0.7 W/m K for films with thicknesses of 75–404 nm", on MgAl2O4, not sapphire. [C-019] (abstract): Szwejkowski's β values are effective conductivities including the GaN interface.

**Authors' reply, and the answer.** The strongest reply from the paper: p. 3 itself calls the dependence weak and concedes the overlap with γ; the κ medians rise 24% against 52% for γ and 71% for Song's β (p. 1); common errors strengthen the trend; and p. 3 says G23 was separated per film (SI Sec. IV). The medians do rise less, so the narrower statement stands, but the slope differences are under 1σ, and the G23 separation was not supplied and is ill-conditioned on the main-text values (B-05). "Less prominent" is shown for medians only; Major kept.

**Strongest reading.** Between 159 and 689 nm the effective k varies by at most about 50% and by 23% in the medians; a rising trend is suggested (about 2σ) but is not distinguishable from constant at the intervals reported; the κ dependence is not shown weaker than all β and γ series.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Figs. 2(c), 3, p. 3; C-003; C-008; C-019
- **Would settle it:** the film-only k with interface resistance and its uncertainty for each film (SI Tables S6, S7), and more films in the 100–1000 nm range.
- **Summary:** The six values are consistent with no trend (χ² 6.6/5), series resistance can mimic part of it, and Park's β films are flatter.

### C-03: Weak thickness dependence means most intrinsic MFPs are short

**Claim (verbatim).** "This weak thickness dependence indicates that the majority of the intrinsic phonon mean free paths are smaller than the range of investigated film thicknesses." (Abstract; p. 4 "predominantly limited by intrinsically short phonon MFPs rather than phonon-boundary scattering")

**Internal evidence.** The measurement gives k(689)/k(159) = 1.23 (1.02–1.49, C-02), i.e. between 67% and 98% of k(689 nm) is already present at 159 nm. In the Matthiessen picture this means most of the heat is carried by phonons with effective MFP shorter than roughly the thinnest film. The paper's own curve (read) gives 1.87 at 159 nm, 2.35 at 689 nm and 2.50 at 1250 nm: 75% of the 1250 nm value at 159 nm, with the curve still rising. No MFP spectrum or accumulation function is shown in the main text. The adjective "intrinsic" is not tested: the measured k is 7–12% below the calculation (D-03) and the authors themselves cite defects and the transition layer (D-04).

**Literature.** The paper (p. 1) gives published calculated bulk values of 1 to 4 W/m·K; of the sources opened, [C-006] (abstract; machine-learned-potential molecular dynamics) gives 4.0 ± 0.1 W/m·K along [001], about twice the measured k at 689 nm; the other calculation abstracts opened give no κ value. The weak thickness dependence is also what a defect-limited film would show. The choice among published calculations decides whether the measured k is "intrinsic".

**Alternatives.** Defect, domain-boundary or transition-layer scattering (extrinsic) produces short effective MFPs and the same weak dependence; nothing in the paper separates them from intrinsic phonon-phonon scattering.

**Standard practice.** Intrinsic MFPs are established from an accumulation function, or from temperature dependence, or by comparison with a bulk or single-crystal value (P-7, P-11). None is given here.

**Authors' reply, and the answer.** The strongest reply from the paper: p. 1 uses "intrinsically long mean free paths" for those that boundary scattering removes, so on that usage the claim is only that boundary scattering matters little; and the calculation, with phonon-phonon and boundary scattering only, reproduces the data within about 7% (p. 4, Fig. 3) and rises only 26% from 159 to 689 nm. Answer: on the p. 1 usage the claim reduces to the narrower statement below, which stands. The agreement is with one of the published force-constant sets (1–4 W/m·K), which the data cannot tell from a larger bulk value with extrinsic scattering, and the accumulation function is not shown (SI Sec. S8). The reading as a property of the crystal (p. 5) is not established; Major follows the headline rule.

**Strongest reading.** Most of the heat in the 159–689 nm films is carried by phonons with effective (total) MFPs shorter than about 160 nm. Whether those short MFPs are intrinsic to κ-Ga2O3 or set by defects is not established by the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 3, p. 1, p. 4; C-006
- **Would settle it:** the calculated accumulation function of k vs MFP (SI Sec. S8) shown in the paper, and a bulk-like or single-crystal κ measurement for comparison.
- **Summary:** The data support short effective MFPs; "intrinsic" is not separated from defect scattering.

### C-04: κ lower than other polymorphs at comparable thickness

**Claim (verbatim).** "At comparable film thicknesses, the κ-Ga2 O3 films exhibit lower median values of cross-plane thermal conductivity than the other experimentally measured Ga2 O3 polymorphs." (p. 3; Abstract without "median")

**Internal evidence.** Fig. 3 (read): κ is 1.8–2.3 at 159–689 nm. γ (Park) is 2.5 (110 nm), 2.85 (175 nm), 3.2 (≈320 nm), 3.5 (404 nm): the 90% intervals overlap those of κ below about 200 nm (as the paper says) and are separate near 340–465 nm (κ upper end ≤ 2.24; γ at 404 nm about 2.8–4.2). β (Park) is 5.0–5.1 at 175 and 355 nm; β (Song) 6.1–6.8; β (Szwejkowski) 2.45 at ≈310 nm, with larger values elsewhere; α (Xiao, 55–140 nm) 6.5–13; α (Karim) 11.9 at 1.2 µm. The κ medians are lower than all of them at comparable thickness. The paper states the overlap with γ on p. 3; the abstract does not.

**Literature.** The other series are literature values the paper redraws [16, 17, 18, 21, 26]; the abstracts of [C-002], [C-008], [C-019] (ref 16), [C-018] (ref 17) and [C-020] (ref 21) were opened: they agree with the plotted ordering (e.g. α 11.9 ± 1.0 W/m·K [C-020]; β thickness dependence [C-019]) but give few of the plotted numbers; full texts were not opened.

**Alternatives.** The series differ in technique (FDTR, TDTR, Raman), substrate (γ on MgAl2O4 [C-008]), and film quality. The κ value is an effective value with transition layer and G23 (B-04), others may be similar or not.

**Standard practice.** A cross-polymorph comparison should state technique and substrate for each series (P-14); they are in the cited papers.

**Strongest reading.** The median κ values are below those of the other polymorphs' series at comparable thickness, with 90% overlap with γ at 159–198 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 3; C-002; C-008; C-019; C-020
- **Summary:** Fig. 3 supports lower medians (overlap with γ below ~200 nm is stated in the text).

### C-05: Consistent with first principles and the only prior measurements

**Check.** [22] [C-001] reports κ-Ga2O3 "significantly lower lattice thermal conductivity compared to β- and α-Ga2O3"; [26] [C-002] reports at ≈80 nm that α is "≈1.8 times and ≈3.0 times larger" than β and κ, so κ is the lowest of the three. Both agree with the sentence at abstract level. The κ points from [26] in Fig. 3 (read 3.3, 1.5, 3.0 W/m·K at 50, 65, 89 nm, intervals reaching about 1–5) are above this work's 159 nm median and above the paper's own curve at 50–89 nm (1.3–1.6) by up to a factor of two; their intervals include it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The abstracts of [22] and [26] agree that κ is lowest; full texts were not opened.

### C-06: No extensive prior κ measurements over a wide thickness range

**Check.** [26] [C-002] is the one prior κ measurement found (50–89 nm). A search on Crossref for measured κ- or ε-Ga2O3 thermal conductivity found nothing else; the search was short and cannot exclude other reports.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The only prior κ measurement found covers 50–89 nm; the search was limited.

### C-07: κ lowest among polymorphs, data and calculations

**Claim (verbatim).** "When compared with literature-reported data and first-principles calculations for α-, β -, and γ-Ga2 O3 , κ-Ga2 O3 exhibits the lowest thermal conductivity at comparable thicknesses" (p. 5)

**Check.** The data comparison is C-04. The calculation comparison is not shown in Fig. 3, and p. 3 itself notes a γ calculation at ≈0.12 W/m·K [ref 25; C-007 abstract: "0.1189 W/(m K)" for γ-Ga2O3], far below κ's 1.8–2.3. The paper calls it an outlier (the γ films it measured earlier are 2.3–3.5), which is reasonable, but the conclusion's sentence includes "first-principles calculations for γ" and so contradicts the cited calculation without saying so. The same source [C-007] puts γ ≪ κ in its ordering.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 and p. 5; C-007
- **Would settle it:** limit the conclusion's sentence to experimental data, or state the exception.
- **Summary:** True for the measured data; a cited γ calculation (~0.12 W/m·K) is lower and the conclusion does not say so.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate (C-01, C-04, C-05, C-06 Supported; C-02, C-03, C-07 Partially Supported)
- Claims that other groups depend on: C-01 (D-01, E-01, F-03), C-02 (C-03, E-04)
- Registry changes made in this phase: none
