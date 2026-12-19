# Group D: Symmetry analysis and pairing-state identification

### D-01: Ic inherits the symmetry of the sample's anomalous function

**Claim (verbatim).** "Since the tip is an s-wave superconductor, the symmetry property of Ic is determined by that of Fs." (SM p. 17; p. 8)

**Internal evidence.** Follows from Eq. 1: Ic(r) ∝ ∫ (dω/2π) nF(ω) Im[Fs†(r,r;ω) Ft(ω)], with Ft(ω) independent of r for a point-like tip.

**Literature.** C-001 gives the same expression (its Eq. 5/6) and states that its results "are independent of the particulars of the s-wave tip and details of the sample's Wannier function, and thus, can be regarded as signatures of dx2−y2 superconducting gap symmetry", for a clean single-band cuprate; "Current JSTM technology can only measure |Ic(r)|". The expression is to lowest order in the tunneling amplitude, for a point-like tip. The extension to several bands and orbitals (SM pp. 20-21) is the authors' own and is not in C-001.

**Alternatives.** A finite-size tip with its own symmetry could break the relation; a different tip gives the same pattern (B-06).

**Standard practice.** A derivation with stated assumptions: given (P-28).

**Strongest reading.** Within the lowest-order, point-like-tip theory, the transformation of Ic(r) under a symmetry of the junction follows that of the sample's Fs(r,r).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, SM p. 17; C-001
- **Summary:** Follows from the cited theory; multiband extension and finite-tip effects are not tested separately.

### D-02: Zero lines imply a σd-odd order parameter

**Claim (verbatim).** "the Josephson tunneling conductance gJ vanishes along the diagonal mirror (Se-Fe-Se line, md in Fig. 1A), suggesting the superconducting order parameter is odd under the diagonal mirror reflection" (SM p. 19; main text p. 8)

**Internal evidence.** The argument has four steps: (1) gJ ∝ Ic² (A-06); (2) Ic(r) is determined by Fs(r,r) (D-01); (3) on a mirror plane, σd r = r, so an Fs that is odd under σd gives Ic = 0 on the plane (a symmetry statement, valid for the actual symmetry of the junction); (4) an Fs that is even under σd has no such constraint. The data (B-05, B-06) show a suppression to gJ ≲ 8 % of the maximum on all lines through the atoms, in three maps. The paper's own bound on what is shown is in D-11. The inference from "σd-odd Ic" to "σd-odd pairing function" holds if the normal-state Green function G0 and the tunneling matrix elements are σd-invariant, which is the case for a σd-symmetric junction (the zero lines sit on md in all maps, consistent with a symmetric tip). The same logic in a single-band d-wave sample is worked out in C-001 for BSCCO: "Ic(r) vanishes along the Cu-Cu directions, changes sign under four-fold rotation".

**Literature.** C-001, C-011, C-008 (all opened). Established: symmetry-enforced zeros of a σ-odd quantity on the mirror plane.

**Alternatives.** (i) Residual zero lines from an apparatus effect: B-06, C-01 to C-04. (ii) An A1g state with near-perfect cancellation between channels along both diagonal lines: a cancellation at a point can occur for tuned parameters, but along continuous lines it requires the vanishing of the pair-averaged amplitude and of all higher harmonics; fig. S15 shows isolated zeros only. (iii) The junction has less than σd symmetry (broken glide mirror, C-009): σd remains a symmetry if the substrate keeps a diagonal mirror (C4v), which is the case for a square lattice on SrTiO3(001); this affects the classification (D-04), not this step.

**Standard practice.** A phase-sensitive claim from |Ic|² needs the assumption of a symmetric tip, and the statement of what is not measured. Both are given (SM pp. 21-22), (P-28).

**Strongest reading.** Under the stated assumptions (lowest-order point-like s-wave tip, σd-symmetric junction), the near-vanishing of gJ on the diagonal mirror lines requires an Fs that is odd under σd.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B; SM pp. 17-19; C-001
- **Summary:** A symmetry-enforced zero line along continuous mirror lines requires σd-odd pairing, given the stated tip and junction assumptions.

### D-03: Maxima at bond midpoints imply σv-even pairing

