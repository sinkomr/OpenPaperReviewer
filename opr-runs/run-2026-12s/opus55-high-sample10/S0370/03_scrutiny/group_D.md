# Group D: ac susceptibility and glassy dynamics

Passages re-read: pp. 7–9 (Sec. III D), Eqs. (6)–(11), Fig. 5(a–d) cropped at 300 dpi, Table I, Conclusion.

Values read from Fig. 5(d) (±0.02 in both axes) and used in the recomputations below: plotted abscissa x = 5.77, 5.20, 4.88, 4.72, 4.19, 3.93, against Tf = 72.55, 72.70, 72.83, 72.93, 73.27, 73.42 K, for ν = 97, 371, 771, 1111, 3771, 6771 Hz respectively. The recomputations are calculations, done with a short script on these readings.

### D-01: χ″ peak shifts up with frequency, amplitude falls

**Check.** In Fig. 5(b) the drawn χ″ curves peak at ≈ 73.4 ± 0.3 K (97 Hz) and ≈ 74.2 ± 0.3 K (6771 Hz), and peak heights fall from ≈ 16.6 to ≈ 10.3 × 10⁻⁶ emu/Oe. The shift (≈ 0.8 K) is smaller than the 1 K step between data points, so peak positions come from the drawn curves. The trend is still visible in the raw points at 74 and 75 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The χ″ peak moves up by ≈ 0.8 K over 1.84 decades as its height falls.

### D-02: peak at ≈ 72.5 K

**Claim (verbatim).** "A significant peak is noted at approximately 72.5 K, as illustrated in [Fig. 5(b)], aligning with the dc-magnetization investigations." (p. 8)

**Internal evidence.** The χ″ maxima in Fig. 5(b) lie at ≈ 73.4–74.2 K, while the Tf values plotted in Fig. 5(d) run from 72.55 to 73.42 K. The 72.5 K in the text and Table I equals the lowest-frequency Tf of Fig. 5(d), which is ≈ 0.9 K below the peak visible in Fig. 5(b), more than the reading uncertainty (±0.3 K). How Tf was taken from the data is not stated (P-15). The dc split at ≈ 72 K (C-01) agrees with either value.

**Literature.** Not needed.

**Alternatives.** Tf may come from χ′ or a different smoothing; not stated.

**Standard practice.** Define Tf (for example the χ′ inflection or the χ″ maximum) and give its uncertainty (P-20).

**Strongest reading.** A dissipative peak lies at 73–74 K, within about 1 K of the dc irreversibility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b), Fig. 5(d), Table I
- **Would settle it:** The definition of Tf and the Tf values with uncertainties for each frequency.
- **Summary:** The χ″ peaks in Fig. 5(b) are ≈ 0.9 K above the 72.5 K quoted and the Tf of Fig. 5(d).

### D-03: Mydosh S = 0.006

**Check.** From Fig. 5(d): S = (73.42 − 72.55)/[72.55 × log10(6771/97)] = 0.0065. From the Fig. 5(b) peaks: 0.8/(73.4 × 1.84) ≈ 0.006. Both agree with 0.006 (calculation). Because ΔTf (≈ 0.9 K) is comparable to the 1 K step, S carries an unstated uncertainty of perhaps 30%. That does not change its order of magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** S recomputes to 0.0065 from Fig. 5(d) and ≈ 0.006 from Fig. 5(b).

### D-04: S places it at the canonical/cluster boundary

**Claim (verbatim).** "...situating it at the boundary between canonical spin-glass and cluster-glass phases [30, 48–50]." (p. 8)

**Internal evidence.** The paper quotes 0.004–0.08 for spin glasses (p. 8). S = 0.006 sits at the low end of that range.

**Literature.** Bag et al. [34] list canonical AuMn (0.0045) and CuMn (0.005), and a cluster spin glass at 0.017 [C-005]. Gupta et al. [12] give ≈ 0.001 for canonical and ≈ 0.01 for cluster glasses [C-001]. Topping & Blundell give 0.001–0.08 for spin glasses [C-003]. By [34], 0.006 is essentially canonical; by [12], it is between the two.

**Alternatives.** Small frequency shifts also occur for dissipation in an ordered ferromagnet (domain-wall dynamics); this is not excluded (D-11).

**Standard practice.** Compare with tabulated values (P-20); done loosely.

