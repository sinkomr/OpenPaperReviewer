# Scrutiny, group D: Thermal conductance

### D-01: quantity, Sec. 2.4, p.7

**Claim (verbatim).** "The directly bonded and annealed GaOSiC-A interface exhibited an ITC of 86 MW m-2 K-1" (Sec. 2.4, p.7; Fig. 4a)

**Internal evidence.** Only a bar in Fig. 4a. No TDTR trace for this sample. Methods say three or more locations, but no spread is given. Ga2O3 thickness, layer properties and fitted parameters are not stated.

**Literature.** TDTR needs the heat to reach the interface and the model inputs to be known [C-012]; see Topic 1.

**Alternatives.** Sensitivity and parameter correlation could move the value by large factors; unbonded patches would lower it.

**Standard practice.** Data, fit, sensitivity and uncertainty budget (P-2, P-12, P-13).

**Strongest reading.** The authors' fit for one directly bonded annealed stack gave 86; its reliability cannot be assessed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Sec. 4.5; C-012
- **Would settle it:** Layer thicknesses, all inputs, sensitivity curves and traces for this sample.
- **Summary:** A bare value: no curve, uncertainty, spread or model inputs.

### D-02: quantity, Abstract

**Claim (verbatim).** "The engineered interface raises the interfacial thermal conductance to 165 MW m-2 K-1" (Abstract; Sec. 2.4; Fig. 4b)

**Internal evidence.** 1/6.061 m² K GW⁻¹ = 165.0 MW m⁻² K⁻¹. With κ ≈ 11 W m⁻¹ K⁻¹ along [100] [C-004] and C ≈ 3.3e6 J m⁻³ K⁻¹ (recall), the thermal penetration depth sqrt(κ/(π f C)) at 1 MHz is ≈1.0 µm. The described process bonds whole wafers and states no thinning; TDTR cannot probe an interface under a substrate-thickness layer, so an unreported thinned layer must exist. TBR 6 m² K GW⁻¹ equals only ≈67 nm of Ga2O3. In Fig. 4b the data depart from the best fit at 1.5-2.5 ns by about as much as the −20% curve does.

**Literature.** Comparable work states about ±20% TDTR uncertainty on this interface [C-002].

**Alternatives.** Error in assumed κ, C or thickness absorbed into TBR.

**Standard practice.** Thickness, inputs, sensitivity, uncertainty, replicates (P-2, P-12, P-13).

**Strongest reading.** A fit to one trace gives about 165, with an uncertainty that is likely no better than ±20% (my judgement).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Sec. 4.5; C-012; C-002
- **Would settle it:** Ga2O3 thickness, fit inputs, sensitivity analysis and location-to-location values.
- **Summary:** One shown fit, no uncertainty, and the Ga2O3 thickness that decides whether TDTR can see the interface is missing.

### D-03: method, Sec. 2.4, p.8

**Claim (verbatim).** "Changing the TBR by ±20% from the best-fit value produced discernible deviations from the measured response, confirming that the TDTR signal was sensitive to the buried-interface resistance" (Sec. 2.4, p.8; Fig. 4b)

**Internal evidence.** The ±20% curves differ visibly below about 3 ns and merge later. Data lie below the best fit near 2 ns, near the −20% curve.

**Alternatives.** Correlation with other parameters can cancel the apparent sensitivity.

**Standard practice.** Sensitivity coefficients for all parameters and residuals (P-13).

**Strongest reading.** The signal depends on TBR at short delays.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Sensitivity coefficient plot and residuals.
- **Summary:** Curves separate only at short delays, and the data themselves stray from the best fit by a similar amount.

### D-04: comparison, Sec. 1, p.3

**Claim (verbatim).** "Time-domain thermoreflectance (TDTR) measurements give an ITC of ~165 MW m-2 K-1—the highest value reported for β-Ga2O3/SiC interfaces, which is a large improvement compared to the sample without the Si layer ~86 MW m-2 K-1." (Sec. 1, p.3; Conclusion; Fig. 4a)

