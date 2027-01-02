# Scrutiny, group D: DFT

### D-01: Volume range in DFT

**Claim (verbatim).** "The unit cell volume (V) was systematically varied from −5% ( V V−V0 0 ) to 0% relative to the ambient experimental value" (Sec. VI; Tables II–IV)

**Internal evidence.** At 21.7 GPa Fig. 4b gives a = 5.073 Å = 0.950 × 5.340 and c = 18.81 = 0.950 × 19.80; Fig. 4a gives 419 Å3 = 0.857 × 489. A 3rd-order Birch–Murnaghan with B = 102.8 GPa and B′ = 4 (my assumed B′) gives 5.8 GPa at V/V0 = 0.95 and 21.5 GPa at 0.857, so the quoted 21.7 GPa belongs to −14%.

**Literature.** None needed.

**Alternatives.** None: the plotted values are self-consistent.

**Standard practice.** State strain and volume change correctly.

**Strongest reading.** Calculations were made near −14% volume (−5% linear).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4b; paper: Table I
- **Would settle it:** Correct the text and table labels.
- **Summary:** The plotted compressed cell has V ≈ 419 Å3 against 489 Å3, −14%; the 5% is in lattice parameter.

### D-02: Ferromagnetism favoured

**Claim (verbatim).** "show FM configuration remained energetically favored" (Sec. VI.A)

**Internal evidence.** Only the conclusion is stated, and it is not said at which volumes.

**Literature.** FM order at ambient pressure is established [C-004].

**Alternatives.** Other AFM or non-collinear states may be lower under pressure.

**Standard practice.** Energy differences against volume.

**Strongest reading.** FM was preferred over one unspecified AFM state.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. VI.A
- **Would settle it:** Table of energy differences against volume.
- **Summary:** No energies and no description of the antiferromagnetic arrangement are given.

### D-03: GGA ambient lattice

**Check.** 5.33 vs 5.34 Å, 19.78 vs 19.80 Å, 488.26 vs 488.89 Å3 in Table I.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** GGA a, c and V differ from experiment by about 0.2% or less.

### D-04: Compressibility

**Claim (verbatim).** "indicating that the chosen exchange–correlation treatment captures the underlying compressibility and elastic response of Fe3 Sn2 with high fidelity" (Sec. VI.A)

**Internal evidence.** 102.8/79 = 1.30, a 4.8σ difference. GGA+U values (81.6, 80.1) match the measurement better. Table I lists experimental B as "not available". The p–V points still agree within about 1% to 22 GPa, since B′ compensates.

**Literature.** None needed.

**Alternatives.** Different B′ and fit ranges.

**Standard practice.** Compare B and B′ directly.

**Strongest reading.** GGA volumes agree with experiment within about 1–1.5% to 22 GPa; its B0 does not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; paper: Sec. II; paper: Fig. 1c
- **Would settle it:** Give GGA B′ and refit experiment with it.
- **Summary:** The GGA bulk modulus is 102.8 GPa against the paper's own measured 79 ± 5 GPa, which Table I omits.

### D-05: a(p) and c(p)

**Claim (verbatim).** "the individual lattice parameters a(p) and c(p), extracted at each volume, exhibit pressure dependence consistent with experimental observations" (Sec. VI.A, Fig. 4b)

**Internal evidence.** Sec. VI fixes c/a while scaling, so the split of compression between a and c is not predicted. Experimental c/a goes from 3.709 to about 3.67; c(theory) − c(exp) is about 0.15–0.2 Å near 10–16 GPa.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Relax c/a at each volume.

**Strongest reading.** Trends agree qualitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; paper: Sec. VI
- **Would settle it:** Relax the cell shape at each volume.
- **Summary:** c/a was held fixed in the calculation, and c differs by up to about 0.2 Å at 10–16 GPa.

### D-06: DFT moment agrees with XES

**Claim (verbatim).** "A gradual decrease in the moment, in line with the XES outcome" (Sec. VI.B, Fig. 6; Sec. VII)

**Internal evidence.** Fig. 6: 2.14 → 1.90 µB, smooth and nearly linear. Fig. 2b: no change to 16 GPa, step by 21 GPa. Only the sign of the change agrees. The calculation keeps R-3m throughout.

**Literature.** None.

**Alternatives.** The step may belong to the structural change, which the calculation excludes.

**Standard practice.** Compute the proposed high-pressure phase.

**Strongest reading.** DFT gives a modest gradual moment reduction in the rhombohedral phase and no spin transition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6; paper: Fig. 2b
- **Would settle it:** Moment of the high-pressure candidate structure.
- **Summary:** DFT gives a smooth 11% fall; XES shows flat values to 16 GPa and then a step.

### D-07: Exchange remains ferromagnetic

**Claim (verbatim).** "isotropic ferromagnetic exchange interactions remain robust under compression" (Abstract; Sec. VI.B, Table II)

**Internal evidence.** Table II: 16.2, 22.4, 23.6 → 16.8, 25.9, 17.4 meV.

**Literature.** Method cited to [35], [36], not opened.

**Alternatives.** Longer-range couplings are not reported.

**Standard practice.** Convergence and range of couplings.

**Strongest reading.** Within GGA and LKAG, the three leading couplings remain ferromagnetic.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Summary:** All three leading couplings stay positive and of order 17–26 meV.

### D-08: Exchange strengthens

**Claim (verbatim).** "the exchange interactions, particularly J2 , become stronger" (Sec. VI.B, Table II)

