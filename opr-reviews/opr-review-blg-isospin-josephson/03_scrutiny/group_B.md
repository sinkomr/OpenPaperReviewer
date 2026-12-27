# Group B: Supercurrent across the phase diagram

Re-read: p.2-3, Fig. 1d-g, Fig. 2c, Fig. 4d, Figs. S3-S6; [45] full text (C-001).

### B-01: RN map reproduces the BLG phase diagram

**Claim (verbatim).** "The map of RN reproduces the transport phase diagram of BLG, with resistive transitions signaling the IF, PIP1, and PIP2 phase boundaries." (p.2)

**Internal evidence.** Fig. 1f shows diagonal resistive features in the (n, D) plane at large |D|, with IF, PIP1 and PIP2 marked by arrows. No overlay or quantitative comparison with the boundaries of [45] is given, and n and D carry an unstated capacitance-scale uncertainty (A-05). RN here is a two-terminal resistance that includes contact and pn-interface resistance (A-04), not the four-terminal Rxx of [45]. No quantum oscillation or other fermiology measurement in this device identifies the phases; the labels rest on the resemblance of the pattern to [45] and [46].

**Literature.** [45] (C-001, full text) identifies IF1, PIP1, PIP2, Sym12 and Sym4 in BLG from quantum-oscillation frequencies, with PIP1 adjoining IF1 at low density. The sequence the paper describes on p.2-3 (IF at lowest density, then PIP1, then a symmetric phase, then PIP2) is consistent with that.

**Alternatives.** Resistive features in a two-terminal junction can also come from contact or pn-interface resonances; their dispersion along lines of fixed D-dependent density argues for bulk phase transitions, but no test separates them.

**Standard practice.** Phase identification in a new device normally uses a phase-resolving probe in the same device (quantum oscillations, compressibility) or a quantitative overlay with published boundaries (P-2, P-32).

**Strongest reading.** RN shows resistive boundaries whose pattern in (n, D) resembles the BLG isospin phase diagram of [45], allowing a tentative assignment of IF, PIP1 and PIP2.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; C-001
- **Would settle it:** quantum oscillations (or capacitance) in the same device at the (n, D) points used, or an overlay of the RN boundaries on those of [45] with the capacitance-scale uncertainty.

### B-02: Critical current finite over almost the whole phase diagram

**Check.** Fig. 1e shows finite Ic (yellow to purple) over most of the map, with Ic = 0 regions mainly in a band at low |n| and high |D| (assigned IF) and along some boundaries; Fig. S5 shows supercurrent lobes at most D values. Ic is from AH fits (A-06), so "finite" means a fitted Ic above zero in a regime where the zero-bias resistance is not zero; this is the usual meaning in thermally rounded junctions and is stated in the paper.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: IF is resistive with no supercurrent

**Check.** In Fig. 1g (D = -1.0 V/nm) the range assigned to IF shows no dip in dV/dI at zero bias, and Fig. 1e has Ic = 0 there. Consistent with the model statement that a single-flavor state cannot absorb a pair (F-03). At D = -1.2 V/nm the low-density end of Fig. 4d (n ≈ -2.4 to -2.6) shows strong supercurrent on what Fig. S7 calls the "IF side", so the claim holds for the IF region proper but where IF begins at D = -1.2 V/nm is not marked.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Induced superconductivity coexists with isospin order in PIP1 and PIP2

**Claim (verbatim).** "Thus, in both partially-polarized states we are able to realize isospin-polarized JJ's where induced superconductivity coexists with isospin order." (p.3)

**Internal evidence.** At D = -1.0 V/nm, supercurrent appears "on the edge of the PIP1 phase" and on PIP2's "high-density, low-polarization edge" (Fig. 1g). At D = -1.2 V/nm, interference patterns with finite Ic are measured over n ≈ -3.9 to -2.4 (Figs. 2c, 4d, S3), a range the paper places inside PIP1, and Fig. S6 shows patterns across PIP2. So the supercurrent exists at gate settings assigned to the polarized phases, which rests on B-01. That the supercurrent passes through polarized BLG, and not through regions where the order is absent or weaker, is not shown independently (P-21, P-25). The paper's own reconstruction at n = -2.9 (Fig. 4c) puts the current in two narrow channels, and E-04 concludes that transport there is "predominantly along the edges", where fringing fields make n and D differ from the bulk values.

**Literature.** [45] (C-001) reports the phases in a different, four-terminal device; it does not address proximitized transport.

**Alternatives.** (1) Supercurrent through edge or fringe regions in a different (less polarized or symmetric) phase: not excluded, and suggested at some densities by the paper's own Fig. 4b-c. (2) Coexistence of domains near first-order boundaries, with supercurrent through symmetric domains: not excluded; no hysteresis data (P-33). (3) Supercurrent through the polarized bulk: consistent with the systematic change of the interference pattern across PIP1 (C-02), which follows the phase rather than a fixed geometric channel; this is the strongest point in favour.

**Standard practice.** Show that the supercurrent is carried by the phase of interest, e.g. by a uniform J(y) inside the phase, by a temperature or field dependence tied to the order, or by devices of different widths (P-21, P-25, P-28).

**Strongest reading.** Supercurrent is measured at gate settings assigned to PIP1 and PIP2, mostly near their low-polarization boundaries, and its interference pattern changes systematically as these phases are entered; that it is carried by the isospin-ordered bulk is likely but not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g, Fig. 2c, Fig. 4b-c, Fig. S6
- **Would settle it:** a measurement locating the supercurrent within the polarized region (DF reconstruction showing bulk current across PIP1, or scanning SQUID/current imaging), together with quantum oscillations confirming the phase at the same (n, D).

### B-05: Injected pairs become inter-valley pairs

**Check.** In BLG the states at k and -k measured from Γ lie in opposite valleys, so a time-reversed pair (k↑, -k↓) injected from an s-wave lead becomes an inter-valley pair if valley is conserved at the interface. SI VII states the needed assumption ("valley-conserving (atomically smooth) contacts"). The edge contacts here are etched, so intervalley scattering at the interface is possible, but that would add channels rather than remove this one. Supported as a statement of the model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (all phase-specific claims), B-04 (D-02, G-01), B-05 (D-02)
- Registry changes made in this phase: none
