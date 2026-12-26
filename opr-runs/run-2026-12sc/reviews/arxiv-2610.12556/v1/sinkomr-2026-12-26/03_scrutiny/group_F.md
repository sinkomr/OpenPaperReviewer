# Group F: literature, conclusions and outlook

### F-01: exfoliated hBN loss tangent

**Claim (verbatim).** "Flakes of hBN exfoliated from bulk crystals have tan δ of 5 × 10−6 in the single-photon regime [38]." (Sec. I, p. 2)

**Internal evidence.** The paper gives 5e-6 as a value.

**Literature.** Ref. [38], preprint version, says the loss tangent is at most in the mid-1e-6 range, from hBN parallel-plate capacitors in resonators and qubits [C-005].

**Alternatives.** None.

**Standard practice.** Quote bounds as bounds (P-9).

**Strongest reading.** Exfoliated hBN has loss tangent at most about mid-1e-6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Reword as an upper bound.
- **Summary:** The source gives an upper bound, not a value.

### F-02: hBN established as low-loss dielectric

**Claim (verbatim).** "The results establish epitaxial, few-layer hBN as a low-loss dielectric compatible with superconducting circuits" (Conclusion, p. 8)

**Internal evidence.** Resonator loss with the film is 4.5e-6 (power) and FδTLS 5.5e-6. These include a participation of order 7e-4 for the modeled 6 nm region. The only material-level number the paper derives is δ = 5.7e-3 for that region (D-02), about 1000 times the exfoliated-hBN figure.

**Literature.** Exfoliated crystals give at most mid-1e-6 [C-005]; this says nothing about a 3 nm MBE film.

**Alternatives.** A lossy 3 nm layer can leave resonator loss near 1e-6 purely because it stores little of the energy.

**Standard practice.** A low-loss material claim needs a film loss tangent or bound isolated from participation (P-18), and a characterized film (P-20).

**Strongest reading.** Placing this film under the Nb in this CPW geometry left resonator loss at a few times 1e-6 on one chip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.C; paper: Fig. 3
- **Would settle it:** A parallel-plate or participation-series measurement of the film loss tangent.
- **Summary:** Low resonator loss at tiny participation does not show that the material has low loss.

### F-03: minimal degradation of quality factor

**Claim (verbatim).** "demonstrate hBN can be added to the conventional superconducting qubit stack with minimal degradation of the quality factor." (Abstract, p. 1)

**Internal evidence.** Median lowest-power loss rises from 1.65e-6 to 4.50e-6, so median Qi falls from about 6.1e5 to 2.2e5, a factor 2.7; FδTLS rises 1.6 times.

**Literature.** None needed.

**Alternatives.** Chip-to-chip differences (A-05, C-04) make the size of the hBN contribution uncertain in either direction.

**Standard practice.** Say minimal relative to what; no qubit or junction was made (P-9, P-12).

**Strongest reading.** A chip with the film keeps resonator loss in the low 1e-6 range, well below typical deposited dielectrics, with Qi lower by about 2.7 times than the control.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 4c
- **Would settle it:** State the factor; test transmons with and without the film.
- **Summary:** A 2.7-fold drop in Qi is measurable, not minimal, and no qubit stack was tested.

### F-04: feasible without significantly degrading performance

**Claim (verbatim).** "supports the feasibility of leveraging the thermal transport properties of hBN for quasiparticle burst suppression without significantly degrading device performance." (Conclusion, p. 8)

**Internal evidence.** No thermal or phonon measurement is made. Loss rises 1.6 to 2.7 times, TLS noise about 6 times (E-05) and slow frequency fluctuations appear (E-06).

**Literature.** No source in the paper measures phonon transmission through this film.

**Alternatives.** A 3 nm layer may not scatter the relevant phonons appreciably; the film is also removed in the gaps. Neither is tested.

**Standard practice.** Performance includes noise and stability, which matter for the sensor use the paper names (P-9).

**Strongest reading.** The added loss does not by itself rule out trying the film for phonon suppression; thermal effect and device impact are untested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. III–IV
- **Would settle it:** Phonon-transmission or quasiparticle-burst measurements with and without the film.
- **Summary:** Only loss is measured, and noise and stability worsen.

### F-05: would maximize phonon collection

**Claim (verbatim).** "The same technique applied to quantum sensors would maximize phonon collection by blocking phonons from entering passive metal films." (Abstract, p. 1)

**Internal evidence.** No measurement, model or estimate of phonon transmission is given.

**Literature.** The introduction presents it as a proposal ("We posit", Sec. I; "We hypothesize", Fig. 1 caption); the abstract states it as what the technique would do. No measured result or conclusion rests on it.

**Alternatives.** Whether a 3 nm layer blocks athermal phonons depends on their wavelength and on interface quality; not addressed.

**Standard practice.** A transport estimate or measurement (P-9).

**Strongest reading.** A hypothesis motivating future work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: abstract, Sec. I
- **Would settle it:** A phonon-collection efficiency measurement with a patterned film. It is not marked headline because no measured result in the title or abstract depends on it.
- **Summary:** An untested outlook, framed as a hypothesis in Sec. I, that needs rewording but changes no conclusion.

## Group F summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