**Strongest reading.** S is small, near canonical spin-glass values. It does not by itself indicate clusters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-001; paper: p. 8
- **Would settle it:** Frequency-dependent data over a wider range (e.g. 0.1 Hz to 10 kHz) with defined Tf.
- **Summary:** S = 0.006 matches canonical values (CuMn 0.005) as closely as any boundary.

### D-05: zν′ = 2.17 ± 0.84, τ0 ≈ 10⁻⁹ s

**Claim (verbatim).** "As illustrated in Fig. 5(c), the analysis of the experimental data results in zν ′ = 2.17 ± 0.84 and τ0 ≈ 10−9 s." (p. 8)

**Internal evidence.** The paper states Tg ≈ 71.7 K (p. 8). The plotted log τ values match τ = 1/(2πν) (−2.79 to −4.63), not "τ = 2π/ν" as written. The Fig. 5(c) abscissa runs from −2.69 to −1.85. Recomputing log10[(Tf − Tg)/Tg] from the Fig. 5(d) Tf values (calculation):
- Tg = 71.7 K: abscissa −1.93 to −1.62; fit gives zν′ = 5.7 ± 0.3 and τ0 ≈ 1 × 10⁻¹⁴ s.
- Tg = 72.40 K: abscissa −2.68 to −1.85, which reproduces Fig. 5(c); fit gives zν′ = 2.17 and τ0 ≈ 3 × 10⁻⁹ s.
- Tg = 72.26 K (least residual): zν′ ≈ 3.0, τ0 ≈ 10⁻¹⁰ s.
- Tg = 72.45 K: zν′ = 1.8, τ0 ≈ 10⁻⁸ s.
The quoted values therefore come from Tg ≈ 72.4 K, not the stated 71.7 K. Over Tg = 71.7–72.45 K, τ0 moves by six decades. Tg sits only 0.15 K below the lowest Tf, inside the uncertainty of Tf itself (D-02).

**Literature.** Malinowski et al. fix Tg independently because of "the small number of the experimental points and the relatively large errors compared with the small change of Tf" [C-004]. Bag et al. give zν′ 4–12 for spin glasses [C-005]; 2.17 is below that range, which the paper does not discuss.

**Alternatives.** None needed; this is internal consistency.

**Standard practice.** Fix Tg independently or fit it with its uncertainty, and propagate it into τ0 and zν′ (P-4, P-16, P-21).

**Strongest reading.** A power law fits the six points for Tg between about 72.2 and 72.4 K; τ0 and zν′ are not determined to better than several decades and a factor of about 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8 (Tg ≈ 71.7 K), Fig. 5(c), Fig. 5(d); C-004
- **Would settle it:** A power-law fit with Tg as a free parameter, reporting the joint uncertainty of Tg, zν′ and τ0.
- **Summary:** With the stated Tg = 71.7 K the data give zν′ ≈ 5.7 and τ0 ≈ 10⁻¹⁴ s; 2.17 and 10⁻⁹ s need Tg ≈ 72.4 K.

### D-06: τ0 ≈ 10⁻⁹ s signifies interacting clusters

**Claim (verbatim).** "The derived τ0 ≃ 10−9 s thus signifies the existence of interacting spin clusters and implies considerable magnetic clustering within the system." (p. 8)

**Internal evidence.** τ0 ranges from 10⁻¹⁴ to 10⁻⁸ s over a 0.75 K range of Tg (D-05). Values of 10⁻¹⁴–10⁻¹² s, typical of single spins, are as consistent with these data as 10⁻⁹ s.

**Literature.** The canonical range quoted (10⁻¹⁰–10⁻¹³ s, [51, 52]) differs from that in [52] itself (10⁻¹²–10⁻¹⁴ s) [C-004]. The cluster-glass range 10⁻⁷–10⁻¹⁰ s [53, 54] matches Bag et al. [C-005].

**Alternatives.** Single-spin dynamics with a different Tg.

**Standard practice.** As D-05.

**Strongest reading.** τ0 is undetermined within at least 10⁻¹⁴–10⁻⁸ s; no inference about clusters follows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 5(c,d), p. 8; C-004
- **Would settle it:** As D-05, plus memory and aging tests that bear on clustering directly.
- **Summary:** τ0 depends on the choice of Tg over six decades, so it cannot identify clusters.

### D-07: Arrhenius fit unphysical

