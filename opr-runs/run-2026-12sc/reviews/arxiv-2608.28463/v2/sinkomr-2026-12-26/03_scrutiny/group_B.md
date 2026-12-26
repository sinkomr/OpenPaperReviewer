# Phase 3: Group B

### B-01: Loss tangents of Ge and etched stack

**Claim (verbatim).** "For the Ge substrate and the heterostructure etched down to the Ge0.75 Si0.25 virtual layer … we extract low-photon loss tangents δLP material of (199 ± 40) × 10−6 and (197 ± 29) × 10−6" (Sec. III A, Fig. 2(b))

**Internal evidence.** Recomputed from the CSV tables [C-008]: medians 6.715 (six Ge resonators) and 6.660 (five etched) minus 1.499, divided by 0.0262, give 199.1 and 197.0e-6, as quoted. The text calls these averages; means give 190 and 181e-6, within the stated uncertainties. The uncertainties are resonator-to-resonator standard deviations and omit participation (pillar height, permittivity).

**Literature.** A Ge-substrate heterostructure with Al resonators, from a study sharing this paper's heterostructure-growth co-authors, reports for its best resonator single-photon Qi about 49000 and about 20000 below one photon (total loss 2e-5 to 5e-5); its other resonators exceed Qi 1000 [C-003]. The paper's Table III gives 50 to 1000e-6 for it. Composition, metal and processing differ. So 2e-4 is not a floor for Ge-based material.

**Alternatives.** Surface oxide or surface conduction can carry much of the loss: HF lowers the Ge value to 82e-6 (B-11). The paper states that the metric contains bulk-like and surface-like loss.

**Standard practice.** Mean against median tested (P-7). Participation uncertainty not carried (P-2).

**Strongest reading.** As effective, surface-inclusive loss tangents of these chips the values are established.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-008
- **Summary:** Values reproduce from the data as effective, surface-inclusive loss tangents.

### B-02: Comparison with bulk silicon

**Claim (verbatim).** "The microwave losses observed in Ge are substantially higher than those reported for bulk float-zone Si, for which loss tangents as low as 0.01 × 10−6 have been measured [36]." (Sec. III A)

**Internal evidence.** The comparison is qualitative: 2e-4 against 1e-8.

**Literature.** [36] gives the 1.0e-8 bound for magnetic-Czochralski (MCZ) silicon in resonators, and quotes 1.9e-8 for float-zone silicon from another work [C-002]. The attribution of 0.01e-6 to float-zone silicon is wrong; the order of magnitude of the contrast is unchanged.

**Alternatives.** The Ge number is surface-inclusive and the Si number is a substrate bound, so the two are not the same quantity; the text mentions neither.

**Standard practice.** Compare like quantities (P-9).

**Strongest reading.** Effective loss of the Ge chips is far above the best substrate bounds for Si, about 2e-8 or lower.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III A; C-002
- **Would settle it:** Cite the value as MCZ, or cite a float-zone measurement.
- **Summary:** The cited 1e-8 is for Czochralski, not float-zone, silicon.

### B-03: Buffer and interfaces against bulk Ge

**Claim (verbatim).** "the strain-relaxed, composition-graded Ge0.75 Si0.25 virtual layer and interfaces within the heterostructure do not exhibit a substantially different loss tangent than bulk Ge at single-photon power at the present sensitivity." (Sec. III A)

