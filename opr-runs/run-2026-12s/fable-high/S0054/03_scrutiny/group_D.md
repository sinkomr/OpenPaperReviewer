# Group D: Interpretation

Depths are in units of 10^15 at/cm². Fig. 3 numbers are digitized (see `00_extraction.md`, section 3).

### D-01: The response is reversible interfacial ionic polarization

**Claim (verbatim).** "indicating reversible interfacial ionic polarization rather than irreversible lithium loss or permanent interphase formation" (Abstract 5; title; Abstract 3; pp. 6, 8)

**Internal evidence.** The data establish a redistribution of lithium at +1 V that conserves the total within about 5 % (C-04) and is gone when the bias is removed (C-09). "Rather than irreversible lithium loss" holds at that level. The claim adds that the effect is at the interface, which is not shown (C-02, D-02), and that it is a polarization: a field-driven displacement of ions, as distinct from ordinary charging of the cell. Three checks from first principles bear on that.

1. Direction. From the surface the stack is Cu/LCO/LAGP/Fe2O3/Cu (Figs. 1, 2). With "+1 V to the anode", the field in the electrolyte points from anode to cathode and the force on Li+ is toward the cathode, to smaller depth. Fig. 3 shows lithium moving to greater depth, toward the anode. As described, the motion is against the field; it is the direction of ordinary charging, which needs the cathode positive.
2. Size. An interface stores charge electrostatically with capacitance per area ε0·εr/d. For εr = 10 to 100 and d = 0.3 to 1 nm this runs from 8.85 ×10^-12 F/m × 10 / 10^-9 m = 0.089 F/m² (8.9 µF/cm²) to 8.85 ×10^-12 F/m × 100 / 3 ×10^-10 m = 2.95 F/m² (295 µF/cm²). At 1 V that is 5.5 ×10^13 to 1.8 ×10^15 ions/cm². The paper's 2.06 ×10^15 Li/cm² is above this range; the amount on the ERDA scale, (4.3–5.7) ×10^16 Li/cm² (C-08), exceeds it 23 to 1000 times. The estimate is linear in εr and 1/d. Such an amount is that of an insertion reaction in the bulk of an electrode, which fits the depletion across the whole cathode layer.
3. Symmetry. A polarization follows the sign of the field. Only +1 V changes the profile (C-07).