**Check.** The bond midpoints lie on mv planes (x = a/2 or y = a/2 in Fe coordinates). A σv-odd Ic would vanish there; gJ is maximal there (Fig. 1G, S4B). So the order parameter is not odd under σv, i.e. even. (A pairing that is odd under σd and even under σv is odd under C4, as stated.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A non-zero Ic on mv rules out σv-odd pairing.

### D-04: Only A1g and B2g are nodeless spin-singlet states near M

**Claim (verbatim).** "Of all the symmetry-derived irreducible pairing states near the M point (48), only the spin-singlet A1g (s-wave) and the B2g (d-wave) have nodeless gap on the Fermi surfaces and can be consistent with our experiments." (SM p. 19)

**Internal evidence.** Based on [48]. The abstract of C-005 states that its analysis "leads to three possible pairing symmetry states – s-wave, d-wave, and helical p-wave. Despite the differences in the pairing symmetry, each of these states is fully gapped". The paper removes the helical p-wave state because a spin-triplet state does not contribute at lowest order to the Josephson current with a spin-singlet tip (SM p. 19), which is a reasonable argument by spin-rotation symmetry at lowest order in the tunneling amplitude (not checked in a source here), and then takes A1g and B2g as the two nodeless singlet states. The classification is for the non-symmorphic P4/nmm space group of a free-standing FeSe plane; the same group reports in C-009 "the breaking of the glide-mirror symmetry of the chalcogen atoms in monolayer high-Tc iron chalcogenide films grown on SrTiO3(001)". With the glide mirror broken the space group is lower and states may mix (for example A1g with a σd-even partner), but a σd-odd state remains distinct from σd-even states, so the use made of the classification (separating σd-even from σd-odd) survives. The paper does not mention the glide-mirror point. I read C-005 at the abstract (and tables) level only.

**Alternatives.** Interband pairing and states with both Δ1 ≠ Δ3: covered by the stated analysis.

**Standard practice.** Classification for the symmetry actually present, or an argument that the conclusion holds for the lower symmetry (P-29). Not given.

**Strongest reading.** For a σd-symmetric junction, the nodeless spin-singlet states near M separate into σd-even (A1g) and σd-odd (B2g) ones.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; C-009
- **Summary:** Matches the cited classification; the free-standing-plane symmetry assumed differs from the glide-broken film, which does not change the σd-even/odd split.

### D-05: Plain s-wave and extended s± are highly unlikely

**Claim (verbatim).** "our SJTM results indicate that the plain s-wave (Fig. 4C) or extended s±-wave (Fig. 4D) pairing states are highly unlikely since their pairing functions (A1g type) are even under symmetry operations" (p. 9)

**Internal evidence.** The symmetry argument (D-02): an A1g state is σd-even, so Ic(r) is not forced to vanish on md, and generically has a uniform component (SM p. 19: Ic(r) = a0,0 + 2a1,0[cos(ka·r) + cos(kb·r)] + …). The bulk Fe(Te,Se) (E-03) and Pb (E-04) controls, which are s-wave or s±, show no zero-line network. The model scan for extended s± (fig. S15, p. 39) uses four ratios Δin/Δout = −0.5, −1, −1.6, −2.2 at one height and shows isolated zeros, not lines. Lines of zeros would need the cell-averaged Ic and all σd-even harmonics to vanish together, which is not generic. What is not shown: the scan over height z, over the orbital content of the pockets, and over additional hopping parameters; the s± models are not compared with the data by any quantitative measure. "Highly unlikely" is a probabilistic statement that matches this.

**Literature.** C-003 (same system, plain s-wave from non-magnetic impurity insensitivity, QPI and vortex lattice) and C-012 (d-wave from step-edge extrapolation length) disagree; the paper cites both inside "(10-19)" only and never discusses the disagreement (P-30). That disagreement does not alter what the SJTM data allow, but it means the SJTM result is one side of an unresolved question. C-004 (ARPES): the gap anisotropy "cannot be explained by a single d-wave, extended s-wave, or s± gap function", and its four gap minima at the pocket crossing are "suggesting the existence of either a sign change or orbital-dependent pairing", so it does not discriminate.

**Alternatives.** An A1g state whose Ic vanishes on lines by accident; a tip-induced effect (B-06); a σd-odd but non-d state (D-04, D-06).

**Standard practice.** Show that no member of the competing family reproduces the lines over its parameter range, with a stated range (P-32). Partly done.

**Strongest reading.** Because the data show a continuous network of near-zero Ic on mirror lines, which requires σd-odd Ic, σd-even states (plain s, extended s±) are disfavoured, subject to the assumptions of D-01 and D-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM pp. 18-19, 21; fig. S15; Fig. 5F, G
- **Summary:** σd-even states give no symmetry-enforced zero lines; the s± scan is limited to four gap ratios.

### D-06: Consistent with sign-reversal nodeless d-wave pairing

**Claim (verbatim).** "Combined with single-particle tunneling spectra showing the full superconducting gap, our experimental results are consistent with the sign-reversal nodeless d-wave pairing symmetry." (Abstract)

**Internal evidence.** The full gap is shown in A-04 and fig. S4A (99 mK: conductance ≈ 0 within the reading uncertainty of ≈ 0.3 µS below |V| ≈ 5-6 mV, i.e. no resolved in-gap states). A σd-odd, σv-even, fully gapped state is B2g in the paper's classification (D-04). The statement is worded as "consistent with", which is what is shown: a fully gapped σd-odd state. It is also consistent with other proposals only to the extent that they are σd-odd (the d-wave of C-006's checkerboard-fluctuation theory is one). The paper does not claim to exclude nodal d-wave beyond the full gap, which it shows.