**Internal evidence.** 199±40 (bare Ge) and 197±29 (QW etched). The difference is -2±49e-6 (quadrature of the paper's own uncertainties). The heterostructure holds 18 % of the target field energy (App. F 1 b; about 17 % after etching, from Fig. 8), the Ge substrate the rest. With tan(d_eff) = f tan(d_layer) + (1-f) tan(d_sub), the layer difference is Delta/f = -12±290e-6. At one standard deviation a layer with 2.4 times the substrate value would pass unnoticed; using standard errors of the mean (±22e-6 on the difference), about 1.7 times. The QW itself was removed, so the test concerns the graded layer, lower barrier, buffer and their interfaces.

**Literature.** The qualifier 'at the present sensitivity' is in the sentence. The intro ('exhibit similar properties') and Sec. IV ('comparable to those of the bare epi-ready commercial Ge substrate') drop it and give no number.

**Alternatives.** Both chips may be dominated by their own free surfaces, which differ (epi-ready polished Ge; RIE-etched SiGe). HF halves the bare-Ge value (Fig. 2b), so a large part of each number is surface loss that dilutes any layer signal further.

**Standard practice.** A layer-resolved statement needs a participation-weighted bound, or two spacings or surface preparations (P-2, P-9).

**Strongest reading.** No excess from the buried layers is detected; they are not shown to be as low-loss as Ge. Their loss tangent is bounded only at a few times the bulk value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III A, Fig. 2(b), Fig. 8, App. F 1 b
- **Would settle it:** Measure matched-surface chips with different buffer thickness, or vary pillar height and fit layer and surface loss separately, with an upper bound stated.
- **Summary:** Buried layers carry only 17 % weight, so similarity to Ge is bounded only to a factor of about two.

### B-04: On-chip total loss and material value

**Claim (verbatim).** "At low photon number (⟨n⟩ < 10), we measure a total loss of (208 ± 19) × 10−6 ." (Sec. III A)

**Internal evidence.** 208.3e-6 is the median of seven drive powers with n<10 of a single resonator (6.94 GHz, CPS_QW_etched.csv), and ±19 is the standard deviation of those seven points [C-008]. 208.3/0.939 = 222. The paper does not say that one resonator was measured beyond the singular 'a Nb coplanar strip resonator'.

**Literature.** A single-resonator loss can be uncertain by up to an order of magnitude [C-007].

**Alternatives.** Attributing all loss to the substrate assigns metal-substrate, metal-air and conductor loss to it, so 222e-6 is an upper value for the substrate.

**Standard practice.** Several resonators and the spread among them (P-11).

**Strongest reading.** One resonator on the etched stack shows 208e-6 total loss at low power.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III A, App. B 4; C-008; C-007
- **Would settle it:** Report the number of resonators and chips and their spread.
- **Summary:** One resonator; the ±19 is scatter over drive power, not a sample uncertainty.

### B-05: On-chip and flip-chip agreement

**Claim (verbatim).** "This value is 10% higher than the flip-chip result, demonstrating good agreement between the two measurement approaches." (Sec. III A; Abstract sentence 3)

**Internal evidence.** 222±20 against 197±29 is 13 % higher (11 % against the bare-Ge 199; 23 % against the mean-based 181), not 10 %. The on-chip side is one resonator, and ±20 is its power-to-power scatter (B-04, [C-008]). The abstract speaks of 'resonators' and 'materials'; one material (etched stack) was checked with one design.

**Literature.** One resonator can be far from typical [C-007].

**Alternatives.** The surfaces are not matched: the on-chip chip had a 15 s buffered oxide etch before Nb sputtering and chlorine plasma etching (App. B 4); the flip-chip 'QW etched' chip had neither. The paper's own data show that HF treatment changes this loss by about a factor of two (Fig. 2b). Agreement could then arise from two different effects offsetting: lower dielectric loss on the treated or re-etched surfaces and added interface loss. Nothing in the paper excludes this.

**Standard practice.** A cross-check of a new method normally uses several resonators on chips with the same surface history (P-8, P-13).

**Strongest reading.** One on-chip resonator gives an effective substrate loss within about 15 % of the flip-chip value, a consistency check in order of magnitude.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract, Sec. III A, App. B 4; C-008; C-007
- **Would settle it:** Several on-chip resonators on two or more chips, and flip-chip measurement of a sister chip given the same etch sequence.
- **Summary:** The cross-check is one resonator on a chip with a different surface history.

### B-06: Extra on-chip loss from fabrication

**Claim (verbatim).** "The additional loss seen by the on-chip resonator measurements further suggests that, in our device, fabrication effects and metal-substrate interfaces could cause additional microwave losses" (Sec. III A)

**Internal evidence.** The difference is 25±35e-6 (quadrature), below one standard deviation, with the on-chip uncertainty understating resonator spread.

**Literature.** No external source needed.

**Alternatives.** Resonator-to-resonator scatter and the surface mismatch of B-05 explain a difference of this size.

**Standard practice.** A difference is attributed to a cause after it is resolved (P-5).

**Strongest reading.** The data do not resolve any additional loss.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III A, Fig. 2(b); C-008
- **Would settle it:** As for B-05.
- **Summary:** The 25e-6 difference is inside the uncertainties.

### B-07: No large fabrication loss

**Claim (verbatim).** "confirming that no large additional fabrication-associated loss is resolved." (Sec. IV)

**Internal evidence.** Rests on the single-resonator comparison of B-05.

**Literature.** Single-resonator values can differ strongly [C-007].

**Alternatives.** If the oxide etch before sputtering lowers the dielectric loss by a factor like that of HF treatment (about two), fabrication could have added a comparable amount and still give the observed agreement.

**Standard practice.** Matched controls (P-8).

**Strongest reading.** No excess is resolved between these two samples, which is what the sentence says; Sec. III A also says fabrication 'could cause additional microwave losses'. 'Confirming' is too strong: a contribution of order 100e-6 is not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, App. B 4, Fig. 2(b)
- **Would settle it:** As for B-05.
- **Summary:** A non-detection, but 'confirming' is too strong given one resonator and mismatched surfaces.

### B-08: As-grown heterostructure loss

**Claim (verbatim).** "We found an apparent material loss tangent δLP material = (678±457)×10−6 , such that the mean loss is about three times higher than that of pure Ge and the QW-etched heterostructure." (Sec. III A)

**Internal evidence.** Three resonators give 41.9, 19.3 and 14.6e-6 [C-008]. The quoted 678 uses the median; the text says 'mean', and the mean gives 904e-6, or 4.7 times the Ge value instead of 3.4.

**Literature.** No external source needed.

**Alternatives.** Residual conduction, as the paper proposes, or surface loss.

**Standard practice.** Central value and sample size stated (P-7, P-11).

**Strongest reading.** The as-grown stack is several times lossier than Ge; the factor is poorly determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a, b); C-008
- **Would settle it:** Label the statistic and give n.
- **Summary:** Median reported as mean, from three widely spread resonators.