**Literature.** [C-006] (the paper's ref. [11], abstract) reports by NDP that in a thin-film all-solid-state battery "the depth profile of Li strongly depends on the state of charge": the same kind of observation, described as charging.

**Alternatives.** Partial charging of the Fe2O3/LAGP/LCO cell, relaxing at 0 V by self-discharge or short circuit. It accounts for the direction, the loss through the whole cathode, lithium at anode-side depths, the one-polarity response and the return at 0 V. Nothing in the paper excludes it: no current, charge or open-circuit voltage is reported, and "0 V" is not defined (P-8, P-23).

**Standard practice.** An electrochemical record with the profiles (P-23), a quantity specific to space charge such as a potential profile (P-25; [C-005]), and a second kind of measurement (P-13). The claim rests on one technique, one sample and one cycle.

**Strongest reading.** A +1 V bias reversibly moves about a tenth of the lithium out of the cathode layer to greater depth without net loss. It is not shown to be interfacial, or to be a polarization as distinct from charging and discharging of the cell.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Figs. 1–2, stack order; p. 4, "+1 V to the anode"; p. 5, 2.06 ×10^15 Li/cm²; C-006
- **Would settle it:** the current and charge passed during each bias step and the open-circuit voltage afterwards, with the wiring stated, compared with the lithium displaced in the profile.
- **Summary:** A reversible, Li-conserving redistribution is shown; its direction, size and one-polarity response fit ordinary cell charging, which no measurement excludes.

### D-02: Redistribution over a nanometre-scale region

**Claim (verbatim).** "drives the redistribution of a limited population of mobile lithium ions over a nanometer-scale region, while the overall lithium content remains unchanged" (p. 6)

**Internal evidence.** In Fig. 3 the loss at +1 V extends from depth about 1400 to 3300 and the gain from about 3350 to at least 6375. With the paper's 450 nm for a stack that spans about 4800 ×10^15 at/cm² in Fig. 2 (0.094 nm per unit), these are about 180 nm and at least 280 nm. The pristine Li edges are themselves 60 to 100 nm wide (A-05). The changes seen cover most of the stack; a region a few nanometres wide at an interface is neither seen nor resolvable. If "nanometer-scale" is meant loosely, as anything below a micrometre, the statement says no more than that the stack is thin.

**Literature.** [C-003] (abstract): Li depth resolution of ion-beam methods in thin-film batteries is of order 120 to 1030 ×10^15 atoms/cm².

**Alternatives.** The spread may be partly instrumental. A change confined to the interface could not, however, lower the lithium uniformly across a 180 nm cathode layer unless the resolution were as wide as the layer, in which case nothing about localization can be said.

**Standard practice.** A stated depth resolution at the interface (P-21).

**Strongest reading.** A limited fraction of the lithium is redistributed and the total is unchanged (C-06, C-04): those parts of the sentence hold. The redistribution extends over the cathode layer and at least 280 nm of apparent depth beyond it, not over a nanometre-scale region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, depth ranges of loss and gain at +1 V and integrals of the four profiles; Fig. 2 with p. 3, depth-to-thickness scale; C-003
- **Would settle it:** the difference profile (+1 V minus 0 V) deconvolved with the depth resolution at that depth, on an axis with the layer boundaries marked.
- **Summary:** A limited, Li-conserving redistribution is shown, but it spans about 180 nm of loss and at least 280 nm of gain; no nanometre-scale region is resolved.

### D-03: Recovery excludes trapping, decomposition, delithiation and beam effects

**Claim (verbatim).** "The recovery of the original lithium distribution excludes irreversible lithium trapping at the interface and suggests that the observed change results from reversible internal lithium redistribution rather than decomposition, permanent cathode delithiation, or beam-induced migration or loss." (p. 6)

**Internal evidence.** The cathode-region lithium returns to 20.4–20.5 at.% from 17.2 at.% (C-09), so permanent delithiation of the cathode and trapping of the displaced lithium are excluded at the level of the scatter, about 5 % of the lithium. Below that level they are not: the −1 V profile is about 24 ×10^15 Li/cm² short between depths 3300 and 4500 and its integral is 2.5 % below the first (C-10), which is within the reading uncertainty and also within what a slow loss would give. No ion fluence is reported, nor whether the four profiles share a spot.

**Literature.** [C-003] (the paper's ref. [13], abstract): "TOF-ERDA experiments are found to produce significantly higher beam damage in batteries than other techniques." The paper's own reference flags the beam as a concern for this technique.

**Alternatives.** A beam effect that depends on bias (lithium moved by the beam only while a field is present) would also reverse; a repeat profile at fixed bias would test it. None is shown.

**Standard practice.** Fluence per profile and a repeat without changing the bias (P-22, P-7).

**Strongest reading.** Irreversible changes involving more than about 5 % of the lithium are excluded for one cycle. Smaller irreversible or beam-induced changes are not addressed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-003
- **Would settle it:** two successive profiles on one spot at fixed bias, with the fluence of each.
- **Summary:** Recovery excludes irreversible changes above about 5 % of the Li; beam effects below that are untested and no fluence is given.

### D-04: Not interphase formation

**Claim (verbatim).** "complete reversibility indicates that the buried LCO/LAGP interface functions as a dynamically responsive ionic system rather than undergoing irreversible lithium consumption or permanent interphase growth" (p. 7)

**Internal evidence.** No net lithium consumption above about 5 % in one cycle (C-04, C-10): that part holds. On interphase growth the data are silent. ERDA gives elemental depth profiles, not chemical state, and only the Li profile is shown under bias. A chemically distinct layer a few nanometres thick would not change a Li profile whose edges are 60–100 nm wide. The paper says as much: "Our measurements do not require such an interpretation", and "Complementary operando structural and spectroscopic measurements will be required" (p. 7).

**Literature.** [C-008] (abstract) found by STEM-EELS an electrochemically inactive region "about 10-20 nm near the LiCoO2/Li2O-Al2O3-TiO2-P2O5-based solid electrolyte interfaces": interfacial layers at a comparable interface exist on a scale below this experiment's depth resolution.

**Alternatives.** An interphase that forms without consuming a measurable fraction of the lithium.

**Standard practice.** A chemical-state probe and more than one cycle (P-8, P-13). The paper states this limitation itself.

**Strongest reading.** One bias cycle consumes no lithium irreversibly within about 5 %. Interphase formation is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; p. 7, the stated need for structural and spectroscopic measurements; C-008
- **Would settle it:** a chemical-state measurement of the interface (for example cross-sectional EELS or XPS depth profiling) before and after cycling.
- **Summary:** No net Li consumption within about 5 % in one cycle; interphase growth is untested, as the paper itself notes.

### D-05: A limited mobile population, the rest immobile

**Claim (verbatim).** "the interface selects only a limited population of mobile lithium ions, while the majority of lithium remains immobile on the timescale of the experiment and under the applied low-voltage conditions" (p. 6)

**Internal evidence.** The only support is that about 9 % moved. The timescale of the experiment is not stated, and nothing was varied: not the time under bias, the voltage or the temperature. The paper itself writes that "The microscopic origin of this finite response remains unresolved" (p. 7) and frames the site-energy picture as what "is expected".

**Literature.** [C-006] (abstract) reports about one-third of the lithium moving between electrodes on charging a thin-film cell, so the fraction that moves depends on the conditions.

**Alternatives.** An equilibrium limit: at 1 V the cell reaches the composition its voltage curve allows, and more lithium would move at higher voltage. That is a property of the electrode thermodynamics, not of a subpopulation of mobile ions. A kinetic limit: more would move with more time.

**Standard practice.** Dependence on voltage and on time under bias (P-8).

**Strongest reading.** Under the one condition used, about 9 % of the lithium moved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; p. 7, "remains unresolved"
- **Would settle it:** the displaced fraction as a function of voltage and of time under bias.
- **Summary:** That a fixed mobile subpopulation exists is inferred from one fraction at one voltage and one unstated time; the paper calls the origin unresolved.

### D-06: Heterogeneous lithium energy landscape of amorphous LCO/LAGP

**Claim (verbatim).** "amorphous LCO/LAGP lacks long-range structural periodicity and instead presents a heterogeneous lithium energy landscape, which is characterized by a broad distribution of non-equivalent lithium sites with varying site energies and migration barriers [23]" (p. 7)

**Internal evidence.** None; the statement is taken from ref. [23]. Its application to these films rests on their being amorphous, which is not shown (B-02).

**Literature.** Ref. [23] [C-012] could not be opened in this run; only its record was confirmed. The title, "Site energy distribution of ions in the potential energy landscape of amorphous solids", fits the general statement. Whether it treats materials like LCO or LAGP cannot be judged from the record.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Cannot be given without the source.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 7; C-012
- **Would settle it:** reading ref. [23] in full, and a structural measurement of the films (B-02).
- **Summary:** The cited source could not be opened; its title fits the general statement, and the films' amorphous structure is itself unshown.

### D-07: The NDP/ToF-ERDA combination links local changes to the total inventory

**Claim (verbatim).** "The combination of these complementary measurements therefore links the locally resolved changes in the lithium depth profile to the independently determined total lithium inventory." (p. 8; Abstract 4; p. 7)

**Internal evidence.** NDP was done once, "Prior to the application of an electric voltage" (p. 3). No NDP measurement during or after biasing is reported, so NDP does not test conservation; the redistribution, its conservation and its reversal all come from ERDA alone. NDP could have tested something ERDA cannot, namely whether lithium is conserved over the whole cell and not only within the 5 mm² spot, but that measurement is not there. The single use made of the NDP value is to scale the 9.3 % to an absolute number (C-08), and on that point the two methods disagree by a factor of 14 to 23 (B-03). The paper reports no cross-check between them.

**Literature.** [C-003] compares ion-beam methods by the Li concentration each gives for the same layer; that comparison is the standard link between two techniques (P-24).

**Alternatives.** Not applicable.

**Standard practice.** Agreement of the overlap quantity (P-24), and a second, independent measurement of the effect itself (P-13).

**Strongest reading.** Two lithium-sensitive methods were applied to the stack. The bias results rest on ToF-ERDA alone, and the NDP inventory is not consistent with the ERDA profiles.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, NDP before bias only; p. 8; Fig. 3 against the NDP value on p. 4
- **Would settle it:** NDP profiles of the cell in each bias state, and the ERDA-integrated Li areal density beside the NDP value.
- **Summary:** NDP was measured only before biasing and disagrees with the ERDA Li integral by 14 to 23 times; the bias results rest on ERDA alone.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01 (E-02, E-03)
- Registry changes made in this phase: none
- Changed in Phase 7 (see `07_verification.md`): D-02 from Unsupported to Partially Supported; in D-01, "25 to 1000 times" to "23 to 1000 times"
