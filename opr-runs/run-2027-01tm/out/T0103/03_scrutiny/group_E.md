# Group E: Thickness dependence and mechanism

### E-01: Thickness threshold

**Claim (verbatim).** "The spin-charge conversion remains robust for thicknesses above 10 nm but falls rapidly with reducing thickness and vanishes at 5 nm." (Abstract; Fig. 4)

**Internal evidence.** Fig. 4: 4–5 µV at 22–60 nm; 3.0 at 15 nm; 0.5–1.0 at 10 nm; 1.0 at 8 nm; 0 ± 0.6 at 5 nm. Above 10 nm the only points are 15 nm (about two thirds of the plateau) and 22–60 nm, so "robust above 10 nm" holds only loosely; the text (p.12) says nearly constant down to about 20 nm, with a gradual reduction at 15 nm. Injection current, temperature and spacing are not given for Fig. 4.

Calculation for 5 nm: ρ ≈ 430 µΩ·m at 300 K (read from Fig. 2B; the lowest value in the measured range) gives ρ/t ≈ 8.6×10⁴ Ω per square; a 100 × 1.5 µm wire is then about 6 MΩ. 0.4 mA (used for Fig. S10) would need 2.3 kV, and 0.7 mA 4 kV, which is implausible for a precision current source (the instrument's compliance limit was not verified here). If the current was limited to about 20 µA, the signal expected from the Fig. 3C slope (11 µV/mA) is about 0.2 µV, below the 0.6 µV error bar. Assumes the spin-device wire has the Hall-bar resistivity; a tenfold lower resistivity would still need 240 V at 0.4 mA.

**Literature.** Reference 34 concerns bulk Bi2Te3, not thickness control.

**Alternatives.** Lower injection current; lower spin-current generation in a more resistive film; interface discontinuity in thin sputtered films.

**Standard practice.** P-20: one point per thickness except 10 nm; error bars undefined.

**Strongest reading.** The reported ΔV is clearly smaller at 10 nm and below than at 22–60 nm, if all were taken at one current.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 2B, p.12, Methods
- **Would settle it:** ΔV/I per thickness with the current, temperature and spacing, including a 5 nm device driven within the source compliance.
- **Summary:** The signal falls already at 15 nm and strongly at 10 nm, and the 5 nm null has no stated drive current.

### E-02: Hybridization and a trivial insulating phase

**Claim (verbatim).** "This is consistent with hybridization-induced emergence of a trivial insulating phase, which is supported by the coherency factor estimated from the magnetoconductance of Bi2 Te3 ." (Abstract)

**Internal evidence.** Evidence: high resistivity at 5 nm and α ≈ 0. Neither identifies a gap or its topology. α ≈ 0 is expected for any film with conductance far below e²/h (B-10). The signal is already down fivefold at 10 nm, about ten quintuple layers.

**Literature.** In-situ ARPES on MBE Bi2Te3 films of 5–10 quintuple layers reports similar electronic structure with a Dirac cone [C-003]. For Bi2Se3 a gap appears below six layers [C-004]; that is a different compound, and a gap alone does not establish a trivial phase.

**Alternatives.** Disorder-driven (Anderson) insulator; island or discontinuous growth; drive current limit (E-01). None is excluded.

**Standard practice.** P-12: a phase assignment needs a spectroscopic or topological probe.

**Strongest reading.** The 5 nm film is highly resistive with no resolvable WAL or nonlocal signal.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2B, 2C, Fig. 4; C-003; C-004
- **Would settle it:** ARPES or tunnelling on 5 nm sputtered films showing a gap at the Dirac point.
- **Summary:** No gap or topology measurement is made; the suppression starts where surfaces cannot hybridize, and MBE Bi2Te3 of about 5 layers shows a Dirac cone.

### E-03: Coherency factor tracks conversion

**Claim (verbatim).** "The extracted coherency factor, plotted as a function of thickness, shows excellent agreement with the spin-transport data, indicating that the efficiency of spin–charge conversion is dominated by the topological surface states." (p.13, Fig. 4)

**Internal evidence.** α exists at 5, 12, 15, 70 nm; ΔV at 5, 8, 10, 15, 22, 24, 25, 60 nm: two shared thicknesses, one of them the 5 nm null. The two axes are scaled independently. α measures the number of coherent channels at 2 K, not conversion efficiency, and does not distinguish surface from bulk channels (paper p.7 says it is an effective contribution).

**Literature.** A single-channel WAL prefactor in a doped film is understood as coupled surface and bulk [C-006].

**Alternatives.** Any quantity that saturates with thickness, including bulk spin Hall conversion with a few-nanometre spin diffusion length or simply disorder, gives the same shape (hypothesis).

**Standard practice.** No fit, no correlation measure.

**Strongest reading.** Both α and the voltage are smaller in thinner films.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4, p.7; C-006
- **Would settle it:** α and ΔV/I on the same films at many thicknesses, compared with a bulk spin-diffusion model.
- **Summary:** Four α values, two at thicknesses shared with voltage data, on a freely scaled second axis, cannot tie conversion to surface states.

### E-04: Surface states dominate

**Claim (verbatim).** "These results establish that spin-momentum-locked surface states dominate interfacial spin transport in the decoupled regime." (Abstract)

**Internal evidence.** Against the claim: p.9 says the bulk contribution cannot be avoided because the Fermi level is in the conduction band; the density of order 10^15 cm⁻² leaves at most a few percent to surface states (B-05); p.13 states the thickness dependence "suggests that spin transport is primarily governed by bulk conduction". For it: a plateau above 20 nm.

**Literature.** Surface-state dominance in TIs is usually shown with bulk-insulating films [C-003].

**Alternatives.** Bulk inverse spin Hall effect saturating above a spin diffusion length gives a plateau too. Surface conversion would also be shunted by the metallic bulk.

**Standard practice.** P-13: one indirect line of evidence.

**Strongest reading.** The films with a large signal are strong spin–orbit conductors; the origin within them is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.13 sentence on bulk conduction; pp.7, 9
- **Would settle it:** Fermi-level tuning into the gap (gate or compensation), with conversion tracked against it.
- **Summary:** No measurement separates surface from bulk, carrier density is bulk-like, and the paper's own discussion points to bulk.

### E-05: Bulk conduction governs spin transport

**Claim (verbatim).** "The conventional thickness dependence observed here suggests that spin transport is primarily governed by bulk conduction, as surface-state contributions are expected to be independent of thickness." (p.13)

**Internal evidence.** The abstract and conclusion attribute the signal to surface states; this sentence attributes it to bulk.

**Literature.** None needed.

**Alternatives.** Surface states with hybridization or disorder also depend on thickness, as the paper says two sentences earlier.

**Standard practice.** No model fit.

**Strongest reading.** The thickness dependence is compatible with bulk conversion. Elsewhere the paper states that the voltage is the net effect of surface and bulk (p.9) and that its sign may come from either (Methods 0.3), and no abstract or conclusion statement rests on bulk transport, so the sentence needs correction or removal without changing any of them. The conflict with the surface-state claim is counted under E-04.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; abstract
- **Would settle it:** Fit ΔV/I with measured ρ(t) to bulk spin-diffusion and surface models and state which is ruled out.
- **Summary:** The thickness curve alone does not establish bulk origin, and the sentence contradicts the abstract.

### E-06: Film resistance has no influence

**Claim (verbatim).** "Though the resistance of the lowest thickness is the largest (Fig. 2A), it does not influence our spin transport." (p.12)

**Internal evidence.** See the 5 nm calculation in E-01 (megaohm injector). The figure meant is Fig. 2B.

**Literature.** Published Fig. S8 attributes distorted P–E loops at 5 nm to electrode resistance [C-009].

**Alternatives.** Compliance-limited current; voltmeter loading and noise at high source resistance.

**Standard practice.** None given.

**Strongest reading.** BiFeO3 still switches under a 5 nm electrode.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2B, Methods dimensions, Fig. S10 current
- **Would settle it:** Report injection current, compliance state and detector resistance for each point of Fig. 4.
- **Summary:** No test is shown, and film resistance sets both the reachable current and the open-circuit voltage.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
