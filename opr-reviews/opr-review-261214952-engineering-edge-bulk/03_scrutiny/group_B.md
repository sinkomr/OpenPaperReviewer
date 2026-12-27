# Group B: Gate training and edge backscattering in Hall bars

Re-read for this group: p.4 para 1–3, p.5 para 1–2, p.10 para 2; Fig. 1; Fig. 2 (also rendered at 250 dpi; values below are read from that rendering on the shared λ axis of panel a); S2, S3.

Values read from Fig. 2: SiO₂/Si₃N₄ first point (Vg,min = −2 V) ≈ 2.95 µm, maximum (−5.5 V) ≈ 5.17 µm, −10 V ≈ 4.4 µm. HfO₂ first plotted point (−0.5 V) ≈ 4.6 µm, −1 V ≈ 6.5 µm, maximum (−1.5 V) ≈ 7.7 µm, plateau −2 to −5 V ≈ 7.2–7.3 µm, −10 V ≈ 6.1 µm. ΔV: SiO₂/Si₃N₄ ≈ 0.2–0.3 V up to −5 V, rising to ≈6 V at −10 V; HfO₂ ≈ 0 V to −1.5 V, ≈0.7 V at −2 V, ≈4.6 V at −5 V, ≈8.6 V at −10 V.

### B-01: Peak-resistance evolution with training

**Check.** Fig. 1 shows the peak moving to more negative Vg with training in both devices and the peak values falling from ≈120 to ≈74 kΩ (SiO₂/Si₃N₄) and from ≈60 to ≈44 kΩ (HfO₂) before rising again (to ≈86 and ≈53 kΩ). The text matches the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Peak shift consistent with charge trapping

**Check.** A training-dependent shift of the charge-neutrality peak is the standard signature of charge trapped in the gate dielectric or at its interface, as in Ref. [21] (gate training by "charging trap states in the gate dielectric" [C-008]) and Ref. [44] [C-009]. The second half is conditional ("provided that the bulk remains insulating") and is tested later by the multiprobe fit.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: λ values over training

**Claim (verbatim).** "With successive training cycles, λ increases from (3.0 ± 0.4) to (5.2 ± 0.1) µm for SiO₂/Si₃N₄ and from (5.0 ± 0.9) to (7.8 ± 0.9) µm for HfO₂, before decreasing again." (p.5)

**Internal evidence.** The SiO₂/Si₃N₄ values match Fig. 2(a) (2.95 and 5.17 µm). For HfO₂ the maximum matches (≈7.7 µm). The starting value 5.0 µm does not correspond to a plotted point: the least-trained plotted point (−0.5 V) reads ≈4.6 µm, within the stated ±0.9 µm. S2 says HfO₂ training starts at Vg,min = 0 V, which is not plotted. Fig. S1's Gedges ≈ 19 µS for HfO₂ at −5 V gives λ ≈ 7.4 µm, matching the plotted 7.3 µm; for SiO₂/Si₃N₄, 13 µS gives 5.0 µm, matching. Uncertainties are fit covariances only (S3).

**Literature.** λ of a few µm agrees with Ref. [19] (≈5 µm in similar TQW Hall bars) [C-001].

**Alternatives.** Fit-model bias (4- or 8-configuration fits, assumed infinite-conductivity contacts) could shift absolute values, but would affect both ends of the training sequence similarly.

**Standard practice.** Fit uncertainty is given; reproducibility over repeated cycles or cooldowns is not (P-11, P-13). For a value extracted from one device, this is acceptable as a measurement on that device.

**Strongest reading.** In these two devices, the fitted λ rises with training from ≈3.0 to 5.2 µm and from ≈4.6–5.0 to 7.8 µm, then falls.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Down-sweep λ approximately constant

**Claim (verbatim).** "In contrast, the mean down-sweep values remain approximately constant at (2.6 ± 0.2) and (4.4 ± 0.9) µm, respectively." (p.5)

**Internal evidence.** Only the means are drawn (dashed lines in Fig. 2); individual down-sweep λ values against Vg,min are not shown, so "remain approximately constant" cannot be checked. Whether ±0.2 and ±0.9 µm are spreads over cycles or fit uncertainties is not stated.

**Literature.** Not applicable.

**Alternatives.** If down-sweep λ drifted with training, the baseline for B-05 would depend on which cycles are averaged.

