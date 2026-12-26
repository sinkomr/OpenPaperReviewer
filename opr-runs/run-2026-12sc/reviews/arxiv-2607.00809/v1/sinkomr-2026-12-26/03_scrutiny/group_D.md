# Scrutiny, group D: Microwave loss

### D-01: Non-TLS loss dominates the uncapped devices and a Ta cap lowers it

**Claim (verbatim).** "loss at the V surface is dominated by ⟨nph⟩-independent non-two-level-system (non-TLS) losses" (Abstract)

**Internal evidence (calculation).** At n ≈ 1, 1/Qint from the medians: V 1/4.56e5 = 2.19e-6, with δother 2.03e-6, so about 93 % non-TLS; Nb/V 1/3.45e5 = 2.90e-6 with 2.74e-6, about 95 %. Capping lowers δother by 2.03 − 0.76 = 1.27e-6 (V) and 2.74 − 1.94 = 0.80e-6 (Nb/V), while the whole FδTLS,0 of an uncapped chip is only 0.25 and 0.16e-6. So if the cap acts only by replacing the V surface, that surface's loss is mostly non-TLS, as claimed.

**Literature.** Niobium hydrides raise power-independent loss [C-002]; HF exposure does so in α-Ta [C-003]. In the Nb study, resonators etched for 20 min in BOE had power-independent loss similar to controls [C-002].

**Alternatives.** The cap also changes what reaches the film interior: it may block hydrogen uptake during BHF or plasma steps, or oxygen uptake, both bulk effects. The paper itself proposes hydrides from BHF (Sec. III). Capped films also differ in Tc and RRR (Table I), so more than the outermost layer changed. No measurement separates these.

**Standard practice.** A conductor-width or trench-depth series with participation ratios, or a cap added after versus without air break (P-24).

**Strongest reading.** Uncapped V resonators lose mostly through a power-independent channel, and a 5 nm Ta cap removes 0.8–1.3e-6 of it.

**Defence.** The authors could reply that a cap deposited without breaking vacuum changes only the top surface, so what it removes belongs to that surface. That holds for loss residing there, but not for hydrogen or oxygen that enters through an exposed surface and acts in the film, which Sec. III itself leaves open (hydrides; oxides along grain boundaries in the bulk). The verdict is a judgement an expert could weigh as Supported.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table IV, Fig. 8; Sec. III
- **Would settle it:** a participation-ratio series on capped and uncapped films, plus hydrogen profiling (SIMS) of both
- **Summary:** Non-TLS loss dominates the uncapped devices and a Ta cap lowers it; that the removed loss sits at the V surface is inferred, not isolated.

### D-02: δother falls with the cap in both wafer pairs and all eight resonator pairs

**Claim (verbatim).** "which can be mitigated by introducing the Ta capping layer" (Abstract)

**Internal evidence.** Every capped resonator has lower δother than its uncapped partner; averages 1.94 vs 2.74e-6 and 0.77 vs 2.03e-6 (recomputed from Table IV; the text gives 0.76). Medians at n ≈ 1 rise 3.45→4.58e5 and 4.56→9.38e5.

**Literature.** Not needed.

**Alternatives.** Wafer-to-wafer variation: one wafer and chip per structure. Two independent pairs agree, and the shift is far above the 10–15 % spread among resonators on a chip.

**Standard practice.** Repeat depositions would be expected for a process claim (P-17); a note.

**Strongest reading.** As written ("can be mitigated"), for these wafers.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table IV
- **Summary:** δother falls with the cap in both wafer pairs and all eight resonator pairs.

### D-03: At equal capping, the buffered devices are lower at every power and have larger δother

**Claim (verbatim).** "the V films on the Nb buffer layers exhibit lower Qint in the ⟨nph⟩ range from 10⁰ to 10⁶ and higher non-TLS loss than that directly grown on Si wafers" (Abstract)