### B-09: HF suppresses conduction

**Check.** App. C describes lock-in Hall-bar tests at 1.6 K with consistent outcomes but gives no resistance, number of samples or curves. The narrower statement that the authors observed conduction before and none after HF is what is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. C
- **Would settle it:** Sheet resistance before and after HF, with n.
- **Summary:** Reported without values or sample count.

### B-10: HF-treated stack comparable to Ge

**Check.** 102±54 and 82±51e-6 overlap (recomputed [C-008]). App. B 5 names the 'SiGe virtual layer substrate' as HF-treated, against the text and labels; the sample identity should be fixed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two HF-treated values agree within large uncertainties.

### B-11: Factor of two from HF

**Claim (verbatim).** "HF treatment of both the Ge and Ge/SiGe QW heterostructures reduces δLP by about a factor of 2 and reduces δHP by an even larger factor." (Sec. III A)

**Internal evidence.** Raw sensor medians [C-008]: Ge LP 6.72 to 3.65 (1.8), HP 6.35 to 1.83 (3.5). Heterostructure: etched to HF-QW LP 6.66 to 4.18 (1.6), HP 4.55 to 1.16 (3.9); as-grown to HF-QW LP 19.3 to 4.18 (4.6), HP 18.4 to 1.16 (16). After baseline subtraction the LP ratios are 2.4 (Ge), 1.9 (etched to HF) and 6.6 (as-grown to HF).

