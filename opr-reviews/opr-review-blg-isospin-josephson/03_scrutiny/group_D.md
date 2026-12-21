# Group D: Constraints on the isospin order of PIP1

Re-read: p.2, p.4-5, Fig. 3, SI VII (time-reversal argument, boundary condition), Fig. S8; [45] (C-001) and [55] (C-002) full texts.

### D-01: 0-π oscillations imply TRSB in PIP1

**Claim (verbatim).** "First, our observation of 0-π oscillations implies that PIP1 spontaneously breaks time reversal symmetry." (p.4-5; Abstract)

**Internal evidence.** The inference rests on SI VII: with Θ = iσ2ρ1K and Σ' = ΘΣΘ⁻¹, the Andreev matrix becomes Πθ = e^{iΣ'τθ}e^{-iΣτθ}, so a time-reversal-invariant Σ gives Πθ = 1 and no pair momentum. The algebra checks (S Σ*(-k) S† = Θ Σ(-k) Θ⁻¹ for S = iσ2ρ1), so within the clean, valley-conserving, singlet-injection model the implication holds (F-04). The premise, that a 0-π transition occurred, is only partly established (C-03). The step is therefore conditional.

**Literature.** Standard SFS theory [28] (record checked, not opened) links 0-π oscillations to an exchange field, which breaks time reversal; consistent.

**Alternatives.** If the central-lobe loss comes from a non-uniform current distribution or domain coexistence rather than finite-momentum pairing (C-03 alternatives 1-2), no TRSB is implied. Spin-orbit or valley-mixing at the etched MoRe edge contacts (outside the model) could change the selection rules.

**Standard practice.** An independent probe of TRSB (anomalous Hall signal, magnetic hysteresis, local magnetometry) would give a second line of evidence (P-2); optional for the inference, but the headline currently rests on one technique.

**Strongest reading.** If the observed pattern evolution is a finite-momentum 0-π transition, then within the paper's model PIP1 breaks time-reversal symmetry.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: SI VII Eq. (6); Fig. 2c
- **Would settle it:** a phase-sensitive confirmation of the π shift (as for C-03), or an independent TRSB signature in PIP1 such as hysteretic anomalous Hall resistance.

### D-02: PIP1 hosts states in both valleys

**Claim (verbatim).** "The persistence of supercurrent into PIP1 excludes a fully valley polarized (FVP) state, which can only form intravalley pairs with an atomic scale momentum ∼ 2K that would lead to rapid dephasing and suppression of the supercurrent. That is, PIP1 must have occupied states in both valleys." (p.5)

**Internal evidence.** The argument is sound for a valley-conserving interface: an s-wave lead injects zero-momentum pairs, which an FVP state can only accept as pairs with momentum 2K. Two premises are not shown. (1) That the supercurrent is carried by PIP1 (B-04 is Partially Supported). (2) That the interface conserves valley: SI VII assumes "valley-conserving (atomically smooth) contacts", while the device uses etched edge contacts (SI I), where atomic-scale disorder supplies momentum of order K.

**Literature.** None cited for the selection rule beyond the paper's own model.

**Alternatives.** Valley-mixing scattering at the etched edge contacts could let an FVP state couple to the leads (with reduced amplitude); supercurrent through non-polarized edge or fringe regions (B-04). Neither is excluded.

**Standard practice.** Show that the supercurrent in PIP1 is not carried by a parallel channel (P-21, P-25), and state the expected suppression for an FVP state with realistic interface valley mixing.

**Strongest reading.** If the supercurrent flows through PIP1 and the contacts largely conserve valley, PIP1 is not fully valley polarized.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: SI I; SI VII; Fig. 2c
- **Would settle it:** an estimate of interface valley mixing (e.g. supercurrent in the IF phase, which should be zero for a valley-conserving contact, measured with higher sensitivity) together with evidence that the PIP1 supercurrent flows through the bulk.

### D-03: Compatible orders are SP-IVC or SVP

**Claim (verbatim).** "As illustrated in Fig. 3, the order parameters compatible with our interferometry results are either a spin-polarized IVC (SP-IVC) phase or a partially spin-valley polarized (SVP) phase with an Ising-like texture" (p.5)

**Internal evidence.** The constraint combines D-01 (TRSB) and D-02 (both valleys) with a short candidate list in Fig. 3. The next sentences of the paper add that a fully spin-polarized (FSP) state "could also be a possible, albeit exotic, order parameter", so by the paper's own account the "either ... or" is not exhaustive. Other orders listed in the HF literature for BLG (e.g. spin-canted or spin-valley-locked IVC states in [55]) are not discussed.

