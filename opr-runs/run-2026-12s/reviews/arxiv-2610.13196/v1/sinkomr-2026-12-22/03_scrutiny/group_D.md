# Group D

### D-01: THz two-level system

**Claim (verbatim).** "an hBN-encapsulated graphene double quantum dot realizes a two-level system with a transition frequency in the THz spectral range" (Abstract; conclusion p. 13)

**Internal evidence.** Hybridization (B-02) and a model-dependent splitting (C-07). No transition between the two states is driven or observed, and no lifetime or coherence is measured; the paper says the term means transition energy, not driven operation (p. 3).

**Literature.** Larger tunnel couplings, so THz-range splittings, were reported before in DQDs [C-001, C-002].

**Alternatives.** Level broadening: with the fitted Γ, each molecular state has a width near (Γ_L+Γ_R)/2 = 0.16 meV against a 0.6 meV splitting, resolved if the fit holds; for t near 0.09 meV it is not.

**Standard practice.** A two-level system is usually shown by spectroscopy of the transition (P-8).

**Strongest reading.** A tunnel-coupled DQD whose splitting, inferred from a DC line shape, is plausibly of order 0.1 THz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-3, p. 3; C-001
- **Would settle it:** Sub-THz photon-assisted tunneling showing a resonance at hf = 2t.
- **Summary:** A coupled two-level anticrossing is shown; a splitting in the THz range is model-dependent.

### D-02: Three times higher than before

**Claim (verbatim).** "This resonance frequency is approximately three times higher than the values reported to date for two-level systems based on condensed-matter platforms" (Results, p. 11)

**Internal evidence.** Asserted; the comparison rests on the highest value the paper names, 50 GHz (ref 36, p. 3), whose htm ≈ 0.106 meV corresponds to 2t/h ≈ 51 GHz [C-005].

**Literature.** Gräber et al. report t = 310-360 µeV in a nanotube DQD, 2t/h = 150-174 GHz [C-002]. Ref 37 of this paper reports t ≈ 727 µeV in an etched graphene DQD, 2t/h ≈ 0.35 THz (value read in the authors' preprint) [C-001]. Both exceed 0.145 THz.

**Alternatives.** A reply could be that those couplings came from different methods; they are still reported values for condensed-matter two-level systems.

**Standard practice.** A record claim needs a survey of prior values (P-9).

**Strongest reading.** The value is large compared with gate-defined microwave-frequency DQDs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; C-001; C-005
- **Would settle it:** A table of reported tunnel couplings including these works.
- **Summary:** Earlier DQD work reports splittings at and above 0.145 THz.

### D-03: Unexplored range

**Check.** Realizations are few, but the cited ref 37 itself reports molecular states with a tunnel coupling corresponding to a THz-range splitting [C-001], which the sentence does not convey (P-9).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** State what ref 37 reported.
- **Summary:** Little explored, but the one cited work already reports a THz-range coupling.

### D-04: Access to tunneling rates

**Claim (verbatim).** "This approach provides direct access to important parameters of open double quantum dot systems, including tunneling rates" (Abstract; pp. 11, 13)

**Internal evidence.** One cut is fitted (Fig. 3B); C-07 and C-08 show the parameters are not unique under the unstated assumptions. No independent value checks them.

**Literature.** Ref 23 reports photon-assisted tunneling on a single graphene dot over a spectral range larger than 100 GHz [C-004], so that route is not closed at these frequencies, though an interdot measurement is harder.

**Alternatives.** Other parameter sets reproduce the data.

**Standard practice.** A new extraction method is normally validated where an independent measurement exists (P-8, P-14).

**Strongest reading.** DC line shapes with a Landauer model give model-dependent estimates and constraints on t and Γ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-07, C-08
- **Basis:** paper: Fig. 3B; C-004
- **Would settle it:** Validation against microwave photon-assisted tunneling in a weakly coupled setting, or global bias-dependent fits.
- **Summary:** The method gives estimates, not yet a validated determination of t and the rates.

### D-05: Dipole moment

**Claim (verbatim).** "this on-chip-compatible THz two-level system, featuring a large electric dipole moment (𝑑 ≈ 230 nm)" (Discussion, p. 13)

**Internal evidence.** Not measured here. The paper attaches the number to this DQD citing ref 23.

**Literature.** Ref 23 reports d ≈ 230 nm for a single graphene quantum dot from photon-assisted tunneling [C-004].

**Alternatives.** For a DQD at zero detuning the transition dipole is e × L/2, with L the dot separation: about 90 nm × e from Fig. 1B (L ≈ 180 nm), 2.5 times smaller. The full charge-transfer distance, about 180 nm, is closer to the number. Either way the dipole stays large, so the sentence's point survives; what is needed is the right attribution and value.

**Standard practice.** A device parameter should be estimated or measured for the device (P-7).

**Strongest reading.** The DQD likely has a large dipole, of order 100 nm × e.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13, Fig. 1B; C-004
- **Would settle it:** An electrostatic estimate of the DQD transition dipole.
- **Summary:** The 230 nm value belongs to a single dot; this geometry suggests a smaller transition dipole.

### D-06: Ultra-strong coupling outlook

**Claim (verbatim).** "coupling these devices to a THz resonator could enable the exploration of ultra-strong light-matter interactions at the fundamental limit of a single transition coupled to a single cavity" (Abstract; conclusion p. 13)

**Internal evidence.** Worded as 'could enable'. No coupling strength, resonator design, linewidth or cooperativity is estimated for this device.

**Literature.** Cited resonator works were not opened.

**Alternatives.** The wording is conditional and cites resonator work, but a headline outlook still needs the estimate. With the fitted Γ, the half width of a molecular level (about 0.08 meV) is about 0.13 of the 0.6 meV transition, comparable to the coupling-to-frequency ratio of 0.1 usually taken to mark ultra-strong coupling; open leads and dephasing would have to be reduced.

**Standard practice.** An outlook of this reach normally gives an order-of-magnitude g/ω (P-7).

**Strongest reading.** A single-electron DQD is a candidate system for resonator experiments.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: abstract, p. 13
- **Would settle it:** An estimate of g/ω and g/linewidth for a stated resonator.
- **Summary:** Coupling to a resonator is a reasonable outlook; reaching ultra-strong coupling is not argued.

### D-07: Data availability

**Check.** No data, code or repository is in the preprint, and the Supplementary Material it points to is not available (P-1).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 22
- **Would settle it:** Deposit the data and fit code.
- **Summary:** The statement relies on supplementary material that was not supplied.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