**Internal evidence.** J1 +4%, J2 +16%, J3 23.61 → 17.36 meV (−26%). The unweighted sum falls from 62.2 to 60.1 meV. The conclusion's "even slightly enhanced" is likewise not shown without coordination numbers.

**Literature.** None.

**Alternatives.** Multiplicity weighting could change the sum.

**Standard practice.** Give coordination numbers and the weighted sum.

**Strongest reading.** J1 and J2 increase; J3 decreases.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II
- **Would settle it:** Report the J0 sum.
- **Summary:** J3, the largest ambient coupling, falls by 26%.

### D-09: SOC anisotropy and DMI enhanced

**Claim (verbatim).** "pressure enhances spin–orbit– driven magnetic anisotropy and Dzyaloshinskii–Moriya interactions" (Abstract; Sec. VI.B, Tables III, IV)

**Internal evidence.** Vector norms in Table IV recompute correctly. MAE +53%; |D2| 0.48 → 0.92, |D3| 0.40 → 0.53, |D1| 0.21 → 0.18.

**Literature.** Method papers not opened.

**Alternatives.** Dependence on U, k-mesh and fixed c/a is not shown.

**Standard practice.** State MAE normalisation and convergence.

**Strongest reading.** Within this model at two volumes, both increase on the whole.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table III; paper: Table IV
- **Summary:** MAE rises from 0.86 to 1.32 meV and the second and third DM vectors grow.

### D-10: Favouring non-collinearity

**Claim (verbatim).** "favoring non-collinear magnetic configurations" (Abstract; Sec. VI.B; Sec. VII)

**Internal evidence.** D2/J2 = 0.48/22.37 = 0.021 → 0.92/25.88 = 0.036, a canting scale of about 1–2° (angle ~ D/J, order-of-magnitude estimate for competing with FM exchange; bond sums may cancel further). Table III gives an in-plane easy axis with degenerate a and b. No spin-configuration energies or spin-dynamics calculation is made.

**Literature.** None.

**Alternatives.** Frustration or longer-range exchange could give non-collinearity; not computed.

**Standard practice.** Minimise the spin Hamiltonian.

**Strongest reading.** Enhanced DMI could favour slightly canted states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables II-IV
- **Would settle it:** Ground state of the computed spin Hamiltonian at both volumes.
- **Summary:** D/J of at most about 0.04 supports only a canting of order a few degrees, and a stronger easy-plane term favours collinear in-plane order.

### D-11: DFT explains the tilted phase

**Claim (verbatim).** "These effects favor a canting of the magnetic moments away from the c axis and provide a natural explanation for the pressure-induced stabilization of the tilted magnetic phase observed by XMCD." (Sec. VII)

**Internal evidence.** The measured reduction to about 40% of ambient would need tilts near 60–67° (arccos 0.46 or 0.39). DMI cannot give that. The growth of MAE could shift the reorientation temperature up, but no temperature dependence is computed, and at T = 0 the model is already easy-plane at ambient pressure.

**Literature.** Reorientation involves competing K1 and K2 [C-003].

**Alternatives.** Lattice-driven change of K1, K2 in the real structure.

**Standard practice.** Compute K1, K2 against volume and relate to temperature.

**Strongest reading.** MAE growth is consistent in sign with a higher reorientation temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables III, IV; paper: Fig. 3d
- **Would settle it:** K1 and K2 against volume with a temperature-dependent model.
- **Summary:** Stronger easy-plane anisotropy is a plausible direction; DMI canting is far too small and no finite-temperature or tilt calculation is done.

### D-12: Progressive tilting seen by XMCD

**Claim (verbatim).** "our XMCD measurements, which reveal a progressive tilting of the ferromagnetic component away from the c-axis under pressure" (Sec. VI.B)

**Internal evidence.** 300 K: 1.96, 1.98, 1.55, 1.64, 1.69 then 0.55. 30 K: flat about 0.7 from 5 to 31 GPa. 100 K: step between 1 and 17 GPa. The Sec. V text itself says 300 K moments keep their orientation.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** Only the 100 K isotherm changes below 20 GPa. The conclusions (Sec. V, Sec. VII) rest on the three isotherms as plotted, not on a progressive tilt, so removing the word leaves them as they were.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Remove or restate.
- **Summary:** No isotherm shows a progressive decline: 300 K holds then drops, 30 K is flat, 100 K steps.

### D-13: Canting precedes loss of order

**Claim (verbatim).** "establishes SOC-enhanced spin canting as a key precursor to the experimentally observed suppression of long-range ferromagnetic order" (Sec. VI.B)

**Internal evidence.** At 300 K the signal is unchanged up to the drop, with no precursor. The calculation retains FM order and large J at 21.7 GPa.

**Literature.** None.

**Alternatives.** Moment collapse or structural change explains the loss (the paper's own Secs. IV–V).

**Standard practice.** Compute the ordering in the high-pressure phase.

**Strongest reading.** A suggestion. Sec. VII ties the change in magnetic properties to the structural and spin-state changes and does not repeat the precursor claim.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. VI.B; paper: Fig. 3d
- **Would settle it:** Order and exchange in the high-pressure phase.
- **Summary:** Nothing computed or measured links canting to the loss of order, which coincides with the spin and structural changes.

### D-14: Metallic under pressure

**Check.** Finite Fe-3d weight at E_F in Fig. 7a,b. The statement holds for the R-3m calculation range (0–21.7 GPa), not for the measured range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** The computed PDOS is finite at the Fermi level at both volumes.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 5 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-09, D-10
- Registry changes made in this phase: none
