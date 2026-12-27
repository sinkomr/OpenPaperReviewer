# Phase 3: Group C, µSR spectra and simulations

### C-01: Static disorder

**Check.** The oscillation is damped within about one period while a slowly relaxing tail survives, as expected for a broad static field distribution. Stacking faults as the cause is offered as a possibility only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** A strongly damped precession with a persistent tail points to a broad quasi-static field distribution.

### C-02: Agreement with earlier µSR

**Check.** [30] reports weak-transverse-field spectra with a strong early-time dip for x = 0 [C-004]; the agreement is qualitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** Ref. [30] shows a strong early-time dip in weak transverse field for undoped crystals.

### C-03: Same signal at 10 and 190 K

**Check.** Fig. 3 shows a damped oscillation of similar amplitude at 10 and 190 K in both geometries. This is the most direct, model-free evidence against a large change of local magnetic structure between these temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Both temperatures show one damped oscillation and a tail in both geometries.

### C-04: Frequency ratio

**Claim (verbatim).** "a single frequency that is approximately 1.5 times higher at lower temperatures" (III, p. 4)

**Internal evidence.** Frequency is proportional to B. Fig. 6a, 10 K over 190 K: SR UD 1356/757 = 1.8 (most precise set); NSR FB 1361/622 = 2.2; SR FB 1551/996 = 1.6, the noisiest set; fitted curve about 2.0. Fig. 3a first minima: 47 ns / 27 ns = 1.8 (±0.2).

**Literature.** Not needed.

**Alternatives.** None; arithmetic.

**Standard practice.** P-13.

**Strongest reading.** The frequency rises by a factor of about 2 on cooling from 190 to 10 K, still ordinary order-parameter behaviour.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 6a
- **Would settle it:** State the fitted fields at 10 and 190 K.
- **Summary:** The best-resolved data give a 10 K to 190 K ratio of about 1.8, not 1.5; only the noisiest set is close to 1.5.

### C-05: Simulated amplitudes

**Check.** From Fig. 4 the ∥/⊥ precessing-amplitude ratio is 0.48/0.77 = 0.63 for FM and 0.14/0.84 = 0.16 for AFM. This holds for site 2 and dipole fields only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 shows these amplitudes (FM ratio about 0.63, AFM about 0.16).

### C-06: Field ratio of the two states

**Check.** Period read from Figs. 4a and 5 gives a ratio of about 1.8 at equal moment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Simulated frequencies differ by a factor near 1.8.

### C-07: Ordered moment 0.45 µB/Fe

**Claim (verbatim).** "to match our observed oscillation frequency, the moment would need to be 0.45 µB / Fe" (III, p. 4)

**Internal evidence.** The number rescales a dipole-only MuESR field to the data; no uncertainty is given and no M(H) saturation moment of this crystal is shown.

**Literature.** Single-crystal neutrons give 1.11(5) µB/Fe for Fe-deficient crystals with TC near 150 K, and the same paper quotes 1.6 µB/Fe for TC = 220 K material [C-002]. Ratios: 1.11/0.45 = 2.5; 1.6/0.45 = 3.6. In magnetic metals the muon contact hyperfine field can be large [C-009].

**Alternatives.** (i) A contact field partly cancelling the dipole field; (ii) a wrong or incomplete site assignment; (iii) a really reduced moment. Only (iii) gives the paper's reading, and nothing separates them.

**Standard practice.** P-12, P-19, P-4.

**Strongest reading.** As the paper's conditional "would need to be" allows: a dipole-only model at site 2 matches the frequency only if scaled by 0.45/1.8 = 0.25. That is a statement about the model; the inference that the ordered moment is substantially lower is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III; C-002; C-009
- **Would settle it:** DFT contact field at each site and an M(H) saturation measurement on the same crystal.
- **Summary:** Holds as a dipole-only scaling, not as a moment: the value is 2.5 to 3.6 times below reported moments and ignores contact fields.

### C-08: Only site 2 occupied

**Claim (verbatim).** "the most straightforward picture consistent with our measurements requires that only site 2 is occupied" (III, p. 4; Appendix)

**Internal evidence.** Site 1 (lowest energy) predicts almost no precession for P ∥ c in either state, against the data. Site 2 allows it. Site 3 is dropped on energy (0.6 eV) without a simulation. The choice uses the data later used to test the magnetic structure.

**Literature.** Not checked further.

**Alternatives.** Mixed occupation, a contact field that rotates the local field, or site 3.

**Standard practice.** P-20.

**Strongest reading.** With dipole fields only, site 1 alone cannot produce the observed P ∥ c oscillation, and site 2 alone with a ferromagnet can.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Figs. 7, 8
- **Would settle it:** Include contact fields and simulate all three sites; or measure the angle dependence of the precessing amplitude.
- **Summary:** Site 2 is chosen because it fits; it lies 0.25 eV above site 1 and site 3 is never simulated.

### C-09: Amplitudes favour FM

**Claim (verbatim).** "the oscillation amplitude differences between polarization directions we see in the data agree well with the ferromagnetic case, but are inconsistent with antiferromagnetism" (III, p. 5, Fig. 5)

**Internal evidence.** Table II oscillating fraction A1/(A1+A2+A3): NSR 0.049/0.244 = 0.20, SR FB 0.029/0.137 = 0.21, SR UD 0.068/0.189 = 0.36, so ∥/⊥ = 0.56-0.59. Simulated site-2 ratios: FM 0.63, AFM 0.16. This agreement is good and independent of the moment size for a pure dipole field. Fig. 5 itself uses hand-set damping, background (50 %) and A0, so curve overlay adds little beyond the ratio.

**Literature.** Neutron work found no antiferromagnetic reflections and only FM order in Fe3GeTe2 samples [C-002], which supports the conclusion.

**Alternatives.** Site occupation: for 50/50 sites 1+2 (Fig. 8) the FM ratio falls to about 0.24/0.86 = 0.28, half the data. A contact field along c changes the field direction and so the ratio. Ferrimagnetic or other AFM stackings are not simulated.

**Standard practice.** P-7, P-19, P-20.

**Strongest reading.** If muons stop at site 2 and feel only dipole fields, the 10 K amplitude ratio agrees with FM and strongly disfavours the layer-alternating AFM of [21].

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Table II, Appendix
- **Would settle it:** Contact-field calculation and simulation of all sites and competing structures, fitted to the ∥/⊥ ratio.
- **Summary:** Holds for FM against one layered AFM at site 2 with dipole fields; other structures, sites and contact fields are untested.

### C-10: Single frequency favours site 2

**Check.** A single frequency fits, but with σ1 = 37 µs^-1 a second component would be hard to resolve. The appendix states this, so the limitation is at most Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix
- **Would settle it:** Two-frequency fit with a quoted upper bound on the second amplitude.
- **Summary:** One frequency is fitted, but the heavy damping could hide a second, as the paper says.

### C-11: Robustness to 50/50 occupation

**Check.** From Fig. 8 the ∥/⊥ ratio is about 0.28 (FM) and 0.09 (AFM) against 0.56-0.59 from Table II. The ranking survives; the quantitative agreement does not. Fig. 8 is undamped, at 1.8 µB/Fe and never compared with data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Table II
- **Would settle it:** Fit the data with the 50/50 model.
- **Summary:** FM stays closer to the data than AFM, but the FM amplitude ratio is then half the measured one.

## Group C summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-08, C-09
- Registry changes made in this phase: none