**Literature.** [55] (C-002, full text) tabulates many g = 1 and g = 2 orders for BLG, including SP-IVC; its candidate set is wider than Fig. 3.

**Alternatives.** Other TRSB two-valley orders not in Fig. 3; or, if D-01/D-02 fail, the constraint does not follow.

**Standard practice.** Enumerate candidate orders systematically (e.g. from a symmetry classification) and state which are excluded and why.

**Strongest reading.** Under D-01 and D-02, PIP1 is a time-reversal-breaking state with both valleys occupied; SP-IVC and SVP are two such candidates, FSP a third.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01, D-02
- **Basis:** paper: p.5, Fig. 3; C-002
- **Would settle it:** a systematic list of TRSB, two-valley orders compatible with one majority and one (or more) minority Fermi surfaces, with the Josephson response of each.

### D-04: Spin-singlet SP-IVC or SVP more likely

**Claim (verbatim).** "However, without needing to invoke additional spin non-conserving processes our data is naturally explained by a conventional spin singlet-triplet 0-π oscillation, and thus we expect the spin singlet SP-IVC or SVP states to be more likely candidates." (p.5)

**Internal evidence.** A parsimony argument: FSP would need spin-triplet conversion at the contacts. Reasonable as a preference, and stated as an expectation. It inherits the premise that the data show a 0-π oscillation (C-03).

**Literature.** none opened.

**Alternatives.** MoRe is a heavy-metal alloy and the paper itself invokes interfacial Rashba SOC at such contacts (p.6), which is the spin-conversion mechanism FSP would need; so the parsimony argument is weaker than presented.

**Standard practice.** Not applicable beyond stating it as a preference.

**Strongest reading.** If the 0-π interpretation holds, SP-IVC or SVP need fewer extra ingredients than FSP.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: p.5; p.6 (Rashba SOC at contacts)
- **Would settle it:** an in-plane-field dependence of the 0-π features, which would differ between spin-polarized (FSP) and spin-valley-locked (SVP) orders.

### D-05: SP-IVC predicted for PIP1 [55]

**Claim (verbatim).** "while the predicted candidate order in PIP1 is a spin-polarized IVC (SP-IVC) state [55]." (p.2)

**Internal evidence.** Citation only.

**Literature.** [55] (C-002, full text) is a Hartree-Fock study of BLG with Hund's coupling and Ising SOC. In its no-SOC phase diagrams it reports that Hund's coupling "promotes IVCz and SP-IVC phases" among the g = 1 states. It does not use the PIP1 label or identify which of its computed regions corresponds to PIP1 of [45], as far as read (see ref_55.md). The citation supports SP-IVC as a predicted candidate order in BLG's partially polarized regime, not a specific prediction for PIP1.

**Alternatives.** n/a.

**Standard practice.** n/a.

**Strongest reading.** HF theory [55] finds SP-IVC among the ground states of BLG at densities and fields where quarter-metal-like phases occur.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** a statement from [55] (or a calculation) placing SP-IVC at the (n, D) of PIP1.

### D-06: PIP2 believed spin-polarized [45]

**Check.** [45] (C-001) reports spin-triplet superconductivity bordering PIP2 and that "the boundary between the PIP2 and Sym12 phases shifts to lower |ne| with increasing B∥", i.e. PIP2 is favoured by an in-plane field, as expected for a spin-polarized phase. The hedged "is believed" matches the strength of that evidence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: Quantum oscillations established one majority and one minority Fermi surface

**Claim (verbatim).** "Previous quantum oscillations experiments [45] established that this phase has one majority and one minority Fermi surface, but could not identify which isospin flavors populate these Fermi surfaces." (p.4)

**Internal evidence.** The paper's own SCHF result for PIP1 (Fig. S8) shows one majority surface and six minority pockets.

**Literature.** [45] (C-001, full text) associates PIP1 with "a large Fermi surface of one isospin flavor and one (or possibly more) smaller Fermi surfaces in a second". The second half of the claim agrees with [45], whose schematics assume spin and valley are good quantum numbers and "do not allow for the possibility of inter-valley coherence".

**Alternatives.** n/a.

**Standard practice.** n/a.

**Strongest reading.** [45] established one majority Fermi surface and one or more minority pockets of a second flavor, without identifying the flavors.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Fig. S8
- **Would settle it:** n/a beyond rewording: "one or more minority pockets", as [45] and Fig. S8 have it.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (G-04), D-03 (E-02)
- Registry changes made in this phase: none