**Literature.** No external source needed.

**Alternatives.** The factor near two for the stack compares a different sample (etched) with the HF-treated one.

**Standard practice.** Name the pair compared (P-10).

**Strongest reading.** HF lowers Ge loss by about two; relative to the as-grown stack the reduction is much larger, and the factor two holds only against the etched stack.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a-d); C-008
- **Would settle it:** State which samples form each ratio.
- **Summary:** For the heterostructure the factor two compares different samples.

### B-12: Power-independent losses from carriers

**Claim (verbatim).** "This suggests that both target materials host significant power-independent losses, such as accumulated carriers that conduct at low temperature, and that this source of loss is reduced by HF" (Sec. III A)

**Internal evidence.** The high-power loss falls by more than the low-power loss on HF treatment (Fig. 2c, d), so a part that does not saturate is removed.

**Literature.** No external source needed.

**Alternatives.** Carriers are one cause; a slowly saturating TLS population or other surface-film loss are others. Conductance was tested only on the heterostructure, not on Ge (App. C).

**Standard practice.** A conductance test on the Ge chip and a TLS-model fit (P-5).

**Strongest reading.** HF removes a high-power-resistant loss from both; its nature on Ge is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c, d), App. C
- **Would settle it:** Low-temperature surface conductance of Ge before and after HF.
- **Summary:** Carrier origin is untested for the Ge chip.

### B-13: TLS concentration and power dependence

**Claim (verbatim).** "This might be due to a relatively low concentration of two-level systems (TLSs) intrinsically present in the epi-ready commercial Ge substrate, whereas the strain-relaxing composition grading of SiGe … may result in a higher concentration of TLSs." (Sec. III A)

**Internal evidence.** Fig. 2(c, d) show different curvature. No TLS fit is given.

**Literature.** No external source needed.

**Alternatives.** A power-independent background that flattens the Ge curve, different saturation powers or surface treatments give the same shapes.

**Standard practice.** Fit a TLS plus background model (P-5).

**Strongest reading.** A hypothesis; the curves do not establish TLS concentrations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c, d)
- **Would settle it:** TLS-model fits separating filled-fraction times loss tangent from background.
- **Summary:** Offered as a possibility with no fit or test.

### B-14: Corroboration of the grading advantage

**Claim (verbatim).** "lower microwave losses have also been observed in heterostructures that avoid such a strain-relaxed Ge starting layer through forward composition grading [12]. This is further corroborated by our measurements" (Sec. IV)

**Internal evidence.** The paper measured no forward-graded or Si-based stack. Its own values (about 2e-4 effective) lie inside the ranges Table III lists for [12] (132 to 608, 224 to 575 and 100 to 370e-6), so they show no advantage over it.

**Literature.** [12] reports Al resonators on forward-graded Si-based stacks with Qi of about 7000 near one photon [C-005]. A Ge-substrate stack reports total loss of 2e-5 to 5e-5 for its best resonator only, with others up to about 1e-3 [C-003].

**Alternatives.** Differences between laboratories in surfaces, metal and geometry dominate such cross-work comparisons.

**Standard practice.** Conclusions should follow from measured comparisons (P-9).

**Strongest reading.** 'This' may mean only that avoiding a relaxed Ge starting layer costs no excess loss here (B-03); that does not show lower loss than other growth strategies. Sec. IV itself says a consistent comparison with the other heterostructures is future work, so the sentence needs removal or a caveat and no conclusion rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, Table III; C-005; C-003
- **Would settle it:** Flip-chip measurement of forward- and reverse-graded Si-based stacks with matched surfaces.
- **Summary:** No other stack type was measured, and the paper's values are not below the cited ones.

## Group B summary

- Verdicts: 2 Supported, 9 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: splits or merges, or none: none
