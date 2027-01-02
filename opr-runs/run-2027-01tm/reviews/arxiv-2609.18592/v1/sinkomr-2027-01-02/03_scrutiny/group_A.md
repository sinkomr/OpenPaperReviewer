# Group A: Samples, measurement and raw spectra

### A-01: Extrapolations do not matter

**Claim (verbatim).** "The extrapolations were confirmed not to severely affect the σ1 (ω) spectra at ℏω ∼ 0.01 − 1 eV" (SM S1, p.7)

**Internal evidence.** Stated only. No figure or number. At 10–20 meV R is 0.96–0.98 and the quantities of Fig. 4 depend on 1−R, so the region nearest the Hagen-Rubens join is the most exposed.

**Literature.** σDC is taken from other crystals [C-002].

**Alternatives.** A different σDC would shift σ1 and 1/τ near 10 meV; nothing shown bounds the shift.

**Standard practice.** P-7: a sensitivity test is normal and cheap.

**Strongest reading.** The extrapolations are conventional; their effect is not quantified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM S1
- **Would settle it:** σ1 and m*, 1/τ recomputed with σDC varied by a factor of two and with other high-energy tails.
- **Summary:** No comparison of spectra with different extrapolations is shown.

### A-02: As-grown surface is representative

**Claim (verbatim).** "the as-grown surface and the cleaved surface exhibit nearly identical spectral shapes" (SM S2, p.7)

**Internal evidence.** Fig. S1(a,b), 10 K, read ±0.005: R at 11/20/40 meV is 0.975/0.963/0.954 (as-grown) and 0.948/0.947/0.945 (cleaved). So 1−R is 0.025/0.037/0.046 against 0.052/0.053/0.055: ratio 2.1/1.4/1.2. The plasma edge near 0.1 eV and the phonon agree.

**Literature.** None applies.

**Alternatives.** Calibration error on the ~1 mm² cleaved facet could explain the offset; the SM reports poor signal-to-noise there. It would then set the absolute uncertainty of R at a level that matters for 1/τ.

**Standard practice.** P-3, P-12: one surface of each kind, no repeatability figure.

**Authors' reply.** SM S2 states that the cleaved facet is too small for good signal-to-noise. That explains the choice but also leaves the comparison unable to show agreement, and the 1/τ conclusions do not carry the caveat.

**Strongest reading.** Both surfaces show the same edge and phonon; their low-energy absorptivity and its energy dependence are not shown to agree. The text deems the cleaved surface the better measure of the bulk.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S1
- **Would settle it:** Reflectivity of a cleaved facet with a microscope setup, giving absolute 1−R to about 0.5% at 10–50 meV, then the same Drude analysis.
- **Summary:** Shapes agree above about 80 meV, but below 40 meV 1−R of the cleaved surface is about twice as large and flatter.

### A-03: Polishing degrades the spectrum

**Check.** Fig. S1(c) lacks the dip at 0.13 eV seen on the other surfaces and the phonon feature is much weaker.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM Fig. S1(c)
- **Summary:** Fig. S1(c) shows the edge and dip washed out and the phonon weakened.

### A-04: Plasma edge in σ1

**Claim (verbatim).** "the drop in σ1 (ω) of ∼ 0.1 eV corresponds to the plasma edge caused by carriers" (p.2)

**Internal evidence.** R drops steeply at 0.1 eV (Fig. 1a1). σ1 falls smoothly from 10 meV to a minimum near 0.1 eV.

**Literature.** Kunze et al. locate a screened plasma energy from ε1 = 0 near 700 cm⁻¹ (0.087 eV) for CeAlSi at room temperature, consistent with an edge near 0.1 eV [C-001].

**Alternatives.** Not needed.

**Standard practice.** ε1 zero crossing or loss function would show it.

**Strongest reading.** The reflectivity edge near 0.1 eV is a carrier plasma edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Would settle it:** Drude-Lorentz decomposition giving the screened plasma energy.
- **Summary:** The plasma edge is the reflectivity step; the σ1 minimum is where the Drude tail meets the interband onset.

### A-05: Low carrier density from Weyl pockets

**Claim (verbatim).** "This supports the conclusion that the carriers originate from the low density of states near Weyl points." (p.2)

**Internal evidence.** A screened edge near 0.1 eV depends on n/m* and ε∞; it does not give n by itself, although the text reasons from ωp² ∝ n alone.

**Literature.** Piva et al. fit 5.9×10¹⁹ holes and 2.5×10¹⁹ electrons cm⁻³ at 2 K [C-003]: low density, two carrier types. The paper's own calculation puts the nodes 131–174 meV above E_F (SM Table I).

**Alternatives.** Carriers from non-Weyl pockets, or impurity doping.

**Standard practice.** P-15.

**Strongest reading.** CeAlSi is a low-carrier-density semimetal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2; C-003
- **Would settle it:** Band-resolved Fermi surface of these crystals from quantum oscillations, compared with node positions.
- **Summary:** A low edge supports a semimetal with few carriers, not that they come from states at Weyl points.

### A-06: Fano phonon indicates coupling

**Claim (verbatim).** "the asymmetric shape of the phonon peak, which is characteristic of the Fano effect [24], suggests an interaction with carriers" (p.2)

**Internal evidence.** Fig. 1(b2) shows a narrow peak on a sloping background, shifting from about 0.0516 to 0.0523 eV on cooling. Any asymmetry is small and unquantified.

**Literature.** The Fano formula [24] is cited as theory; not opened, not relied on here.

**Alternatives.** Sloping background or noise.

**Standard practice.** P-2: a fit is the normal demonstration.

**Strongest reading.** A TO phonon is resolved and hardens on cooling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b2)
- **Would settle it:** Fano fit with q and its uncertainty at each temperature.
- **Summary:** No line-shape fit or asymmetry parameter is given and the asymmetry in Fig. 1(b2) is not evident.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