**Standard practice.** Plot the down-sweep values alongside the up-sweep values (P-10, P-14).

**Strongest reading.** The mean down-sweep λ values are 2.6 and 4.4 µm; their constancy is asserted.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 (dashed lines only)
- **Would settle it:** Add the down-sweep λ values to Fig. 2.

### B-05: Training raises λ by about 100 % and 77 %

**Claim (verbatim).** "Gate training increases these lengths by about 100 % for SiO₂/Si₃N₄ and 77 % for HfO₂, reaching 7.8 µm with HfO₂." (abstract)

**Internal evidence.** The arithmetic is right relative to the stated baseline: 5.2/2.6 = 2.00 and 7.8/4.4 = 1.77. Propagating the stated uncertainties: SiO₂/Si₃N₄ 2.00 ± 0.16 (100 ± 16 %); HfO₂ 1.77 ± 0.42 (77 ± 42 %). The baseline is the mean down-sweep λ, so the figure combines sweep-direction hysteresis with the training effect. Relative to the least-trained up-sweep, the gains are 5.2/3.0 ≈ 1.73 (≈73 %) and 7.8/(4.6–5.0) ≈ 1.56–1.70 (≈56–70 %). The abstract does not state the baseline; p.5 does.

**Literature.** Gate-training improvement of QSH edge transport is established in HgTe, where Ref. [21] reports scattering lengths increased to 175 µm [C-008]; the direction of the effect here agrees.

**Alternatives.** (i) The up/down difference could partly reflect the gate-voltage history at the moment of measurement rather than a durable trained state; the paper's own down-sweeps after training remain at the baseline, which shows the improved state is not retained in the down-sweep. (ii) Fit bias is common to both and largely cancels.

**Standard practice.** Report the effect size with its uncertainty and with an explicit baseline (P-13, P-6).

**Strongest reading.** Training raises the up-sweep λ in both devices: by 100 ± 16 % (SiO₂/Si₃N₄) and 77 ± 42 % (HfO₂) relative to the mean down-sweep, or ≈73 % and ≈56–70 % relative to the least-trained up-sweep; the maximum is 7.8 µm with HfO₂.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5 para 1; Fig. 2
- **Would settle it:** State the baseline in the abstract and give the gain with its uncertainty, relative to both the down-sweep and the least-trained up-sweep.

### B-06: HfO₂ gives longer λ than SiO₂/Si₃N₄

**Claim (verbatim).** "Importantly, HfO₂ exhibits longer backscattering lengths than SiO₂/Si₃N₄ in all three states: at the optimum (7.8 versus 5.2 µm), after the first training cycle (5.0 versus 3.0 µm), and in the down sweeps (4.4 versus 2.6 µm)." (p.5); abstract: "Replacing SiO₂/Si₃N₄ with HfO₂ as the gate dielectric yields longer edge backscattering lengths in Hall bars."

**Internal evidence.** In all three states the HfO₂ device has the larger value. With the stated fit uncertainties the differences are 2.6 ± 0.9 µm, 2.0 ± 1.0 µm (1.6 ± 1.0 µm using the plotted 4.6 µm) and 1.8 ± 0.9 µm, i.e. about 2–3 times the combined fit uncertainty. "After the first training cycle" compares SiO₂/Si₃N₄ at Vg,min = −2 V with HfO₂ at about −0.5 V, which are different training stages. There is one device per dielectric (S1), and the two also differ in dielectric thickness and training range (A-01).

**Literature.** Ref. [19], using the same method on the same material family, found Ge varying from 50 to 250 µS·µm between Hall bars from one wafer at 1.7 K (λ ≈ 1.3 to 6.5 µm) and that "Ge and σb are very sensitive to the device preparation, and the gate voltage sweeps performed" [C-001]. This device-to-device spread exceeds the 1.5–1.7× difference reported here.

**Alternatives.** (i) Device-to-device variation unrelated to the dielectric (local wafer inhomogeneity, mesa-etch or contact differences): not excluded with n = 1 per dielectric. (ii) Different dielectric thickness and process (trap density, interface damage) rather than permittivity: not excluded. (iii) Fewer fitted configurations for SiO₂/Si₃N₄ (4) than HfO₂ (8): could change the fitted λ; not tested.

