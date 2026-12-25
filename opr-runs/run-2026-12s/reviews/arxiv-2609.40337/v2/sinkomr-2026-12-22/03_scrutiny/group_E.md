# Group E: headline conclusions

### E-01: an additional route to understanding quantization

**Claim (verbatim).** "Here we demonstrate an additional route to understanding quantization, rooted in the finite-frequency dissipative electrodynamics of the bulk." (abstract)

**Internal evidence.** Eq. (1) is the Kramers-Kronig relation, which holds for any causal response, quantized or not. In Fig. 4 the DC value is quantized because the eigenstates give it so (D-01), and the integral over their spectrum returns it. Nothing on the dissipative side fixes the integral to an integer independently. The experiment does not reach the frequencies concerned (E-05).

**Literature.** The optical Hall response of disordered Landau levels was already computed by Kubo formula and exact diagonalization [C-003].

**Alternatives.** The result can be read as where the spectral weight of an already quantized response sits.

**Standard practice.** A new explanation would derive quantization from its own premises (P-7).

**Strongest reading.** In a disordered Landau-level model, low-frequency impurity transitions carry a part of the Hall sum rule that is needed to reach the quantized value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 4b
- **Would settle it:** an argument that fixes the dissipative integral to an integer without using the DC result.
- **Summary:** A useful decomposition of the sum rule, not an independent explanation of quantization.

### E-02: the cyclotron resonance alone does not give quantized plateaus

**Claim (verbatim).** "we show that the cyclotron resonance alone does not give quantized plateaus under Kramers-Kronig transformation." (abstract)

**Internal evidence.** Numerics: integrating above 0.3ωc gives a sloped curve (0.73 at µ = 0.615 ℏωc, 1.05 at 1.34), so the claim holds there. Experiment: the green points are a 0.3–2.5 THz window (C-02), which also removes part of the resonance's own tail. Restoring a Drude tail (about +0.14 at 3 T, less at 4 T, lower-mobility sample) leaves a sloping curve, about 2.3 at 3 T and 1.95 at 4 T, not a plateau. The dashed semiclassical line of Fig. 3, the DC value of a resonance without quantization, has none either. In Fig. 3b the green points are flat at 2.0 from 3.0 to 3.5 T but step up below that field inside the DC plateau, which is the "rounded step features, but no quantized plateaus" the paper describes (p. 1; p. 4).

**Literature.** Consistent with [C-003].

**Alternatives.** Truncation of the resonance tail, tested above. Resonance parameters that oscillate with filling could produce steps (B-09); the data show at most rounded ones.

**Standard practice.** Integrate a fit of the resonance over all frequencies and show it (P-6, P-16); the text does not do this explicitly.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4b, p. 1, p. 4; own recomputation
- **Summary:** Holds in the model; in the data neither the window integral nor a resonance with its tail restored reproduces the full DC plateaus.

### E-03: quantization recovered only with the low-frequency part

**Claim (verbatim).** "Quantization is recovered only once a faint, low-frequency … dissipative contribution from impurity states is included." (abstract)

**Internal evidence.** Fig. 4 shows this for one model: spinless levels at ν = 1, one disorder strength and range. The data concern spin-degenerate ν = 2 in two samples with different disorder. No low-frequency contribution is measured. Even in the model, "only once" has an exception: at µ ≈ 1.15 ℏωc the low-frequency part vanishes and the two integrals of Fig. 4b agree.

**Literature.** [17] reports low-frequency Hall absorption from intra-level transitions, at abstract level [C-001].

**Alternatives.** Experimentally the missing weight could be any structure below 0.3 THz, including a change in the resonance tail or the collective mode tied to the extra absorption (B-02).

**Standard practice.** Measure the range, or match simulation parameters to the samples (P-5, P-18).

**Strongest reading.** True in the simulated model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 3 lower limit 0.3 THz
- **Would settle it:** Hall absorption measured from a few GHz to 0.3 THz on these samples.
- **Summary:** Established in one model, not observed.

### E-04: the contribution is topologically enforced

**Claim (verbatim).** "This contribution is topologically enforced, supplying precisely the correction needed to reproduce the quantized Hall conductance." (p. 1)

**Internal evidence.** The total is fixed by the quantized DC value through Eq. (1). The split between resonance and low-frequency parts is not fixed by topology: it depends on µ (Fig. 4b), and at µ2 the low-frequency part vanishes. No topological argument for the part itself is given.

**Literature.** Quantization of the DC value as a topological invariant is established [C-012, C-013].

**Alternatives.** "Enforced" may mean only "required by the sum rule given quantized DC".

**Standard practice.** A derivation (P-7).

**Strongest reading.** The sum of all parts must equal the quantized DC value, so whatever the resonance lacks must appear elsewhere in the spectrum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 4b–e
- **Would settle it:** a derivation that isolates a topological constraint on the low-frequency part.
- **Summary:** Only the total integral is constrained.

### E-05: experiments demonstrate the impurity correction

**Claim (verbatim).** "experiments and numerics demonstrate that a faint, low-frequency, topologically enforced dissipative contribution from impurity states supplies exactly the correction needed" (p. 4)

**Internal evidence.** The measured spectra begin at 0.3 THz. No low-frequency contribution, its sign, size or impurity origin is measured. The experimental evidence is that a window integral differs from DC (C-02, C-03). In the higher-mobility sample, which shows no extra absorption, nothing ties the difference to impurities.

**Literature.** Low-frequency Hall absorption has been reported elsewhere [C-001]; that is not these samples.

**Alternatives.** See E-03.

**Standard practice.** Observe the term being claimed (P-5, P-8).

**Strongest reading.** The experiments are consistent with the need for some change in the response below 0.3 THz; the numerics give one candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3 and p. 3 ("lower measured end of our spectral range")
- **Would settle it:** spectra below 0.3 THz that close the integral to the DC plateau.
- **Summary:** Experiments do not observe the contribution; its existence and origin rest on the simulation.

### E-06: direct quantitative link between optical and DC response

**Claim (verbatim).** "Our results establish the direct, quantitative link between the finite-frequency optical response and the DC transport" (p. 5)

**Internal evidence.** The link is the KK relation, long established. No quantitative closure of the measured spectra with the DC plateaus is shown.

**Literature.** Abelev et al. apply KK relations to connect low- and high-frequency Hall response [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Compare measured integral and DC value with uncertainties (P-9).

**Strongest reading.** The model obeys the link quantitatively; the data show where it cannot yet be tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4b
- **Would settle it:** a closed sum-rule test on measured data.
- **Summary:** Quantitative closure is shown only in simulation.

### E-07: spectroscopy as a probe of the origin of quantization

**Claim (verbatim).** "suggest that finite-frequency spectroscopy can serve as an independent experimental probe of the microscopic origin of quantization — one that is sensitive to disorder" (p. 5)

**Internal evidence.** The data do not reach the range in question, and the simulation uses one disorder strength, so sensitivity to disorder is not demonstrated for the low-frequency part.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A disorder sweep (P-18).

**Strongest reading.** A proposal for future work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** low-frequency spectra or simulations across disorder strengths.
- **Summary:** A plausible suggestion not yet demonstrated.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-05
- Registry changes made in this phase: none
