# Group B: Dynamics and lifetime

### B-01: delayed emergence as the conduction band empties

**Claim (verbatim).** "we observe the delayed emergence of a transient state whose formation coincides with depopulation of the bulk conduction band" (abstract)

**Internal evidence.** Fig. 3d: intensity at 0.42 and 0.38 eV peaks at about 1 ps and falls, while at 0.23-0.13 eV it peaks at about 2-4 ps. Fig. 2a shows a broad high peak giving way to a narrow one near 0.25 eV.

**Literature.** Delayed filling of low-lying states from a conduction-band reservoir is well known in topological insulators [C-010].

**Alternatives.** Ordinary hot-carrier cooling into the band edge and surface states produces the same timing; the observation does not by itself distinguish a new state from accumulation in existing states.

**Standard practice.** Time traces in energy windows, as done (P-5).

**Strongest reading.** Intensity near 0.25 eV builds up over a few ps as higher states empty. That is what the sentence says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3d
- **Summary:** The delayed buildup is visible; its cause is a separate question.

### B-02: about 70% of carriers remain at 26.5 ps

**Claim (verbatim).** "A considerable fraction (∼ 70%) of carriers remains excited after at least 26.5 ps." (p. 3)

**Internal evidence.** The only number close to this is Fig. 4d: I(26.5 ps)/I(3.0 ps) = 0.72-0.73 at ky = 0, from a small box near the peak. The same figure gives 0.38-0.74 at ky = 0.07 A^-1, depending on fluence. No momentum-integrated population is shown, and the reference time is 3.0 ps, not the initial population.

**Literature.** Not needed.

**Alternatives.** Spectral narrowing raises the intensity in a box at the peak without conserving carriers.

**Standard practice.** Integration over the whole excited region (P-2).

**Strongest reading.** Intensity in a window at Γ keeps about 70% of its 3 ps value at 26.5 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** the energy- and momentum-integrated excited population against delay.
- **Summary:** Shown for one window at Γ, not for the carrier population.

### B-03: lifetime reaches microseconds

**Claim (verbatim).** "whose lifetime extends to the microsecond timescale." (abstract)

**Internal evidence.** At Δt < 0, about 4 µs after the preceding pump pulse, a feature near 0.22 eV carries about 8% of the 3 ps intensity (Fig. 1c, p. 3) and is absent with the pump off (Fig. 5b). No decay time is measured in the µs range.

**Literature.** Very long-lived populations in topological insulators are reported at picosecond and longer scales [C-010, C-012].

**Alternatives.** Pile-up heating or a steady-state population under 250 kHz pumping. Both still require excitation to survive between pulses. The probe is needed to see it, and pump-off data exclude an equilibrium feature.

**Standard practice.** A repetition-rate dependence would quantify the lifetime (P-4); optional for the order of magnitude.

**Strongest reading.** Some pump-induced population survives about 4 µs, which supports the claim as written. That it is the same state as the one analysed at 0.7-26.5 ps rests on resemblance only; no dispersion at Δt < 0 is fitted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 5b
- **Summary:** A pump-induced signal persists across the 4 µs pulse interval.

### B-04: 40 ps is the condensation time

**Claim (verbatim).** "The longer timescale, τ2, which reaches ≈ 40 ps in the exciton state reflects the timescale required to attain the metastable EC phase." (p. 6)

**Internal evidence.** τ2 = 40 ± 2 ps is fitted to a drift of roughly 10 meV in a peak position over data ending near 27 ps (Fig. 2b), so the asymptote is not reached in the window and the quoted ±2 ps depends on the model. Nothing links this drift to coherence.

**Literature.** None cited.

**Alternatives.** Continued cooling, recombination, band renormalization changing with carrier density, or surface photovoltage (B-05).

**Standard practice.** An independent coherence or order-parameter measure (P-5, P-7).

**Strongest reading.** The fitted peak position keeps drifting slowly over tens of ps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** a measured quantity that marks condensation, followed over the same delays.
- **Summary:** A slow peak drift is assigned to condensation without a test.

### B-05: surface photovoltage excluded

**Claim (verbatim).** "We can therefore exclude any influence of the surface photovoltage effect (SPV) on the long time dynamics we observe in the exciton state" (p. 15)

**Internal evidence.** Fig. 7b overlays MDC positions of the valence band at Δt < 0, 3.0 and 26.5 ps. The markers agree to within their scatter. From the band slope read off Fig. 7b (about 2 eV·A) and momentum scatter of about 0.005 A^-1, the energy sensitivity is about 10 meV (my estimate). The exciton-state shifts interpreted are 15-20 meV. The Δt < 0 reference is itself pumped.

**Literature.** Refs. 44 and 52, cited by the paper here, were not opened.

**Alternatives.** A small SPV, or one that is static across the 4 µs interval, would pass this test.

**Standard practice.** SPV bounded with an uncertainty on a sharp reference feature, against a pump-off reference (P-16).

**Strongest reading.** No rigid shift larger than about 10-20 meV between these delays.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a,b
- **Would settle it:** a quantified rigid-shift bound at the few-meV level, including pump-off data.
- **Summary:** The bound is about as large as the gap-like shift it should protect.

### B-06: not magnetic order

**Check.** The measurement is at 110 K, about four times the Néel temperature of about 24 K of the parent [C-003]; Yan et al. find a similar or lower value with Sb. Long-range magnetic order opening a gap is implausible; light-induced or short-range order is not tested but is not claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-003
- **Summary:** The temperature is far above magnetic ordering.

### B-07: exciton-driven Floquet excluded by the lifetime

**Claim (verbatim).** "The long lifetime of the effect also precludes an exciton-driven Floquet effect [29, 30], whereby the sidebands would only be observable during the temporal overlap of the pump and probe pulses." (p. 6)

**Internal evidence.** Only the lifetime is offered.

**Literature.** In the cited works the drive is the exciton field itself, not the pump: Chan et al. attribute the effect to "coherent oscillation of excitons" [C-008], and Pareek et al. report that such effects "persist longer than optically driven counterparts" [C-009]. In Chan et al.'s calculation the self-energy oscillations persist after the pump pulse has decayed [C-008, arXiv version]. Persistence beyond pump-probe overlap is therefore expected while coherent excitons exist. Only the abstract of the Pareek article was read.

**Alternatives.** The point of the argument is optical Floquet dressing, which is indeed excluded at long delays. The authors could reply that coherent excitons dephase long before 26.5 ps. The paper does not say so; if the excitons stayed coherent for the lifetime it reports (p. 3, Fig. 1c), that would itself be the long-lived coherent excitonic state it claims. So correcting the sentence changes no conclusion, and the finding is Minor.

**Standard practice.** Distinguishing by replica position and dependence on exciton density (P-5).

**Strongest reading.** Pump-field (optical) Floquet effects are excluded after overlap.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008; C-009
- **Would settle it:** a comparison of the measured spectral weight and density dependence with the exciton-driven Floquet prediction.
- **Summary:** The cited exciton-driven effect outlasts the pump; only optical Floquet is excluded.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