**Internal evidence.** 165/86 = 1.92 (text: 91.8%). If each had ±20% independent error the ratio would be 1.9 ± 0.5. Shared systematic errors would cancel only if the two stacks have the same Ga2O3 thickness and properties, which is not stated.

**Alternatives.** Different Ga2O3 thickness, κ or bonded fraction between the two stacks.

**Standard practice.** Uncertainties and repeat wafers (P-2, P-11).

**Strongest reading.** The Si-assisted annealed sample fitted higher than the directly bonded annealed one, by roughly two.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Matched-thickness pairs, several wafers, full uncertainty.
- **Summary:** A factor of about two in single reported values without uncertainties; direction is plausible, size not established. Priority wording is judged in D-06.

### D-05: interpretation, Abstract

**Claim (verbatim).** "A nanoscale crystalline Si interlayer is designed and fabricated by wafer bonding to bridge the mismatched phonon states of β-Ga2O3 and SiC." (Abstract; Conclusion)

**Internal evidence.** The two annealed stacks differ in more than added modes: A has a 3.1 nm amorphous Ga-Si-O layer and tensile distortion; Si-A has a partly crystalline Si layer and less distortion (Sec. 2.2). Unannealed Si and P samples were imaged but no TDTR is reported for them; no thickness series (stated as a limitation, p.8).

**Alternatives.** Lower disorder, different chemistry at each face, better bonded area, or less damaged Ga2O3 could each raise ITC without bridging.

**Standard practice.** Controls isolating crystallinity and thickness (P-4, P-5).

**Strongest reading.** Si-assisted bonding plus anneal gives a higher fitted ITC, consistent with a bridging mechanism suggested by modelling.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 2.2-2.4, 3
- **Would settle it:** TDTR on GaOSiC-Si (amorphous Si) and a Si-thickness series including a matched non-bridging interlayer.
- **Summary:** Higher conductance goes with the Si-assisted stack, but phonon bridging is not separated from removal of the oxygen-rich amorphous layer.

### D-06: comparison, Abstract

**Claim (verbatim).** "the highest value yet reported for β-Ga2O3/SiC interfaces" (Abstract; Sec. 1; Conclusion)

**Internal evidence.** Sec. 2.4 itself says 'among the highest ... in peer-reviewed studies, comparable to the 162.1'. 165/162.1 = 1.018.

**Literature.** Yang et al. (arXiv, April 2026) report 231 MW m⁻² K⁻¹ by TDTR for heteroepitaxial β-Ga2O3/4H-SiC, ±20% [C-002]. Liang et al. (arXiv 2022) report 244 for bonded 3C-SiC/β-Ga2O3 [C-003]. Both were read as preprints. Shen et al. report 162.1 and claimed the record then [C-001].

**Alternatives.** The claim might be meant for bonded, peer-reviewed, 4H-SiC interfaces only; the abstract does not say so.

**Standard practice.** State scope and uncertainty (P-8).

**Strongest reading.** 165 is among the highest reported, and not distinguishable from 162.1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4; C-001; C-002; C-003
- **Would settle it:** Restrict the wording to 'comparable to the highest bonded values' and cite [C-002], [C-003].
- **Summary:** Higher measured values had been posted before; 165 versus 162.1 is also within any TDTR uncertainty.

### D-07: comparison, Sec. 2.4, p.8

**Check.** Shen et al. report 162.1 MW m⁻² K⁻¹ [C-001]; its comparison table lists lower SiC values. The value of 165 itself is judged in D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Matches the source value.

### D-08: citation, Sec. 2.4, p.7

**Check.** The comparison table of [C-001] lists 'Ion-Cut, annealed 105' (and 133 with 20 nm Al2O3) citing the same work [C-007, abstract only]. The structure is an ion-cut film, not a whole bonded wafer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007; C-001
- **Summary:** Confirmed through a secondary table; the primary abstract gives no number.

### D-09: citation, Sec. 1, p.2

**Check.** 162.1 is in [C-001]; 21.2 for fusion bonding is listed there and the source [C-009] was read as abstract only; intermediate values of 67-100 appear in [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-008; C-009
- **Summary:** End points match the values listed by the cited sources or a secondary table.

## Group D summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-05
- Registry changes made in this phase: none
