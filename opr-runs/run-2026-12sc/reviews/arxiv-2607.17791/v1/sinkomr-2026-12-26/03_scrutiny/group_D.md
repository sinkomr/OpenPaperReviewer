# Group D: Mechanism, diagnostic value and significance

### D-01: Identification and confirmation of the oval

**Claim (verbatim).** "The key outcome of our study is the identification and experimental confirmation of an oval-shaped distortion in the resonance circle within the Argand complex plane." (Sec.4, p.10)

**Internal evidence.** Data: Fig.8a (B-09). Model: Fig.3.

**Literature.** Thomas et al. 2020 [C-001] give the same quartic (Eq.73), show how dissipative nonlinearity distorts the circle (Secs.2.5, 6), with measured NbN loci and power-law model fits (Sec.6.4), and mention a 'two-part piecewise circular form' in their conclusions on quasiparticle heating; their heating section plots no locus. The paper cites it for the analytical treatment and on p.2 only in passing.

**Alternatives.** Confirmation of mechanism is judged under D-05.

**Standard practice.** A novelty claim should state what earlier work showed (P-6).

**Strongest reading.** The paper reports measured oval loci in a Nb CPW resonator, of the kind earlier described for dissipative nonlinearity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig.8a; C-001
- **Would settle it:** State what is new relative to [20].
- **Summary:** The oval is observed here; distorted loci from dissipative nonlinearity, with measured NbN examples, already appear in the cited 2020 work.

### D-02: Corroboration from 20 mK to 1.1 K

**Claim (verbatim).** "Our experimental measurements, conducted on a fabricated Nb CPW resonator over a wide range of bath temperatures (20 mK to 1.1 K) and readout powers, corroborate the theoretical predictions." (Sec.4, p.10)

**Internal evidence.** Data span 20 mK to 1.1 K. Fitted curves cover 0.5-1.1 K only, on one device, and compare different quantities (C-02). At 20 mK the comparison is by eye with illustrative Fig.2, which the 0-3 dBm traces do not match (B-07).

**Literature.** Not applicable.

**Alternatives.** Qualitative agreement would also arise for other losses that rise with power.

**Standard practice.** Model-data overlays over the claimed range are needed (P-6, P-11).

**Strongest reading.** Qualitative trends predicted by the model (fall of Q at high power, oval loci) are seen at 20 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs.6-8, Table 1
- **Would settle it:** Fit the whole data set, 20 mK to 1.1 K, with TLS included and on-resonance and off-resonance points.
- **Summary:** The data show loss rising and loci turning oval as predicted qualitatively; model curves exist only for one Q value per trace at 0.5-1.1 K.

### D-03: Predictive power

**Claim (verbatim).** "The well agreement between theory and experiment across a wide parameter space demonstrates the predictive power of our framework." (Sec.4, p.11)

**Internal evidence.** Pc and Qother/Qc are fitted globally and Qqp,th/Qc per temperature; no held-out data or independent parameter values.

**Literature.** Not applicable.

**Alternatives.** A flexible plateau-plus-rolloff curve would follow these points.

**Standard practice.** A predictive claim needs an out-of-sample test (P-9).

**Strongest reading.** A few-parameter curve describes the fitted points approximately.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Table 1, Sec.3
- **Would settle it:** Fix parameters on one data set or device and predict another.
- **Summary:** All parameters are fitted to the data shown, one of them separately at each temperature; no prediction is tested.

### D-04: State of prior literature

**Claim (verbatim).** "Little seems to have been published on the resonance distortion in presence of dissipative nonlinearities" (Sec.1, p.2)

**Internal evidence.** Asserted; the sentence cites [20].

**Literature.** [C-001] treats distortion in general and for two-level systems, derives the quasiparticle-heating quartic, and analyses distorted loci with a power-law dissipative model.

**Alternatives.** None.

**Standard practice.** The reader should be told what [20] covers.

**Strongest reading.** Experimental fitting of such distortions is less developed than the theory.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Summarise what [20] established.
- **Summary:** The literature may be small, but the cited 2020 work treats dissipative distortion of resonance circles at length.

### D-05: QPH as primary mechanism

**Claim (verbatim).** "confirming the QPH mechanism as the primary source of the dissipative non-linearity in the parameter space investigated" (Abstract)

**Internal evidence.** Support offered: oval loci and the Q fits. The fits do not compare like with like, and the measured peak falls faster with power than the model allows (C-02); no locus fit is shown (C-01). Pc = tau_pb R V Delta n*^2/(4 eta tau_l) is never compared with an estimate from material values, and the on-chip power is not given.

**Literature.** Readout heating of quasiparticles is real and modelled for resonators [C-004, C-005]; that does not identify it here.

**Alternatives.** Chip or stage heating (the schematic has a 3 dB attenuator on the 100 mK stage in a line driven up to 3 dBm); weak links; vortices; kinetic-inductance nonlinearity [C-011]. The paper says these may contribute above 0 dBm and tests none. Any loss that rises with absorbed power gives a similar locus [C-001].

**Standard practice.** A mechanism claim needs a measurement whose outcome differs between candidates (P-4).

**Strongest reading.** Dissipation grows with drive power; quasiparticle heating is a plausible candidate, not an identified one.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-01, C-02
- **Basis:** paper: Figs.7a, 8, Sec.3
- **Would settle it:** Test a prediction specific to QPH: Pc scaling with film volume across devices, or the frequency shift and noise expected for the inferred quasiparticle density, or pulsed-readout time constants.
- **Summary:** The attribution rests on fits that do not hold (C-01, C-02); no control separates quasiparticle heating from other power-dependent losses.

### D-06: Oval as a QPH signature

**Claim (verbatim).** "This distortion serves as a practical experimental signature for identifying the readout power regime in which QPH dominates the loss, under conditions where other nonlinear mechanisms are suﬀiciently weak." (Abstract)

**Internal evidence.** Eq.8 gives an oval (A-06) and the data show one (B-09). The oval follows from Qi falling as absorbed power peaks on resonance.

**Literature.** Thomas et al. [C-001] state that dissipative nonlinearities in general distort the circle, sketch a two-circle locus for any device whose Q falls with dissipated power, and give a generic power-law model with such loci.

**Alternatives.** Chip heating or any other loss rising with absorbed power gives the same kind of locus. The caveat 'other nonlinear mechanisms are sufficiently weak' cannot be checked from the locus itself.

**Standard practice.** A diagnostic needs a demonstration that other mechanisms give a different result; none is given (P-4).

**Strongest reading.** A locus squeezed near resonance marks dissipative (not purely reactive) nonlinearity in which loss rises with absorbed power.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs.3, 8a; C-001
- **Would settle it:** Show quantitatively how the QPH locus differs from that of other dissipative nonlinearities, and test it on data.
- **Summary:** The oval signals loss that depends on dissipated power; it does not single out quasiparticle heating from other such losses.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