**Internal evidence.** Comparing like with like (same capping), Figs. 7 and 11 show the buffered device below at every ⟨nph⟩ in all four resonators; δother 1.94 vs 0.77e-6 and 2.74 vs 2.03e-6.

**Literature.** Not needed. For Ta, Ref. 27 found that a Nb buffer helps [C-001], because it changes the phase; no conflict.

**Alternatives.** One wafer per structure; two pairs agree.

**Standard practice.** As D-02.

**Strongest reading.** As written, for these wafers. It does not say that Nb/V/Ta is below bare V (it is not).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 7, 11; Table IV
- **Summary:** At equal capping, the buffered devices are lower at every power and have larger δother.

### D-04: Both the absolute power-dependent loss and its share rise with the cap

**Claim (verbatim).** See registry.

**Internal evidence (calculation).** Power-dependent loss 1/Q(1) − 1/Q(1e5): Nb/V/Ta 2.18 − 1.92 = 0.26e-6; Nb/V 2.90 − 2.75 = 0.15e-6; V/Ta 1.07 − 0.89 = 0.18e-6; V 2.19 − 2.06 = 0.13e-6. The paper's Q-unit increases (0.62 vs 0.19e5; 1.87 vs 0.29e5) exaggerate the contrast (factors 3 and 6, against 1.7 and 1.4 in loss), because ΔQ ≈ Q² Δδ. The direction holds.

**Literature.** Not needed.

**Alternatives.** Part of the Q-unit effect is the higher baseline Q.

**Standard practice.** Compare losses, not Q differences (P-18).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** Both the absolute power-dependent loss and its share rise with the cap.

### D-05: All eight pairs are higher with a cap, but the fits are loose and nothing ties the change to Ta2O5

**Claim (verbatim).** See registry.

**Internal evidence.** FδTLS,0 is higher in all eight capped/uncapped resonator pairs. For the V pair the paper's own averages, 0.406 ± 0.086 and 0.249 ± 0.156e-6, differ by less than their combined error; nsat errors exceed the value in several fits (P-25). For the Nb pair the separation is clearer.

**Literature.** With the same design, α-Ta resonators with native Ta oxide had FδTLS,0 = 2.6–6.2e-6, and 1.4–2.4e-6 after dilute HF [C-001], about 3–30 times the individual capped-V values (0.21–0.54e-6). The source assigns part of its TLS loss to an interface layer, so this does not exclude a Ta2O5 contribution here.

**Alternatives.** Changed edge or interface oxides; fit covariance between FδTLS,0, β2 and δother.

**Standard practice.** Participation-ratio series (P-24).

**Strongest reading.** Capped devices show a somewhat larger fitted TLS loss; its location is a hypothesis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table IV; C-001
- **Would settle it:** a participation-ratio series with constrained TLS fits
- **Summary:** All eight pairs are higher with a cap, but the fits are loose and nothing ties the change to Ta2O5.

### D-06: Ref. 27 reports FδTLS,0 of 2.5–6.2e-6 against 0.1–0.5e-6 here

**Claim (verbatim).** See registry.

**Internal evidence.** V devices change by at most about 30 % over the power range (Figs. 7, 11).

**Literature.** Ref. 27 (10 µm/6 µm CPW, 10 mK) shows more than tenfold changes and FδTLS,0 = 2.6–6.2e-6 (α-Ta) and 2.5–3.7e-6 (Nb) [C-001], against 0.10–0.54e-6 here. So the difference is in the absolute TLS loss too, which the paper does not remark on.

**Alternatives.** The substrate cleaning differs (Ref. 27 used argon-ion cleaning and suspects the resulting amorphous Si), so the contrast need not be a property of V.

**Standard practice.** Same design is a good control for the package and layout.

**Strongest reading.** As written, for these two studies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; paper: Table IV
- **Summary:** Ref. 27 reports FδTLS,0 of 2.5–6.2e-6 against 0.1–0.5e-6 here.

### D-07: Fig. 11 shows the same ordering with independent scatter

