# Group A: Platform, fabrication and material background

Passages re-read: pp. 2–3 (Introduction, Device platform), p. 9 (Methods), Fig. S1.

### A-01: CZO grown on KTO(100) by PLD

**Check.** A method statement; growth parameters are delegated to [42, 50] and no structural or transport characterization of this film is shown (P-23, P-24 not addressed). Nothing in the paper contradicts it, and the claims of the paper do not rest on film properties beyond the existence of a conducting interface, which the device data show.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: 60–80 nm islands written by c-AFM

**Claim (verbatim).** "In this work, 60–80 nm conducting islands were created by c-AFM lithography using an Asylum Research MFP-3D AFM." (Methods, p. 9)

**Internal evidence.** Writing voltages and conditions are given (p. 9); Fig. S1 shows a canvas; Figs. 2a and 4b show device layouts. The island size is the written (design) dimension; written conducting regions are not visible in topography, and no electrical width measurement is reported. Table S1 gives CΣ = 160–355 aF. For an isolated disk of radius r, C = 8ε0εeff r; with r = 30–40 nm this needs εeff ≈ 57–167 to give 160–355 aF (reviewer's estimate), far below the bulk ~5000. This is not a contradiction (the paper notes on p. 8 that the interfacial field reduces the permittivity near the dot), but it shows the island size cannot be checked against the charging energy without knowing εeff.

**Literature.** The technique is established for LAO/STO and LAO/KTO [9–11, 42–44] (background; not opened).

**Alternatives.** The electronic island could be smaller or larger than written (relaxation of written lines, disorder); nothing measures it.

**Standard practice.** c-AFM papers usually report the line width from erasure tests (conductance drop vs tip position) on test wires (P-22). Optional here.

**Strongest reading.** Islands of 60–80 nm were designed and written; their electronic size is not measured.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods p. 9; Table S1

### A-03: KTO permittivity ~5000 [31]

**Claim (verbatim).** "KTaO3 (KTO) is, like STO, a quantum paraelectric with a very high dielectric permittivity (∼5000 at low temperature) [31]" (p. 2)

**Internal evidence.** Citation only.

**Literature.** Only the abstract of [31] could be reached (the publisher host was blocked); it reports field-dependent dielectric constant measurements between 300 K and 4.2 K but gives no value [C-004]. The abstract of [58] reports KTaO3 remains paraelectric to 5 K, also without a value [C-007]. McCourt et al. [45] state "epsilon_r ~ 5000" for KTaO3 but as a cited background value [C-011]. The order of magnitude agrees with what is generally reported, but no source opened in this run gives the number from a measurement.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** KTO is a quantum paraelectric with a large low-temperature permittivity (supported in kind by [C-007]); the specific value ~5000 was not verified.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004; C-007
- **Would settle it:** the low-temperature permittivity value from the full text of [31] or [58].

### A-04: KTO cubic, no ferroelastic domains, "much more uniform, local, and reproducible"

**Claim (verbatim).** "but it remains cubic, with no ferroelastic domains, and is much more uniform, local, and reproducible in its properties." (p. 2)

**Internal evidence.** The sentence carries no citation. The structural half (cubic, no ferroelastic domains) is background. The comparative half is the paper's motivation and is tested only indirectly: locality by Figs. 2–4 (see C-02), reproducibility by the unsupported cooldown statement (C-04). Each result comes from a single device (S1, S2, D1, D2), and no device yield, device-to-device spread or comparison with an STO device made the same way is given (P-12).

**Literature.** Al-Tawhid et al. state that "KTaO3 is an incipient ferroelectric which remains cubic down to low temperature" [C-008], which supports the structural half. The STO side of the comparison (non-local gating attributed to ferroelastic domains) is reported by [27] [C-001]. No source opened supports "much more uniform … and reproducible" for KTO devices; [45] reports gate-tunable KTO constrictions but not a reproducibility comparison [C-011].

**Alternatives.** Differences between sketched KTO and STO devices could also come from carrier density, growth, writing parameters or device geometry, not only from ferroelastic domains; no comparison isolates the material.

**Standard practice.** A comparative reproducibility claim normally rests on several devices of each kind with the spread of a defined figure of merit (P-12).

**Strongest reading.** KTO remains cubic without ferroelastic domains [C-008]; in the KTO devices shown, side gates couple differently to features a few hundred nanometres apart (C-02). That KTO devices are "much more uniform, local, and reproducible" is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2 (no citation), p. 5 (C-04); C-008; C-001
- **Would settle it:** lever arms and charging energies for several KTO devices and cooldowns, compared with STO devices sketched the same way.

### A-05: Non-local gating in sketched STO [27]

**Check.** The full text of [27] (arXiv version, titled there "Long-Range Nanoelectromechanical Coupling at the LaAlO3/SrTiO3 Interface") reports up and down gates at ~17 and ~23 µm reproducing the subband structure of side gates at ~2 µm "with ~10 times greater voltage applied", attributed to ferroelastic domains [C-001]. The paper's summary is accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: Strong spin-orbit coupling from the Ta 5d band [32, 33]

**Check.** Ref. [33], although titled on superconducting critical field, states that the strong SOC comes from "the constituent 5d t2g orbitals of Ta" [C-008]. Ref. [32] was not opened. The citation use is accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-07: Superconductivity at CZO/KTO(001), Tc ~0.25 K [37]

**Check.** The arXiv version of [37] reports "superconductivity in two-dimensional electron gases (2DEGs) at CaZrO3/KTO(001) heterointerfaces, with a superconducting transition TC up to ~0.25 K" [C-005]. Accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03 (F-05), A-04 (F-02)
- Registry changes made in this phase: none