**Check.** Recomputing from the end points of Fig. 5(d) with τ = 1/(2πν) gives Ea/kB ≈ 2.6 × 10⁴ K and τ0 ≈ 10⁻¹⁵⁸ s (calculation), plainly unphysical. That agrees with the statement, although the plot is not shown. Topping & Blundell note that Arrhenius fits to spin glasses "invariably" give unphysical values [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed Arrhenius parameters (Ea/kB ≈ 26,000 K, τ0 ≈ 10⁻¹⁵⁸ s) are unphysical, as stated.

### D-08: Vogel–Fulcher Ea/kB = 0.49 K, T0 = 75 K

**Claim (verbatim).** "From the linear fit, the parameters are found to be Ea /kB = 0.49 ± 0.07 K and T0 = 75 ± 0.6 K." (p. 9)

**Internal evidence.** Fig. 5(d) labels its abscissa 1/log(ν0/ν), but the plotted values (3.93–5.77) span exactly log10(6771/97) = 1.84. Adding log10ν to each gives 7.76–7.77 for all six points, so the abscissa is log10(ν0/ν) with ν0 ≈ 5.8 × 10⁷ Hz, not its reciprocal (calculation). A straight-line fit of Tf against this abscissa gives slope −0.491 ± 0.048 K and intercept 75.30 K, which are the quoted "0.49" and "75". So the quoted parameters are the slope and intercept of Tf against log10(ν0/ν), not Eq. (11). T0 = 75 K lies above every Tf (72.55–73.42 K), so Tf − T0 < 0 in Eq. (10), and the law would then describe dynamics that speed up on cooling. Fitting Eq. (11) as written to the same points gives Ea/kB ≈ 26 ± 1 K and T0 ≈ 70.6 K for ν0 = 5.8 × 10⁷ Hz, and Ea/kB ≈ 41 ± 2 K and T0 ≈ 70.0 K for ν0 = 10⁹ Hz.

**Literature.** Topping & Blundell give the VF form, with T0 an interaction temperature reached from above [C-003]. Malinowski et al. and Bag et al. both report T0 below Tf [C-004, C-005].

**Alternatives.** None; this is an error in the analysis as presented.

**Standard practice.** Fit Tf against 1/ln(ν0/ν) and check T0 < Tf (P-22).

**Strongest reading.** The data are consistent with a VF law with T0 ≈ 70 K and Ea/kB of a few tens of kelvin; the quoted values are not VF parameters.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(d), Eqs. (10)–(11), p. 9; C-003
- **Would settle it:** Refitting Tf against 1/ln(ν0/ν) as in Eq. (11) and reporting Ea/kB and T0 with uncertainties.
- **Summary:** 0.49 K and 75 K are the slope and intercept of Tf vs log(ν0/ν); a true VF fit gives T0 ≈ 70 K, Ea/kB ≈ 26–41 K.

### D-09: T0 ≈ 150 Ea/kB, strong interaction regime

**Claim (verbatim).** "In the present case, T0 is approximately ∼ 150Ea /kB , placing the system in the strong interaction regime and suggesting significant coupling among spin clusters [55]." (p. 9)

**Internal evidence.** 75/0.49 = 153, so the arithmetic follows from D-08, but D-08 is wrong. With the recomputed VF values T0/(Ea/kB) ≈ 1.7–2.7: T0 is still larger than Ea/kB, but by a factor of about 2, not 150. By the paper's own criterion that is an intermediate case, not "T0 ≫ Ea/kB". Ref. [12] uses the inverse ratio, Ea/kBT0 (≈ 1 canonical, larger for cluster glasses) [C-001]. The recomputed Ea/kBT0 ≈ 0.4–0.6 would not indicate a cluster glass on that criterion.

**Literature.** [55] was reached as a record only [C-009].

**Alternatives.** Not applicable.

**Standard practice.** As D-08.

**Strongest reading.** T0 is comparable to Tf and about twice Ea/kB; nothing about strong cluster coupling follows unambiguously.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: p. 9; Fig. 5(d)
- **Would settle it:** Correct VF parameters with uncertainties (as D-08).
- **Summary:** The ratio of 150 rests on the misfit of D-08; corrected values give a ratio of about 2.

### D-10: Tholence value ≈ 0.002, consistent with cluster glasses

**Claim (verbatim).** "Further support is obtained from the Tholence criterion, (Tf −T0 )/T0 , which serves as a measure of glassiness [56]. The calculated value of ≃ 0.002 is consistent with those reported for cluster-glass systems [34, 56]." (p. 9)

**Internal evidence.** With the paper's own T0 = 75 K and Tf = 72.5 K, (Tf − T0)/T0 = −0.033, not 0.002; the quoted value cannot be obtained from the inputs given (calculation). With the recomputed VF T0 ≈ 70–70.6 K, (Tf − T0)/T0 ≈ 0.03–0.04.

**Literature.** Bag et al. report ≈ 0.06 for Cr0.5Fe0.5Ga and quote ≈ 0.076 for PrRhSn3, both cluster glasses [C-005]: some 30 times the paper's 0.002. [56] was reached as a record only [C-010].

**Alternatives.** Not applicable.

**Standard practice.** Recompute from stated T0 and Tf (P-13).

**Strongest reading.** A Tholence ratio of ≈ 0.03–0.04 follows from a corrected VF fit; it is not shown to classify the system.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9 (T0 = 75 K, Tf = 72.5 K); C-005
- **Would settle it:** The Tholence ratio from a correct VF fit, compared with tabulated canonical and cluster values.
- **Summary:** The paper's own T0 and Tf give −0.033, and cited cluster glasses have ≈ 0.06–0.08, not 0.002.

### D-11: classified as a cluster glass

**Claim (verbatim).** "Based on this comprehensive analysis, FeRuMnGe can be classified as a cluster glass system." (p. 9)

**Internal evidence.** The supporting pieces are as follows. S ≈ 0.006 is near canonical values (D-04). τ0 depends on Tg over six decades (D-05, D-06). The VF parameters and Tholence value are mis-derived (D-08–D-10). The Arrhenius law fails (D-07, an indicator of interacting entities). What remains is a weakly frequency-dependent χ″ peak in the ferromagnetic state, with a step rather than a cusp in χ′ (Fig. 5a, ≈ 2.4 to ≈ 6.2 × 10⁻⁴ emu/Oe from 60 to 76 K).

**Literature.** Glass identification normally adds memory, aging or AT-line tests, as done by Bag et al. [C-005]. Topping & Blundell note that re-entrant spin-glass states below a ferromagnetic transition may not be true spin glasses [C-003].

**Alternatives.** Domain-wall pinning or a spin reorientation inside the FM phase (a χ′ step persisting in dc data at 1 T, C-03); a canonical-like freezing of a minority of spins. None is excluded by a measurement (P-8, P-23).

**Standard practice.** Memory and rejuvenation, aging with tw, Tf(Hdc) (P-23); none done.

**Strongest reading.** Cooperative slow dynamics (non-Arrhenius) set in near 73–74 K within the ferromagnetic state; the cluster-glass classification is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, pp. 8–9; C-005; C-003
- **Would settle it:** A memory/rejuvenation and aging protocol below 72 K, with Tf measured versus dc field.
- **Summary:** The cluster-glass case rests on mis-derived VF and Tholence values and a Tg-dependent τ0, with no glass-specific test.

### D-12: power law and VF confirm cluster glass with strong inter-cluster interactions

**Claim (verbatim).** "Analysis using the critical power law and Vogel–Fulcher model yields a relaxation time of ∼ 10−9 s, confirming the cluster-glass nature of FeRuMnGe with strong inter-cluster interactions." (Conclusion, p. 12)

**Internal evidence.** τ0 ≈ 10⁻⁹ s comes only from a Tg of ≈ 72.4 K, not the stated 71.7 K (D-05), and is not robust (D-06). The VF analysis gives no τ0 of its own: ν0 is taken from the power law (p. 9). Its reported parameters are the slope and intercept of the wrong abscissa, with T0 above Tf (D-08). The "strong inter-cluster interactions" rest on T0 ≈ 150 Ea/kB (D-09), which does not survive a correct fit.

**Literature.** VF form [C-003]; Tg handling [C-004]; Tholence and glass tests [C-005].

**Alternatives.** As D-11.

**Standard practice.** As D-05, D-08, D-11 (P-21, P-22, P-23).

**Strongest reading.** The ac data show a weakly frequency-dependent dissipation peak (S ≈ 0.006) that fails Arrhenius and can be fitted by a power law or a VF law with T0 ≈ 70 K. That is consistent with cooperative glass-like freezing. Neither τ0 ≈ 10⁻⁹ s, nor a cluster-glass identification, nor strong inter-cluster coupling is established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(c,d), pp. 8–9, Conclusion; C-003; C-004
- **Would settle it:** A refit of Tf(ν) with Tg free and the VF law in its stated form, plus memory and aging measurements.
- **Summary:** The ac data show glass-like slow dynamics, but τ0 depends on Tg and the VF numbers that carry "strong interactions" are misfits.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-08, D-11, D-12
- Registry changes made in this phase: none