**Check.** Fig. 11 repeats the ordering V/Ta well above the rest and Nb/V lowest; Nb/V/Ta and V nearly coincide, as in Fig. 7. The panels show distinct scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Summary:** Fig. 11 shows the same ordering with independent scatter.

### D-08: Holds for the averaged δother, not for individual V/Ta fits (up to 8 %), and omits resonator spread

**Claim (verbatim).** "The fitting uncertainty is less than 3%" (Fig. 8 caption)

**Internal evidence (calculation).** V/Ta average: sqrt(0.036² + 0.062² + 0.016² + 0.021²)/4 = 0.0191e-6, 2.5 % of 0.769e-6. Individual V/Ta fits: 0.036/0.686 = 5.2 %, 0.062/0.791 = 7.8 %. Nb/V/Ta resonators span 1.84–2.08e-6, 12 % of the mean.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Quote the spread between resonators (P-22).

**Strongest reading.** Fit error of each average is below 3 %; the dispersion is larger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table IV
- **Would settle it:** error bars on Fig. 8(b) from resonator spread
- **Summary:** Holds for the averaged δother, not for individual V/Ta fits (up to 8 %), and omits resonator spread.

### D-09: Means recompute

**Claim (verbatim).** See registry.

**Internal evidence (calculation).** Means recompute: 0.360, 0.161, 0.406, 0.249. The first three errors equal sqrt(Σσ²)/4. For V the same rule gives sqrt(0.543² + 0.025² + 0.010² + 0.013²)/4 = 0.136, not 0.156. The standard error from the spread of the four values is 0.07 for Nb/V/Ta and 0.06 for V, so the first is understated.

**Literature.** Not needed.

**Alternatives.** A different weighting could give 0.156; none is stated.

**Standard practice.** State the rule and include dispersion (P-22).

**Strongest reading.** The means are right; the errors need their rule and the spread.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table IV
- **Would settle it:** state how the errors were combined
- **Summary:** Means recompute; the last error comes out 0.136, and all four errors ignore resonator spread.

### D-10: The source's α-Ta δother values are 0.5–4.5e-8

**Check.** Table S3 of Ref. 27 (arXiv version) lists α-Ta δother from (0.5 ± 0.6) to (4.5 ± 0.2)e-8 [C-001]; 0.76e-6 is at least 17 times larger. The comparison also shows the package does not limit the V devices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The source's α-Ta δother values are 0.5–4.5e-8.

### D-11: The ordering holds and higher sheet resistance makes the inference plausible, but other chip-to-chip shifts of similar size exist

**Claim (verbatim).** See registry.

**Internal evidence (calculation).** fc is lower with the buffer by 1.4 % (capped) and 0.8 % (uncapped). Rs = RN/5 squares gives ρ ≈ 3.0 and 5.0 µΩ cm for V and Nb/V; dirty-limit λ = sqrt(ħρ/(πμ0Δ)) ≈ 80 and 104 nm (Δ from Tc 5.2 K) and Lk/sq ≈ 0.10 and 0.14 pH. Against a geometric ≈0.42 µH/m for this line, the 0.04 pH/sq difference over ≈10 µm width gives Δfc/fc of order −0.5 %: the right size.

**Literature.** Not needed.

**Alternatives.** Etch width and film thickness differences: capped V/Ta has higher RN than bare V (0.84 vs 0.74 Ω) yet fc 0.47 % higher, so other shifts of this size are present.

**Standard practice.** Temperature dependence of fc would measure the kinetic fraction.

**Strongest reading.** Consistent with larger kinetic inductance; not isolated. The link to grain size is a further hedged step.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables I, III
- **Would settle it:** fc(T) fits for the kinetic-inductance fraction
- **Summary:** The ordering holds and higher sheet resistance makes the inference plausible, but other chip-to-chip shifts of similar size exist.

## Group D summary

- Verdicts: 6 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-10
- Registry changes made in this phase: none
