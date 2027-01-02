# Group D: Simulations

### D-01: Out-of-plane moments at the IPAFM/TI interface

**Claim (verbatim).** "The simulations uncover that, under the modulation of a MTI block, significant OOP interlayer magnetic moments emerge at the IPAFM/TI interface" (p.4)

**Internal evidence.** Fig. 3b (non-magnetic MTI) gives at most ≈0.03; Fig. 3c,d give up to ±0.13. The size and sign change non-monotonically with E0: AF case +0.12 at 233 meV, −0.06 at 200 meV, ≈0 at 267 meV, ≈0.01 at 300 meV. Large moments occur only at particular alignments.

**Defence.** The paper says on p.4 that the surface states "sensitively depend on the band alignment (see Fig. 3b-d)", so the dependence is a stated limitation.

**Literature.** Ref. [35] was not opened.

**Alternatives.** Finite-size or k-sampling oscillation; multiple energy minima. Convergence is not reported in the main text (SI III not available).

**Standard practice.** Convergence and parameter-sensitivity tests.

**Strongest reading.** In this model a magnetic third block can induce an interface Mz for some band alignments.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b–d
- **Would settle it:** convergence tests and a finer E0 scan.
- **Summary:** Interface moments appear only at some band alignments and change sign between them.

### D-02: Switching up to TN of MnTe

**Claim (verbatim).** "which is responsible for the magnetic switching at temperatures extending to TN of IPAFM." (p.4)

**Internal evidence.** The calculation minimizes a ground-state energy; no temperature enters, and no switching or torque is computed.

**Literature.** None needed.

**Alternatives.** Non-magnetic switching (E-01) or the buffer (C-07).

**Standard practice.** Finite-temperature and torque calculations.

**Strongest reading.** A static interface moment can exist in the model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.4; Fig. 3
- **Would settle it:** a finite-temperature calculation.
- **Summary:** A ground-state calculation says nothing about switching or its temperature range.

### D-03: Robust moment and surface gap far below the Dirac point

**Claim (verbatim).** "for the AF and paramagnetic (PM) cases of the MTI block, a robust OOP magnetization and surface state gap exists even when the chemical potential is well below the Dirac point" (p.4–5)

**Internal evidence.** At E0 = 200 meV, the value the text names as the valence-band top, Fig. 3 gives ≈−0.06 (AF) and ≈−0.015 (PM). The PM value is close to the non-magnetic noise scale. No band structure or gap is shown.

**Literature.** None needed.

**Alternatives.** The gap may be in the SI.

**Standard practice.** Show the spectrum (P-5).

**Strongest reading.** A small interface Mz remains at E0 = 200 meV in the AF case.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** surface spectra showing the gap at each E0.
- **Summary:** The moment at E0 = 200 meV is weak in the PM case and no gap is shown.

### D-04: Interface moment with a paramagnetic MTI block

**Claim (verbatim).** "there are nontrivial OOP magnetic moments at the IPAFM/TI interface even when the MTI block is in the PM (e.g. above TN for MBAT) state." (p.5)

**Internal evidence.** In Fig. 3d, labelled "MTI = PM", the MTI layers carry a uniform Mz ≈ −0.15, several times the staggered amplitude (±0.04) of the AF case. That is a spin-polarized (ferromagnetic) block, not a paramagnet above TN.

**Literature.** A paramagnet has zero mean moment without a field.

**Alternatives.** An applied or induced polarization in the model, described in SI III, not available.

**Standard practice.** Represent a paramagnet by zero mean or disordered moments (P-5).

**Strongest reading.** With a polarized MTI block, interface moments appear at some E0.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** the definition of the PM configuration, and a run with zero mean MTI moment.
- **Summary:** The block labelled paramagnetic carries a large uniform moment, so the run does not show what happens above TN.

## Group D summary
- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