**Standard practice.** A materials comparison normally uses several devices per condition, ideally from the same fabrication run, and reports the spread (P-12, P-28). This is what the claim, as a general statement about replacing the dielectric, needs.

**Strongest reading.** In this pair of Hall bars from one wafer, the HfO₂-gated device showed λ about 1.5–1.7 times longer than the SiO₂/Si₃N₄-gated device in each of the three states compared, by about 2–3 times the fit uncertainty; whether this follows from the dielectric, rather than from device-to-device variation, is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S1 (one device per dielectric, different thicknesses); Fig. 2; C-001
- **Would settle it:** Measure several Hall bars per dielectric from the same fabrication run and compare the distributions of λ.

### B-07: λ rises while ΔV ≈ 0 and falls as hysteresis develops

**Claim (verbatim).** "For both dielectrics, λ initially increases while ΔV is approximately zero, whereas the subsequent development of pronounced hysteresis is accompanied by a reduction in λ." (p.5)

**Internal evidence.** SiO₂/Si₃N₄: λ rises from −2 to −5.5 V while ΔV stays ≈0.2–0.3 V, then falls as ΔV rises: clear. HfO₂: λ rises to its maximum at −1.5 V with ΔV ≈ 0; but from −2 V to −5 V, while ΔV grows from ≈0.7 to ≈4.6 V, λ stays ≈7.2–7.3 µm, within the shaded uncertainty of the maximum; it falls to ≈6.1 µm only by −10 V (ΔV ≈ 8.6 V). The paper notes "additional variations and a secondary local maximum".

**Literature.** Not applicable.

**Alternatives.** For HfO₂ the single high point at −1.5 V could be fit scatter; the trend over the hysteresis range is weak.

**Standard practice.** A correlation claim would normally be quantified (e.g., λ against ΔV) and repeated over cycles (P-5).

**Strongest reading.** Clear in the SiO₂/Si₃N₄ device; in the HfO₂ device λ peaks at the onset of hysteresis and declines only slowly, mostly within the fit uncertainty, as ΔV grows to several volts.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a, b)
- **Would settle it:** Plot λ against ΔV for both devices with uncertainties, over repeated training sequences.

### B-08: Two competing processes

**Claim (verbatim).** "This common behavior points to two competing processes: one that improves helical-edge transport, plausibly through a favorable rearrangement of trapped charges and the local potential landscape, and another, associated with increasing hysteresis, that counteracts this improvement." (p.5)

**Internal evidence.** The non-monotonic λ(Vg,min) shows that at least two effects act. Neither process is identified by a measurement; the trapped-charge mechanism is marked "plausibly".

**Literature.** Refs. [51]–[53] concern interface traps and hysteresis in other gated systems; not opened.

**Alternatives.** Training also shifts the CNP by several volts, so λ at the CNP is measured at different vertical electric fields across the QW; the paper itself notes (p.2, citing [46]) that dual-gate electric-field tuning suppresses parasitic conduction "while simultaneously modifying the band structure". A field-driven change is an alternative not tested here.

**Standard practice.** Separating the two would need, e.g., a dual-gate or field-at-fixed-density control (P-7).

**Strongest reading.** λ depends non-monotonically on Vg,min, with the decline beginning near the onset of hysteresis; the identity of the processes is not determined.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 2; p.5 para 2
- **Would settle it:** Measure λ at fixed carrier density while varying the vertical field (back gate), before and after training.

### B-09: Reducing hysteresis may allow longer λ

**Claim (verbatim).** "the correlation between hysteresis and the reduction of λ suggests that reducing hysteresis may allow further increases of the edge backscattering length." (p.5)

**Internal evidence.** A correlation in two devices (weak in one, B-07). No device with reduced hysteresis is shown.

**Literature.** Ref. [12] reports that hysteresis limited higher-temperature QSH in this platform [C-004], which agrees in direction.

**Alternatives.** The λ decrease and the hysteresis could share a cause (e.g., deep negative Vg,min damaging the interface) without hysteresis itself limiting λ.

**Standard practice.** An outlook statement; it is marked "suggests … may".

**Strongest reading.** A hypothesis consistent with the SiO₂/Si₃N₄ data and weakly with the HfO₂ data.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 2
- **Would settle it:** Compare λ in devices with passivated interfaces that show reduced hysteresis.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06 (C-01, F-03)
- Registry changes made in this phase: none
