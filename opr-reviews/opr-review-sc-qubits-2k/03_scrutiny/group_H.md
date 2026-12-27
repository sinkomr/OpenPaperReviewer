# Group H: Context and significance

Re-read before this group: Sec. 1, Sec. 4 p. 11, Sec. 7; references [5], [22], [23] (abstracts and relevant sections).

### H-01: Dilution-refrigerator cooling power scales as T²

**Check.** The T² scaling of mixing-chamber cooling power at fixed circulation is the standard textbook result, and the arithmetic (10² = 100) follows. Neither cited source could be opened in this run: [12] (C-013) only as a bibliographic record, and [13] (C-014) is cited with an author, volume, pages and year that belong to a different paper from its DOI and title (the DOI resolves to Wikus and Niinikoski, JLTP 158, 901 (2010)). The scaling holds only while the refrigerator operates as a dilution refrigerator (below roughly 1 K), so it supports moving from 20 to 200 mK, not to 2 K; the paper says "in principle". Confidence is Low because the verdict rests on recollection of the field, not on an opened source.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low

### H-02: Anferov et al. [22]: 62 µs and reduced quasiparticle sensitivity above 160 mK

**Check.** The abstract of [22] reports "coherence times up to 62 µs" and "reduced quasiparticle sensitivity above 0.16 K, where aluminum junction performance deteriorates" [C-002]. Accurately cited.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### H-03: [5]: 11-24 GHz transmons maintain coherence above 200 mK

**Check.** [5] scales "transmon qubits to 11–24 GHz" and finds the qubits "can operate up to approximately 250 mK while maintaining similar performance" [C-001]. Accurately cited.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### H-04: [23]: 72 GHz qubit at 0.87 K with only 4He

**Check.** The abstract of [23] reads "we realize a qubit at 72 GHz cooled to 0.87 K using only 4He" [C-003]. Accurately cited.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### H-05: Characterisation of the dispersive response extended to 2 K, beyond earlier demonstrations

**Check.** The earlier works operated qubits up to ≈250 mK in the microwave and K bands [C-001], measured T1 of Nb trilayer qubits to about 1 K [C-001], and operated a 72 GHz qubit at 0.87 K [C-003]. This paper shows a dispersive signature at 1.6 and 2 K (D-04). Earlier work demonstrated coherent qubit operation, which is a stronger property than a dispersive signature, so the comparison is not like for like; but the sentence claims only that the characterisation of the dispersive response is extended, which is true.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### H-06: Central novelty: quantitative characterisation of the dispersive response up to 2 K

**Claim (verbatim).** "the central novelty of the present study, i.e., the experimental demonstration and quantitative characterisation of a temperature-dependent dispersive response in Nb-based transmon circuits up to 2 K." (Sec. 4, p. 11)

**Internal evidence.** The demonstration up to 2 K rests on Fig. 5 (D-04: supported). The quantitative characterisation is Fig. 6: dressed-resonance frequency and Q are extracted only up to ≈1.25 K (Fig. 6b, last point), the decoupled resonance to ≈1.6 K (Fig. 6a), and the simulation to ≈1.3 K (Fig. 6c). Between 1.25 K and 2 K no number is extracted for the dressed resonance; at 2 K the low-power resonance is "less well defined" (D-03) and no fit is reported. The truncation used in the simulation is shown to converge only up to 1 K (F-07).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A claim of quantitative characterisation to a temperature should come with extracted values (with uncertainties) at that temperature (P-5, P-12).

**Strongest reading.** Experimental demonstration of a dispersive response to 2 K, and quantitative characterisation of its temperature dependence to about 1.25 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a-c, Fig. 5, S3
- **Would settle it:** circle-fit values (or an explanation why fits fail) for the dressed resonance at 1.4, 1.6, 1.8 and 2 K added to Fig. 6b.

### H-07: Multilayer transmons sustain dispersive coupling far beyond Al-based devices

**Claim (verbatim).** "Our results demonstrate that Nb/Al/AlOx /Al/Nb multilayer transmons can sustain dispersive coupling at temperatures far exceeding those accessible to conventional Al-based devices" (Sec. 1, p. 4)

**Internal evidence.** D-04 and G-02: a dispersive signature at 1.6 K and, weakly, 2 K for the Nb device, against substantial degradation by 500 mK for the Al reference. One device each (P-17, P-47).

**Literature.** Al junction performance deteriorates above about 160 mK [C-002]; an Al junction cannot sustain Josephson coupling above the Tc of its electrodes, which the paper gives as about 1.2 K.

**Alternatives.** Device-to-device variation could change the Nb device's limit, but not bring an Al device above Al's Tc. The comparison is therefore robust in direction; its size ("far exceeding") rests on the 1.6-2 K observations.

**Standard practice.** More devices would establish a typical limit (P-47); not needed for "can".

**Strongest reading.** As written, with "can" meaning at least one device did.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 7; C-002

### H-08: Promising technologies for scalable quantum architectures

**Claim (verbatim).** "thereby positioning them as promising technologies for scalable quantum architectures." (Sec. 1, p. 4)

**Internal evidence.** Coherence is measured only to 450 mK, where T1 ≈ 1 µs and T2* ≈ 0.35 µs (Fig. 4); at 2 K only a dispersive signature remains and the paper itself says thermal occupation at these frequencies "remains substantial at 2 K" (Sec. 7). No qubit operation (gates, readout fidelity) is shown above 450 mK.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A significance claim about scalability needs, at a minimum, coherent operation at the elevated temperature; the paper's conclusions acknowledge that higher frequencies, filtering and amplifiers are still required.

**Strongest reading.** The junction technology keeps a coupled response to 2 K, a necessary condition for higher-temperature operation; whether it is a promising route to scalable processors is not tested here.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Sec. 7
- **Would settle it:** coherent qubit operation (T1, T2, gate or readout fidelity) at temperatures above 1 K.

### H-09: Persistence of a coupled microwave response at elevated temperature established

**Claim (verbatim).** "These results establish the persistence of a coupled microwave response at elevated temperature." (Abstract, last sentence)

**Internal evidence.** D-04 (a dispersive signature to 2 K) and E-04 (the dressed-resonance changes are dominated by the resonator-qubit interaction to ≈1.25 K). "Coupled microwave response" is modest wording that these support.

**Literature.** Not needed.

**Alternatives.** As in D-04; excluded by the shape and size of the punchout.

**Standard practice.** As in D-04.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 6a-b

### H-10: A quantitative foundation for higher-temperature architectures

**Claim (verbatim).** "Overall, the results in this present study provide a quantitative foundation for the development of higher-temperature and higher-frequency quantum architectures." (Conclusions, p. 18)

**Internal evidence.** The sentence does not say which quantities form the foundation or what design decision they inform.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A testable form would name the quantity (for example, the measured temperature scale of the dressed shift, ffit, as a design rule for the required qubit frequency at a given temperature).

**Strongest reading.** The paper provides temperature-dependent data and a model that future designs can use; "quantitative foundation" is too vague to test.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 7
- **Would settle it:** a statement of which measured quantity sets which design parameter for higher-temperature circuits.

### H-11: Thermal occupation remains substantial at 2 K

**Check.** At 2 K, hfr/kBT = 0.277/2 = 0.139 and nr = 1/(e^0.139 − 1) ≈ 6.7; hfq/kBT = 0.420/2 = 0.210 and nq ≈ 4.3. Substantial, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group H summary

- Verdicts: 8 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
