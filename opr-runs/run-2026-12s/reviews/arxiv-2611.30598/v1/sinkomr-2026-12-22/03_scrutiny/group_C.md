# Phase 3: Group C, Bias-dependent photoemission

### C-01: Co3+/Co4+ from the zero-bias fit

**Claim (verbatim).** "The best fitting of this PE spectra reflects the presence of Co 3+ and 4+ charge states in the system"

**Internal evidence.** Eight Gaussian-like components (Fig. S2a, Table-1) with 1.0 eV between the Co3+ and Co4+ main lines, less than the width of the measured peak. Constraints, background and line shape are not given (P-2). No Co spectrum of an LCO single film under the same conditions (P-5).

**Literature.** The fit references listed in the supplement were not read.

**Alternatives.** One Co3+ line shape with its own asymmetry and satellite, or Co2+ from vacancies, may fit as well; no comparison is shown.

**Standard practice.** Constrained fits compared with a single-valence reference (P-2).

**Strongest reading.** The spectrum can be decomposed this way.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2a, Table-1
- **Would settle it:** The same HAXPES on an LCO film, with stated fit constraints.
- **Summary:** A multi-component fit without reference or constraints does not establish two valences.

### C-02: O 1s shift as extra electrons on oxygen

**Claim (verbatim).** "The binding energy position of O1s is 529.5 eV in the presence of zero biasing, which is shifted towards lower binding energy position at 529.2 eV ... This reflects the appearance of the extra electrons at oxygen sites"

**Internal evidence.** The shift is visible in Fig. 3c. The stack is under 9.5 V, so core levels move with the local electrostatic potential at each depth; no correction or internal reference (Au 4f, La or Bi core levels) is shown (P-14).

**Literature.** No source needed: electrostatics.

**Alternatives.** A potential shift under bias, which moves all levels of a layer together; a change in the weighting of the LCO and BFO oxygen signals. Neither is excluded. The authors could reply that a potential drop would reverse at −9.8 V, where the peak does not move; with unequal, leaky junctions the drop need not be symmetric, so only reference levels can decide.

**Standard practice.** Bias-dependent reference core levels (P-14).

**Strongest reading.** The O 1s line moves by about −0.3 eV at +9.5 V.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** La 3d, Bi 4f and Au 4f spectra at each bias.
- **Summary:** The shift is not separated from the electrostatic potential drop.

### C-03: No change at negative bias

**Claim (verbatim).** "there is no significant change when negative biasing is applied to the same sample"

**Internal evidence.** Fig. 3 at 600 dpi: at −9.8 V the Co 2p3/2 high-binding-energy side (782-787 eV) lies clearly below the 0 V curve, by an amount comparable to the rise at +9.5 V; the O 1s shoulder near 528.5 eV present at 0 V is gone; the Fe 2p3/2 maximum sits near 710.0 eV against about 710.4 eV at 0 V (reading ± 0.3 eV), and the 712-716 eV region is lower (P-9).

**Literature.** Not a literature question.

**Alternatives.** Beam or bias history between scans could also cause changes; the order of scans and a return to 0 V are not reported.

**Standard practice.** Repeat 0 V spectra after each bias (P-5).

**Strongest reading.** Negative bias changes the spectra differently from positive bias.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b-d
- **Would settle it:** Quantitative fits at −9.8 V with a return to 0 V.
- **Summary:** The plotted −9.8 V spectra differ visibly from the 0 V spectra.

### C-04: Bias enhances Co to Fe transfer

**Claim (verbatim).** "The charge transferring between Co and Fe ions gets further enhanced by electric biasing across the bilayer in the low temperature region"

**Internal evidence.** Core-level line shapes change at +9.5 V (Fig. 3). The valence reading comes from the fits in Table-1 (C-05), which have the problems set out there. No return to 0 V, no repeat, no single-layer film under bias (P-5). Current at bias is not reported, although Fig. S3a shows the bilayer is very leaky.

**Literature.** The paper cites [38] for HAXPES of gated interfaces; it was not read. The cited Hill et al. concerns HfO2-based films and says nothing on Fe [C-008].

