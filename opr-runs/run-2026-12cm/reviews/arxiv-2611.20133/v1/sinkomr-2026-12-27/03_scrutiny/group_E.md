# Phase 3: Group E, calculations and mechanism

### E-01: J1 and J2 dominate

**Claim (verbatim).** "strong nearest-neighbor superexchange interactions along both out-of-plane and in-plane directions, particularly the magnetic couplings along lattice c direction within the bilayer motif, are primarily responsible for the high Néel temperatures" (Abstract; Sec. II.E)

**Internal evidence.** Table 2: J1 = 102-112 meV and J2 = 50-55 meV against |J3-J6, Jc| below 4 meV. In a Néel-ordered lattice, one c neighbour and four in-plane neighbours make J1 and 4 J2 the dominant terms. The mapping method and spin normalisation are only in SI Note 4; with S = 5/2 vectors these J would imply TN of order 10^4 K, so they must include S^2.

**Literature.** Consistent with strong 180 deg superexchange in Fe3+ oxides.

**Alternatives.** None within the model; U = 4 eV is one choice.

**Standard practice.** State the Hamiltonian convention and test U (P-1).

**Strongest reading.** Within the DFT+U mapping, nearest-neighbour couplings set the energy scale.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2
- **Summary:** Computed couplings are dominated by J1 and J2.

### E-02: Computed TN and properties match experiment

**Claim (verbatim).** "This decreasing trend of T N , as well as other calculated quantities, such as bandgap magnitude (∼ 2.16 eV), lattice parameters and spin moment size (∼ 4 µB /Fe) are all consistent with the experimental numbers" (Sec. II.E p. 9)

**Internal evidence.** Bulk TN 624/554/569 K against 580/533/540 K (4-8% high, same ordering); gap about 2.16 eV against 1.8-2.1; moment 4.07-4.09 against 4.08 muB (Br). But the bulk lattice constants were set to experiment (Methods p. 14), and Fig. 6f bulk values equal sqrt(2) times Table 1 a, so their agreement is not a test.

**Literature.** Not needed.

**Alternatives.** Agreement of TN depends on U and on the unstated finite-temperature method.

**Standard practice.** List which quantities are inputs (P-6).

**Strongest reading.** Computed TN ordering, gap and moment are close to measured values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 14; Fig. 6f
- **Would settle it:** Remove lattice constants from the list and give U sensitivity.
- **Summary:** Lattice constants are inputs, not predictions.

### E-03: Exchange and properties barely change on thinning

**Check.** Table 2 shows J1 and J2 of the one and half unit cell within about 10% of bulk (F changes most: J1 -9%, J2 +12%), and |Jc| < 1 meV. This is a statement about computed couplings.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2
- **Summary:** Computed J1, J2 change by about 10% at most.

### E-04: Order persists or strengthens at the monolayer

**Claim (verbatim).** "theoretical calculations predict that this robust antiferromagnetic order could persist or even strengthens at room-temperature even at the monolayer limit" (Abstract; Secs. II.E, III, IV)

**Internal evidence.** Table 2 lists only isotropic exchange constants; no single-ion or exchange anisotropy appears, and the half unit cell has no Jc. TN = 547-655 K is quoted for these slabs; the method is in SI Note 4.

**Literature.** Mermin and Wagner [C-005] prove that a 2D isotropic Heisenberg model with finite-range exchange has no antiferromagnetic order at any T > 0. With the paper's parameters alone, TN of a monolayer is zero; a finite value needs anisotropy (or an approximation that ignores 2D fluctuations).

**Alternatives.** A finite TN from mean field or finite-size Monte Carlo would reflect the approximation. Real easy-plane anisotropy gives at most a Berezinskii-Kosterlitz-Thouless-type transition without further in-plane anisotropy. Thickness-independent TN is therefore not shown.

**Standard practice.** Include computed anisotropy and a finite-temperature method that captures 2D fluctuations (P-10).

**Strongest reading.** The computed nearest-neighbour couplings stay strong in thin slabs, so strong short-range antiferromagnetic correlations at room temperature are expected. A monolayer ordering temperature is not established.

**Defence.** "Could persist" is hedged, but the Introduction (p. 4) and Conclusion say "predicted to persist". SI Note 4, not supplied, may describe the TN method, hence Medium confidence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; Sec. II.E; C-005
- **Would settle it:** Magnetic anisotropy from DFT+SOC and Monte Carlo (or renormalised spin-wave) TN for slabs, and measurements on thin flakes.
- **Summary:** Isotropic couplings cannot give 2D long-range order; only strong couplings are shown.

### E-05: F and Br TN increase when thinned

**Check.** Table 2: F 624, 633, 655 K (rises); Br 569, 548, 547 K (falls); Cl 554, 544, 595 K. The sentence goes on to quote Cl 595 K, so "Br" is probably meant to be "Cl". The preceding bulk sentence also swaps the Cl and Br values (554, 569 K) relative to Table 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2
- **Would settle it:** Correct the compound named.
- **Summary:** Table 2 shows Br TN falling.

### E-06: Halide substitution explains five-fold TN rise

**Claim (verbatim).** "are cooperating synergistically, which is directly responsible for the enormous five-fold increase in Néel temperature, from T N ∼ 115 K in Sr3 Fe2 O7 to T N ∼ 580 K in Sr3 Fe2 O5 F2" (Sec. III p. 10-11)

**Internal evidence.** No exchange constants are computed for Sr3Fe2O7, so the increase is not decomposed. The paper does note that the valence changes from Fe4+ to Fe3+.

**Literature.** Peets et al. [C-003] give TN = 115 K for Sr3Fe2O7 and report that fully reduced Sr3Fe2O6 (Fe3+, no halide) has TN about 550 K, with 600 ± 50 K extrapolated at 6.05.

**Alternatives.** The Fe4+ to Fe3+ (d5) change alone accounts for most of the increase.

**Standard practice.** A comparison with a halide-free Fe3+ bilayer (P-3).

**Strongest reading.** Strong Fe3+ superexchange gives TN far above that of the Fe4+ parent; the halide itself is not shown to raise it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; C-003
- **Would settle it:** Compare with Sr3Fe2O6 in the discussion and, ideally, compute its J.
- **Summary:** Halide-free Fe3+ bilayer already orders near 550 K.

### E-07: Halogen states and constant gap

**Check.** In Fig. 6h-j the valence-band top is O p and the Cl/Br p weight starts about 1 eV or more below it, with near-identical gaps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6h-j
- **Summary:** Projected bands show this.

### E-08: Indirect gap, small offset

**Check.** The conduction bands in Fig. 6h-j are flat to within about 0.1 eV between these points, consistent with the number; it cannot be read more precisely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6h-j
- **Summary:** Consistent with the plotted bands.

### E-09: d-d absorption and Laporte relaxation

**Check.** A 1.5 eV band appears in Fig. 5a,d,g (the text wrongly cites Figs. 6a, 6d, 6g). The Fe site lacks inversion symmetry. For high-spin d5 the transitions are also spin-forbidden, so they stay weak; [C-001]'s spectra show minimal absorption below 2 eV for Cl.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. III
- **Would settle it:** Cite Fig. 5 and support the assignment with a ligand-field estimate.
- **Summary:** Feature exists; assignment is plausible; figure references are wrong.

## Group E summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