**Literature.** C-006 (nodeless d-wave resilient if SOC < gap), C-012 (d-wave evidence from step edges); C-003 (plain s-wave) and C-004 (gap anisotropy not described by a single d-wave function; hybridisation expected) point the other way or are neutral. The review treats these as unresolved literature that the paper does not engage; the statement "consistent with" is not affected.

**Alternatives.** σd-odd states other than the nodeless d: a nodal d-wave with the nodes gapped only by interband SOC (D-07 shows the SOC argument is only partly supported by its citation; the full gap observed directly makes this moot); the A1g alternatives (D-05).

**Standard practice.** For a tier-3 identification, a second, independent phase-sensitive probe. The paper offers one probe (Josephson) plus the gap (P-12, P-13); other evidence cited is theory.

**Strongest reading.** The Josephson maps and the full gap are consistent with a nodeless, σd-odd (B2g, d-wave) state and disfavour A1g states; they do not by themselves identify the state.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B; figs. S2C, S4A; SM pp. 18-19; C-005; C-006
- **Summary:** As hedged ("consistent with"), the combination of σd-odd Ic and full gap supports a nodeless d-wave state.

### D-07: No pocket mixing observed, so interband SOC is smaller than the gap

**Claim (verbatim).** "Experimentally, no mixing of the two Fermi pockets was observed in 1-UC FeSe/STO film with a 5 meV instrument resolution (51), suggesting the interband SOC in this class of superconducting films is smaller than the gap energy (around 10 meV)." (p. 8)

**Internal evidence.** Citation only.

**Literature.** C-004 (ARPES, 5 meV resolution confirmed: "The overall energy resolution was 5 meV") does not state that no mixing was observed. It says the opposite of an observation: "it is expected that there is finite hybridization between the δ1 and δ2 ellipse electron pockets", that either SOC or broken glide symmetry lifts the degeneracy at the crossing, and that hybridisation of opposite-sign gaps "would mix the gaps with opposite sign and generate gap minima or gap nodes depending on the strength of the hybridization"; the four gap minima it observes at the crossings are explained either that way or by orbital-dependent pairing. C-006 (nodeless d-wave theory) writes of the same ARPES work: "spin-orbit splitting was not observed in [2]; the 5meV energy resolution of this experiment thus provides an upper bound on vso", with |vso| ≤ 15 meV Å; at its k0 = 0.2 Å⁻¹ this is a splitting vso·k0 ≤ 15 meV Å × 0.2 Å⁻¹ = 3 meV, below the ≈ 10 meV gap (a calculation). So the sentence is a fair reading of the ARPES data as C-006 reads them and the inequality "SOC smaller than the gap" holds, but it is not a statement of C-004. C-006 also states the condition: "once the SOC |γy | < ∆0 , the nodes disappear".

**Alternatives.** Finite hybridisation with a gap at the crossing smaller than 5 meV.

**Standard practice.** Cite the observation; give the bound (P-29).

**Strongest reading.** ARPES at 5 meV resolution (C-004) shows no resolved splitting (as read by C-006), which bounds the SOC energy at about 3 meV in C-006's model, below the 10 meV gap. This is a narrower statement than "no mixing of the two Fermi pockets was observed", and it is not stated in the cited source itself.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-006
- **Would settle it:** An ARPES or STS measurement of the splitting at the crossing in these films; the full gap seen directly in STS makes the conclusion robust meanwhile.
- **Summary:** The source expects finite hybridisation and does not report non-observation; a secondary reading (C-006) supports a weak bound.

### D-08: Model calculation agrees with the measured map

