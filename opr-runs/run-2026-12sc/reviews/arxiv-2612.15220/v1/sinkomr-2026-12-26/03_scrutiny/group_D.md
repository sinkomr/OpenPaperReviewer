# Group D

### D-01: Tomography and the model comparison

**Claim (verbatim).** "Coherent-state QDT therefore provides a direct experimental reconstruction of Π, against which the model prediction TC can be evaluated." (Sec. II.C)

**Internal evidence.** Π is reconstructed (Fig. 4). The paper never compares it with T_syn C, the prediction from Eq. (21). Reviewer computation from Table I and Eq. (10) with η = 0.90: T_syn C has 99.6 % mean fidelity (n = 0..7) to the nominal response, while the measured (LP,NN) matrix has 93.5 % to nominal and 95.4 % to T_syn C. Synthetic recall at c = 6 and 7 is 0.94 and 0.91; the effective diagonals are 0.61 and 0.40. In Fig. 4(d) P(≥8 | n = 9) is about 0.65 against 0.39 nominal, and the mean outcome at n = 7 is about 6.3 against 5.72 (digitised, see Methods Topic 2).

**Literature.** Lundeen et al. introduce tomography with coherent probes under positivity and completeness constraints [C-008]. The regularizer and fit quality are not stated here.

**Alternatives.** Differences could come from efficiency above 0.90, pixel re-firing, afterpulsing, photon-number calibration error, or the network reading real waveforms differently from synthetic ones (amplitude non-additivity, current redistribution). The paper discusses the first group only and tests none.

**Standard practice.** P-9, P-10, P-12: a forward-model comparison and a check of the network on real multi-click waveforms would be needed before synthetic recall could be read as experimental performance. The paper does not read it that way: Table I is labelled synthetic, Sec. III.B calls the map distinct from the operational response Π, and every experimental number comes from Π.

**Strongest reading.** The claim as written: Π is reconstructed, so TC can be compared with it. The paper does not make the comparison; that is a note (a missing check), not a failure of this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** Medium
- **Basis:** paper: Table I, Figs. 4(d), 5(d); C-008
- **Note (would strengthen):** Overlay Π(LP,NN) on T_syn C with uncertainties, using a measured efficiency; test the network on short-pulse data of known click statistics.
- **Summary:** Π is reconstructed, so the comparison is possible; the paper does not make it, noted as a missing check.

### D-02: Short-pulse fidelity 95.1 %

**Check.** Reproduced (95.3 %) from the matrix pixels of Fig. 4(b). "Closely follows" is relative to an assumed η = 0.90; the same data give 98.5 % at η = 0.85.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** Medium
- **Summary:** Value reproduced against the stated reference.

### D-03: Fidelity gain over peak readout

**Claim (verbatim).** "neural-network readout increases the mean fidelity to the nominal detector response from 81.9% to 93.5% compared with peak-amplitude readout." (Abstract)

**Internal evidence.** Reproduced from Fig. 4 pixels: 81.9 % and 93.5 %. No uncertainty is given. The reference assumes η = 0.90. Reviewer sweep, (LP,th) / (LP,NN) in %: η = 0.85: 87.7 / 90.6; 0.875: 85.0 / 92.3; 0.90: 81.9 / 93.5; 0.925: 78.2 / 94.0; 0.95: 74.0 / 93.8. The gain runs from 2.9 to 19.8 points over a range comparable to the calibration uncertainty. The threshold levels for (LP,th) are not stated.

**Literature.** Stasi et al. (2025) set thresholds from a measured count-versus-threshold scan for short pulses [C-001]; no equivalent is described for the long-pulse data.

**Alternatives.** A better-placed set of thresholds would raise (LP,th). A readout that undercounts scores higher when the assumed efficiency is low, so fidelity to a nominal model is not a direct measure of readout information.

**Standard practice.** P-2, P-5, P-11, P-12.

**Authors’ best reply.** The claim is worded as fidelity “to the nominal detector response”, and Sec. III.C says deviations from that model may be absorbed into the inferred readout. This makes the number conditional, but no passage gives its uncertainty or says how much of the gain depends on η.

**Strongest reading.** With η = 0.90 assumed and the authors’ thresholds, the NN readout is closer to the nominal response (93.5 % vs 81.9 %). The direction holds for η ≥ 0.85; the size does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C, Fig. 4
- **Would settle it:** Measure the system efficiency, state the threshold rule, and give the fidelities with propagated uncertainties.
- **Summary:** Direction holds; size depends strongly on assumed efficiency and unstated thresholds.

### D-04: Recovers most of the agreement in multiphoton regime

**Check.** At η = 0.90, per-n fidelities for n = 4..7 rise from 0.85, 0.72, 0.61, 0.46 to 0.95, 0.93, 0.89, 0.80 (reviewer digitisation). The dependence on η is covered in D-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** Medium
- **Summary:** Per-n values show it under the stated reference.

### D-05: NN recovers information from the waveform

**Claim (verbatim).** "the NN extracts response-number information distributed across the temporal waveform, with the largest benefit appearing in the multiphoton regime where peak-amplitude thresholding progressively loses discrimination." (Sec. III.C)

**Internal evidence.** Same waveforms, two readouts. F_m, computed from Π alone without the nominal model, is higher for NN than (LP,th) for every m ≥ 1 (Fig. A5(a)); F_2 is 0.672 against 0.325. The effective diagonals favour NN at c ≥ 3 for every η from 0.85 to 0.95.

**Literature.** Full-trace methods extract photon number in other SNSPD settings [C-009].

**Alternatives.** A weak threshold baseline would inflate the margin; it is unlikely to close a gap this large for overlapping pulses, but this is not shown.

**Standard practice.** P-4: a same-data control is present. Template-fit or pulse-counting baselines would be informative but are not required for this claim.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** High
- **Basis:** paper: Figs. 4, A5; C-009
- **Summary:** Model-independent selectivity supports it.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
