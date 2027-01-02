# Phase 3: Group D, Interpretation and conclusions

### D-01: Moderately correlated negative-∆ metal

**Claim (verbatim).** "NiTe2 is a moderately correlated negative charge-transfer metal in the Zaanen-Sawatzky-Allen (ZSA) scheme" (Sec. III, p. 7)

**Internal evidence.** Table III gives mS = 0.96 µB for NiTe2, while p. 2 states the compound is a Pauli paramagnet. The paper does not address this. A single cluster cannot describe itinerant quenching, so this is not a refutation, but the classification rests on that cluster. No bandwidth is given to set 'moderately' against.

**Literature.** Ref. 44 calls NiTe2 weakly correlated in the bulk, with DFT describing the bulk bands [C-001].

**Alternatives.** A weakly correlated, strongly covalent metal would also show a ligand-hole ground state; the two-hole satellite is the evidence for some correlation.

**Standard practice.** P-13 and P-14.

**Strongest reading.** NiTe2 is a covalent metal with negative ∆ in a Ni-cluster description and a Ni 3d satellite indicating a finite on-site repulsion.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III, p. 2, p. 7; C-001
- **Would settle it:** A stated criterion (U/W, mass renormalization) and a susceptibility or itinerant-model check of the 0.96 µB ground state.
- **Summary:** The negative-∆ ligand-hole ground state follows from the fit; 'moderately correlated' is not defined or tested, and the model's local moment is not reconciled with Pauli paramagnetism.

### D-02: Hybridization not the cause

**Claim (verbatim).** "The d-p hybridization strength T eg for NiTe2 <NiO, and shows that T eg is not responsible for reducing Udd in NiTe2 compared to NiO." (Abstract, p. 1)

**Internal evidence.** Teg is 1.8 against 2.4 eV and the Ni–X distance is larger. But the same table and p. 7 show far more charge transfer in NiTe2 (23.1% d10L2, against 0.4% in NiO): mixing grows as ∆ falls even when Teg is smaller. The fitted Teg has no uncertainty, and the text also gives 1.2 eV (p. 8).

**Literature.** No source is cited for the inference.

**Alternatives.** Covalency through small or negative ∆, and metallic screening, can reduce the effective U with a smaller hopping integral.

**Standard practice.** P-11: uncertainty on Teg; P-8: like-for-like comparison.

**Strongest reading.** The bare hopping integral is smaller in NiTe2, so a larger hopping integral is not the reason for the lower U.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III, p. 7, p. 10
- **Would settle it:** A calculation of the screened U in both compounds with p–d hybridization switched on and off.
- **Summary:** A smaller fitted Teg is shown; it does not exclude covalent screening, which depends on Teg relative to ∆ and U.

### D-03: Finite Udd required for the Dirac semimetal

**Claim (verbatim).** "since Udd >|∆|, a finite repulsive Udd results in pushing d-states away from Fermi level and this is required to make NiTe2 a moderately correlated Dirac semi-metal with band inversion in the p-p type lowest energy excitations." (Abstract, p. 1; Conclusions, p. 10)

**Internal evidence.** The only support is the inequality 3.7 > 2.8 and the schematic of Fig. 13. The cluster has one Ni site, no k-dispersion and no spin-orbit-split Te bands, so it cannot produce or remove a Dirac cone or a band inversion. No calculation in the paper varies U and follows the topology.

**Literature.** DFT calculations without an added U obtain the type-II Dirac point near EF [C-003], [C-004], [C-005]. The Dirac cones and inversions arise within the Te p manifold from the trigonal crystal field [C-002], [C-003]. The Ni d states are not irrelevant: their hybridization with Te p is reported to bring the Dirac point close to EF [C-004]; that concerns its energy, and is found in DFT without an added U. Ref. 44 finds the bulk bands well described without U, and U = 5 eV moves the Dirac point to 200 meV and the Ni states away from the observed position [C-001].

**Alternatives.** The inversions follow from Te p bonding, crystal field, interlayer hopping and spin-orbit coupling, with d-p hybridization setting where the Dirac point lies; none of the sources makes an on-site U beyond the DFT mean field a condition.

**Standard practice.** P-15: a necessity claim needs the counterfactual computed.

**Strongest reading.** Ni 3d states lie mostly away from EF and the states at EF are mainly Te p, which is compatible with p–p low-energy excitations. DFT contains Coulomb repulsion at mean-field level, so the sources do not say that d electrons feel no repulsion; they say no on-site U beyond that is needed.

**Why Unsupported and not Contradicted.** The claim is a counterfactual about Udd much smaller than |∆|. DFT without an added U still contains d-d Coulomb repulsion, and no source opened, nor the paper, computes the bands with that repulsion removed or made small. The outside results therefore do not show the claim to be false; they show that it does not follow from Udd > |∆|.

**Authors' strongest reply.** Fig. 13 and the ZSA argument (p. 10): d states must lie away from EF for p-p band inversion, and U places them there. The reply gives a picture in which U is compatible with the topology, not a demonstration that the topology is lost without it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 10, Fig. 13; C-001; C-002; C-003; C-004; C-005
- **Would settle it:** Band structure of NiTe2 with the Ni on-site U varied from zero, tracking the Dirac point and the parity inversions.
- **Summary:** No band or topology calculation tests the requirement; published calculations without an added U give the Dirac point and p-orbital inversions, though they cannot remove d-d repulsion altogether.

### D-04: Counterfactual Mott-Hubbard metal

**Check.** Fig. 13c draws the Mott-Hubbard case as Udd << ∆ with a |dn> ground state, that is, large positive ∆, not large |∆|. Holding ∆ = −2.8 eV and reducing Udd raises dn (green curves, Fig. 10), so d–d low-energy excitations do not follow. Small Udd with negative ∆ would remain a ligand-hole metal. This removes the contrast used to argue that Udd is needed. In ionic-limit energies relative to d8 (d9L at ∆, d10L2 at 2∆ + U), ∆ = −2.8 eV with small U makes d10L2 lowest, a filled d shell with no d-d excitation. The Udd curves of Fig. 10 go down only to 3.0 eV, so the small-U end is an extrapolation of their trend.

**Authors' strongest reply.** 'Udd << |∆|' was meant as a Mott-Hubbard metal, U below a large positive ∆, as Fig. 13c draws. That is then a different material with positive ∆, not NiTe2 with a smaller U.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10, Fig. 13c, p. 10
- **Would settle it:** A model or ZSA-diagram argument for the regime at ∆ = −2.8 eV and small U.
- **Summary:** With ∆ negative, lowering U increases ligand-to-Ni transfer in the paper's own model; the Mott-Hubbard regime needs positive ∆ larger than U.

### D-05: p→p excitations

**Check.** Negative-∆ metals have predominantly ligand-derived states at EF, and ARPES with DFT assigns the Dirac bands to Te 5p [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-003
- **Summary:** It follows from negative ∆ and agrees with published ARPES and DFT.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
