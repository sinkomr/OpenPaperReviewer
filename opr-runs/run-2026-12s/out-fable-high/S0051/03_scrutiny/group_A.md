# Group A: Premises taken from theory and earlier experiments

Passages re-read: Introduction pp. 1-2; "Interface roughness tuning" p. 2; Discussion p. 5; Fig. 2 caption. Sources opened for this group: [18] (C-005), [27] (C-003), [28] (C-004), [30] (C-007), [31] (C-012), [34] (C-006); in Phase 7, the abstract of [33] (C-015).

### A-01: Prediction of a supercurrent spin-Hall polarisation [18]

**Check.** The source was read in full [C-005]. It treats "Josephson tunneling through a 2D normal contact with the spin-orbit split conduction band" in the diffusive regime and predicts that "the out-of-plane spin-Hall polarization accumulates towards lateral sample edges and the in-plane polarization is finite throughout the entire normal region", with no spin-Hall current in the stationary Josephson effect. The paper's sentence, and its remark that no spin current is expected, report this correctly. The source's geometry (supercurrent flowing in the plane of the spin-orbit layer, zero voltage) is not the paper's; that matters for E-04, not for this citation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. [18], read in full, predicts a supercurrent-induced spin polarisation without spin current in a Josephson junction, as cited.

### A-02: Triplets at the Nb/Pt interface "experimentally proved"

**Claim (verbatim).** "its manifestation at the Nb/Pt interface has been experimentally proved through Muon spin resonance (µSR) measurements [30], through spin pumping experiment [31], and more recently via magnetization measurements[32, 33]" (Introduction, p. 2)

**Internal evidence.** None; the statement is imported.

**Literature.** [30], abstract read [C-007]: Pt/Nb structures "generate spin-triplet correlations without using ferromagnetic elements", shown by a paramagnetic contribution to the screening seen with muons; this supports the sentence for [30]. [31], abstract read [C-012]: enhanced spin pumping in the superconducting state, with the authors' own caveat that "further work is required to establish the details of the spin transport process" and that the transport is "most likely a triplet pure spin supercurrent"; that is evidence, not proof. [33], abstract read in Phase 7 [C-015]: an enhanced spin-valve effect in Nb/Pt, studied by "magneto-transport measurements", "is explained considering the formation of odd-frequency triplet states"; that is an explanation of transport data, not a magnetization measurement. [32] was not opened (record confirmed only) [C-014].

**Alternatives.** Not applicable to a citation claim.

**Standard practice.** A statement that a point is "proved" should match the strength its sources claim.

**Strongest reading.** Earlier experiments report evidence for spin-orbit-generated triplet correlations at Pt/Nb interfaces; of the three sources read, one says so firmly, one with a stated caveat, and one as the explanation of transport data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-012; C-015
- **Would settle it:** Reading [32] and [33] in full, and rewording "proved" to the strength the sources state.
- **Summary:** The sources read report evidence for interface triplets; [31] calls it "most likely", [33] offers it as an explanation of transport data, and [32] was not read.

### A-03: Condition of Satchell et al. for pure Rashba SOC

**Check.** [28] was read in full [C-004]: "the exchange field components hx and at least one of hy or hz must be non-zero", with x the out-of-plane direction, which is the condition the paper states. It follows from Eq. (67) of [27] with the Dresselhaus constant set to zero [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Refs. [28] and [27], read in full, give the canted-magnetisation condition as the paper states it.

### A-04: Rashba Hamiltonian said to vanish at a flat interface for perpendicular current

**Claim (verbatim).** "For a bias current perpendicular to an ideally flat Nb-Pt interface the Rashba Hamiltonian ... becomes zero because the inversion symmetry breaking field E and the electron momentum p become parallel." (p. 2; Fig. 2 caption)

**Internal evidence.** Asserted, with the schematics of Fig. 2(a), (b). No calculation and no measurement of the spin-orbit coupling at either kind of interface.

**Literature.** The theory the paper relies on treats this geometry with a finite Rashba constant. [27], read in full [C-003], takes a transversal S/F/S junction that is translation invariant in the plane, with Rashba and Dresselhaus constants α and β, and finds the long-range triplet component for a canted exchange field "for any value of α and β". [28], read in full [C-004], builds flat current-perpendicular-to-plane junctions with Pt interlayers that by the theory "should have produced equal-spin triplet supercurrent". Neither needs roughness for the Rashba term to act.

**Alternatives.** H_R acts on the momentum of each electron, and electrons in a diffusive metal have in-plane momentum components whatever the direction of the net current. What vanishes for E parallel to the net current is the net current-induced (Edelstein-type) spin polarisation, which goes as E × j. That narrower statement may be what is meant; it is not what is written, and it is not the quantity the conversion theory of [27], [28] uses.

**Standard practice.** A design premise needs a derivation or a citation (P-26).

**Strongest reading.** For a flat interface the net current-induced (Rashba-Edelstein) polarisation vanishes when the current is along the normal.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; C-004; paper: p. 2 and Fig. 2 caption against the paper's own use of [27], [28] on pp. 1, 5
- **Would settle it:** A derivation of the interfacial spin-orbit term for the device geometry showing which quantity vanishes for a flat interface, or a measurement of interfacial SOC for the two growth conditions.
- **Summary:** The cited theory [27], [28] has a finite Rashba term at flat interfaces in this geometry; only the net current-induced polarisation vanishes.

### A-05: The null result of Satchell et al. and its attribution

**Claim (verbatim).** "no signature of triplet superconductivity was observed [28]. They attributed this to the micron-sized junctions, which could promote the formation of multiple magnetic domains within the ferromagnetic structure, thereby hindering the generation of triplet correlations." (Discussion, p. 5)

**Internal evidence.** None; imported.

**Literature.** [28], read in full [C-004], concludes "we find no evidence in this work for spin-orbit coupling mediating singlet-triplet conversion", so the first sentence is accurate. For the cause it offers three possibilities without choosing: "the multi-domain magnetic state of our F layer, which may not be accounted for in the theoretical calculations"; a conversion efficiency below detection; or incomplete theory. Junction size is not named as a cause; the junctions are 6 and 12 µm in diameter.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** [28] found no evidence of SOC-mediated triplet supercurrent and listed a multi-domain state as one of three possible reasons.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Restating the attribution as one of the three possibilities [28] lists.
- **Summary:** The null result is cited correctly; [28] offers the multi-domain state as one of three possible reasons, not as its attribution.

### A-06: Earlier result of about 1 mΩ

**Check.** [34] was read in full [C-006]. Its Fig. 4(c) shows |ΔR| of about 1 to 1.7 mΩ at 4.8 K with ±150 µA in a Nb(160nm)/Pt(5nm)/Ni(20nm)/Nb(160nm) nano-pillar whose resistance is about 420-490 mΩ. "Approximately 1 mΩ" matches. [34] is a preprint; the device differs from the present ones in Pt thickness, in having one Pt layer, and in measurement temperature, which matters for D-10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4(c) of [34] shows a difference of about 1-1.7 mΩ at 4.8 K, as quoted.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (E-01, E-03, E-04), A-04 (C-06), A-06 (D-10)
- Registry changes made in this phase: none
