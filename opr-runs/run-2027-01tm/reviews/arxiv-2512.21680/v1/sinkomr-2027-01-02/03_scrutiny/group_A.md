# Group A: first-principles calculations

### A-01: Antisites drive the Weyl state into a trivial insulator

**Claim (verbatim).** "Our calculations reveal that increasing antisite defect density progressively destroys the field-forced magnetic Weyl state, eventually driving the system into a trivial magnetic insulator." (Abstract)

**Internal evidence.** Fig. 1e-g show bands along a high-symmetry path for 0/0, 6.25/12.5 and 12.5/25 % (MnBi/BiMn). The Source Data [C-001] give a gap of about 20 meV on that path at 6.25/12.5 and a larger one at 12.5/25. Supplementary Note 2 [C-001] shows each density is one ordered arrangement in a 2×2×1 cell of two septuple layers; 6.25 % is a single exchanged pair, so one layer is defective and the other is not. No Chern number, parity index, Wilson loop or search for nodes away from the path is reported.

**Literature.** Ref. 6 finds that a 0.5-1 % lattice change alone moves MnBi2Te4 between insulator and Weyl states [C-008]. The defective cells are relaxed, so lattice and antisite effects are not separated.

**Alternatives.** (1) An ordered antisite pair breaks the threefold axis, so Weyl points can move off Γ-Z instead of annihilating; a path plot cannot see this. (2) Relaxation or folding in this cell, not disorder, opens the gap. Nothing in the paper excludes either.

**Standard practice.** An invariant or full-zone node search, and more than one configuration (P-18, P-19).

**Strongest reading.** In the two ordered cells computed, a gap opens along the calculated path and widens with antisite content.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e-g, p. 5; C-001
- **Would settle it:** Chern number or full-zone node search for several antisite configurations at 3-6 % MnBi.
- **Summary:** One ordered cell per density and a band path do not establish a trivial insulator.

### A-02: Antisites weaken interlayer AFM coupling

**Check.** Supplementary Tables 3-5 [C-001] give energy differences that reproduce from their totals: the interlayer AFM preference falls with paired antisites (16.9, 6.6, 3.0 meV in MnBi2Te4) and intralayer antiparallel alignment is favoured. Single configurations, without SOC.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Tabulated energies show the stated trend within single-configuration DFT.

### A-03: Sb moves the Weyl points towards Γ

**Check.** Fig. 8a-d show the crossing along Γ-Z moving towards Γ from x = 0 to 0.75 in ordered cells; the paper notes a similar reported trend. One ordering per composition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted bands show the crossing moving towards Γ.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
