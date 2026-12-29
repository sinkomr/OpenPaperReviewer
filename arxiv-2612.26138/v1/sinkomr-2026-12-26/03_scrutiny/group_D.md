# Group D: Two-band calculation and interband constraint

### D-01: Model produces extra features

**Claim (verbatim).** "A phenomenological two-band electron–phonon calculation with fixed 𝑑-wave gaps shows that OP–IP0 scattering can produce additional self-energy peaks or shoulders." (Abstract; Fig. 4)

**Internal evidence.** Fig. 4a,b. I re-implemented Eqs. A9–A16 and A18–A19 with Tables I and II. ReΣ reproduces Fig. 4a closely (IP0 with interband: peaks near 68 and 96 meV, about 47 and 50 meV high; without: one peak near 99 meV).

**Literature.** The approach follows ref. [19] [C-005], with the anomalous coupling set to zero, as stated.

**Alternatives.** Not applicable: a statement about the model.

**Standard practice.** P-1: parameters are tabulated in enough detail to reproduce; code is not provided.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4, App. A, Tables I, II; C-005
- **Summary:** Independent re-implementation gives the same additional structures.

### D-02: Calculated anomalies

**Check.** My re-implementation gives OP peaks near 66 and 95 meV (weaker, from the 70-meV intraband mode) and an IP0 intraband peak near 99 meV, matching Fig. 4a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the stated parameters.

### D-03: Nodal and off-nodal model kinks

**Check.** Follows by construction: one Σ(ω) per band for all cuts, which the paper states; the local gap enters only the spectral function.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True of the model, as the paper explains.

### D-04: Constraint on interband channels

**Claim (verbatim).** "The absence of resolved secondary features constrains the corresponding mode-resolved OP–IP0 scattering channels within the model and experimental resolution." (Abstract; Secs. IV, V)

**Internal evidence.** No model–data comparison, detection limit or bound is given; the paper calls the constraint qualitative. Of the four interband channels, three produce structure at an energy where the intraband terms already have one: OP←IP0 (70 meV) near 99 against OP←OP (70) near 96; OP←IP0 (40) near 69 against OP←OP (40) near 66; IP0←OP (70) near 96 against IP0←IP0 (70) near 99. Only IP0←OP (40 meV) gives a new energy. The intraband-only model already predicts a separate OP structure near 96–100 meV (about 20 meV component), which is not clearly resolved in the data either (Fig. 2b has only a short plateau near 100 meV, comparable to the scatter; see B-03); so failing to resolve it cannot be read as weak interband coupling.

On the extracted near-nodal points, IP0 ReΣ departs from a straight line by about 2 meV rms between 45 and 92 meV, while the IP0←OP (40) term at λ = 0.25 departs by up to 7 meV. That channel at that strength is disfavoured; much weaker coupling would not be seen.

**Literature.** Ref. [21] reports an inner-plane shoulder of this kind in Bi2223 [C-003].

**Defence.** The paper says the constraint is qualitative, for the assumed parameters and for distinguishable channels, that other contributions may overlap existing anomalies (Sec. IV), and that IP1 is omitted (App. A). It does not say which channel is distinguishable beyond naming OP features near 105 meV and IP0 features near 70 meV, and the first of these falls on the intraband OP structure in its own calculation. The Abstract and Sec. V carry the constraint without that restriction.

**Alternatives.** OP and IP0 are not adjacent planes (IP1 lies between), so weak OP–IP0 scattering is expected on spatial grounds; IP1 channels are omitted, as stated. A model that also misses the measured amplitudes (IP0 ReΣ peak about three times OP; model peaks similar or reversed) limits what its non-observed features imply.

**Standard practice.** P-13, P-14.

**Strongest reading.** With Table I values, an IP0 structure from 40-meV scattering into OP states would probably be visible and is not. No other channel is constrained, and no coupling bound follows.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Figs. 2b,c, 4a; C-003
- **Would settle it:** Fit measured ReΣ (both bands, stated noise) with the model, with interband couplings free, and report upper limits per channel.
- **Summary:** Only one of four channels has a distinct, plausibly detectable signature; no limit is derived.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
