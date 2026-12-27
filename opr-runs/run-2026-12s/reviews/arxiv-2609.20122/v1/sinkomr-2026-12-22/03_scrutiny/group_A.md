# Group A: Excitation and measurement

### A-01: Pump spectrum covers the resonance

**Check.** Fig. 1(d) shows the spectrum peaking near 0.9 THz with near-maximal amplitude at 0.84 THz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d)
- **Summary:** The measured EOS spectrum covers 0.84 THz.

### A-02: Timing preserved between field and magnon

**Claim (verbatim).** "all scans are referenced to a common delay-stage origin, preserving the relative timing between the incident THz field and the coherent magnon response across all temperatures" (p. 2)

**Internal evidence.** A common stage origin is stated. How t = 0 at the sample was found is not: the field was characterized by EOS in a GaP crystal, and nothing is said about the cryostat, sample position or the 100 µm thickness. The fit phases differ between temperatures (153°, −165°, 177°, 173°, −131° from the Fig. 2a fit curves), and Fig. 4a (10 K) differs from Fig. 2a (9 K) by about a quarter period. The Fig. 4a trace correlates best with the 9 K trace of Fig. 2a when shifted by about 0.24 ps (r ≈ 0.8–0.9, depending on smoothing).

**Literature.** MnO has ε0 ≈ 20.6 at low temperature and ε∞ ≈ 4.85 [C-003], giving n(THz) ≈ 4.5 and n(800 nm) ≈ 2.2. Walk-off over 100 µm: (4.5 − 2.2) × 1.0e-4 m / 3.0e8 m/s ≈ 0.78 ps, or 0.65 of the 1.20 ps period.

**Alternatives.** Drift of the delay origin, different origins for the two figures, or processing of the Fig. 4a trace; nothing in the paper separates these.

**Standard practice.** P-4, P-13: time zero at the sample position and a walk-off model are needed before an absolute phase is interpreted.

**Strongest reading.** Scans share a mechanical delay origin; the phase relative to the field inside the sample is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 4a; C-003
- **Would settle it:** An in-situ time-zero measurement at the sample position, with the origin used in each figure stated, and a propagation model for the 100 µm crystal.
- **Summary:** Time zero at the sample is undocumented, walk-off is ignored, and two figures disagree in phase.

### A-03: Parity forbids linear electric-dipole excitation

**Check.** For the rock-salt lattice with type-II order the zone-centre magnon is parity-even, so a linear electric-dipole matrix element vanishes. Ref. 14's abstract reports a refinement of the ordered state in monoclinic C2 with small Mn and O displacements [C-011], a group without inversion, which the paper does not discuss; an expert should weigh that. No experimental consequence is shown here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-011
- **Summary:** Standard selection rule for the average centrosymmetric structure; one cited refinement deserves a sentence.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