**Claim (verbatim).** "Along the diagonal mirror lines of the lattice connecting the next-nearest-neighbor Fe atoms, the Ic2 is zero, which is in very good agreement with our experimentally measured gJ(r) map shown in Fig. 3B" (p. 9)

**Internal evidence.** Fig. 4F, S13B (lowest harmonic, by symmetry) and S14B (tight-binding with hydrogen-like orbitals, Zeff = 3.7, height 0.5 nm, Δ0 = 10 meV, Δt = 1 meV). Both reproduce zeros on both diagonals and maxima at bond midpoints. The pattern in S13 is fixed by symmetry alone (Ic = 2a11[cos kx·r − cos ky·r]), so agreement with data of that symmetry is guaranteed and says nothing beyond D-02. S14 adds the real-space shape of the maxima; the comparison is by eye. The tight-binding model comes from C-007, which states that it adapts "hopping parameters ... computed in Ref. [53], then apply rescaling to qualitatively capture the low-energy spectrum of single-layer FeSe/SrTiO3" - a qualitative model. The orbital radius parameter Zeff = 3.7 is attributed to Fe-3d orbitals using the Clementi-Raimondi table (ref. 56; not opened): Slater's rules (a calculation, not the Clementi-Raimondi table) give, for Fe (Z = 26) 3d: S = 18 × 1.00 + 5 × 0.35 = 19.75, Zeff = 26 − 19.75 = 6.25; for 4s: S = 1 × 0.35 + 14 × 0.85 + 10 × 1.00 = 22.25, Zeff = 3.75. The paper's 3.7 is close to the 4s value and far from the 3d value (6.25), so which orbital the number belongs to needs checking. That affects the orbital radius and hence the smoothness of the model maps, not the symmetry-enforced zeros. The sensitivity to z and Zeff is not shown.

**Literature.** C-001: same method for BSCCO ("tip is located ... height z ≈ 5 Å"); C-007.

**Alternatives.** none: the question is what the agreement shows.

**Standard practice.** Quantitative comparison with the parameters varied (P-31, P-32). Not done.

**Strongest reading.** Calculated Ic² maps, for σd-odd pairing, have zeros on the diagonals and maxima at bond midpoints, as the measured map does.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4E, F; figs. S13, S14; C-007
- **Summary:** True as stated; the agreement is largely fixed by symmetry, so it adds little independent evidence.

### D-09: Interference between channels can survive in the DCB regime

**Claim (verbatim).** "if there are multiple Josephson tunneling channels, their interference depends on the relative phase-difference between the different channels, which can survive in this regime and provide rudimentary phase-sensitivity for the SJTM (32)." (p. 2)

**Check.** C-002 states the principle: "To reach similar conditions at the atomic scale, a scanning tunneling microscope (STM) requires a rudimentary phase sensitivity through an additional transport channel" and demonstrates it for a YSR channel in parallel with the BCS channel in a V-V junction. The paper applies it to two orbital/pocket channels of a single sample. The principle is the same; the system differs (C-002: tip with a magnetic impurity; here: Bloch-state channels of one sample). Reasonable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The cited work shows interference between two channels in the DCB regime; the application here is to a different kind of channel.

### D-10: Stable relative phase between channels suffices

**Check.** The statement is correct for an interference term in Ic: if both channels share the same fluctuating phase φ, then Ic enters as |Σ channel amplitudes|, and fluctuating φ rescales the current but not the interference between the channels (the analogy with the dc SQUID read at finite voltage, ref. 3, is given on p. 21). The channels here (contributions of different pockets to Fs(r,r)) are not separate junctions; their relative phase is set by the order parameter, and cannot vary independently. The argument is sound; its weak point is that nothing tunes the relative phase (D-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reasoning holds for a common fluctuating phase; no tunable phase exists here.

### D-11: Partial phase sensitivity

**Check.** The paper states its own limit: the measured quantities (gJ here) "only reflect the magnitude of the Josephson critical current Ic and are not sensitive to its sign", the interference is always destructive and cannot be tuned to constructive as in the dc SQUID, so the sensitivity is "partial" (SM pp. 21-22). This is accurate and consistent with C-001 ("Current JSTM technology can only measure |Ic(r)|"). It also bears on the wording of the title and conclusion (F-01, F-03, F-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM pp. 21-22; C-001
- **Summary:** The paper correctly states that SJTM here gives partial, symmetry-based phase sensitivity.

## Group D summary

- Verdicts: 10 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-06, D-11 (Groups E, F)
- Registry changes made in this phase: none