**Alternatives.** Electrostatic potential gradients across 5 nm LCO and 15 nm BFO broaden and shift each line depending on depth weighting; leakage current, heating or charging; field-driven oxygen-vacancy motion. None is excluded. The one-polarity response (main peaks move at +9.5 V, not at −9.8 V) is the best reply available to the authors against pure potential shifts, but a leaky junction also gives an asymmetric voltage drop.

**Standard practice.** Separate rigid and chemical shifts using reference levels; reversibility (P-5, P-14).

**Strongest reading.** The HAXPES line shapes of the biased stack differ from the unbiased ones.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3, Table-1
- **Would settle it:** Operando HAXPES with reference core levels, return to 0 V, measured current, and single-layer controls.
- **Summary:** Line-shape changes under bias are not separated from potential drops, and the valence fits are not physical.

### C-05: Size of the bias-induced valence change

**Claim (verbatim).** "indicate that Co which initially possessed dominant of 3+ charge state compared to 4+ charge state, upon electric biasing has dominant 4+ charge state"

**Internal evidence.** Table-1: Co4+ share 43 % → 76 %, Fe2+ share 26 % → 55 %. Implied charge (a = 3.9 Å, so 1 e per a² = 105 µC/cm²): Co, 0.33 × 13 unit cells (5 nm) = 4.3 e/a² ≈ 450 µC/cm²; Fe, 0.29 × 37 unit cells (15 nm) = 11 e/a² ≈ 1100 µC/cm². A parallel-plate estimate with all 9.5 V across 15 nm of BFO and ε_r ≈ 100 (assumed) gives ε0·ε_r·V/d ≈ 56 µC/cm², 8-20 times less. Even if HAXPES weighting favoured the top of the BFO (mean free path ~8 nm assumed), a 29-point rise needs several unit cells fully reduced, several hundred µC/cm². The Co and Fe numbers also disagree with each other. In the +9.5 V fits the 2p3/2:2p1/2 area ratios are 2.4 (Co3+), 3.2 (Co4+), 2.9 (Fe2+) and 2.5 (Fe3+) instead of about 2 (statistical weight). Fe satellites are fitted only at +9.5 V, so the two Fe models differ; main lines alone give Fe2+ 26 % → 47 % (P-2, P-9, P-13).

**Literature.** Electrostatic estimate is the review's own; no outside source.

**Alternatives.** A steady leakage current with non-equilibrium valences could evade the capacitor bound, but then this is not stored transferred charge and no current is reported. Fit freedom is the simpler explanation.

**Standard practice.** Constrained fits applied identically at all biases, with uncertainties (P-2, P-3).

**Strongest reading.** The fitted component areas change with bias.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table-1, Fig. S2, S3a
- **Would settle it:** Refit with fixed spin-orbit ratio and one model for all biases, and check the sheet charge against electrostatics.
- **Summary:** The implied sheet charge far exceeds what the bias can hold, and the fits break the 2p area ratio.

### C-06: Unidirectional transfer

**Claim (verbatim).** "the transfer of charge (electron) follows uniaxial direction i.e. from Co ion to Oxygen."

**Internal evidence.** Rests on the claim that negative bias does nothing (C-03), which the plots do not bear out, and on the valence reading (C-04, C-05).

**Literature.** No source.

**Alternatives.** The NbSTO/BFO junction and unequal electrodes make the voltage drop differ with polarity; no I-V at 20 K or in the HAXPES cell is shown.

**Standard practice.** Bias sweeps of both polarities with current monitoring and reversibility (P-5).

**Strongest reading.** The response of the spectra is not symmetric in bias polarity.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-03, C-04
- **Basis:** paper: Fig. 3b-d
- **Would settle it:** Voltage series of both signs with quantitative fits and reference levels.
- **Summary:** Direction rests on a null at negative bias that the data do not show.

## Group C summary

- Verdicts: 0 Supported, 0 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-05
- Registry changes made in this phase: none
