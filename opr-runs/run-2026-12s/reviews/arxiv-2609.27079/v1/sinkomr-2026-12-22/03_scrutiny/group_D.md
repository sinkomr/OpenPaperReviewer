# Group D: Energy scales and temperature

### D-01: exciton binding energy of about 100 meV

**Claim (verbatim).** "The exciton binding energy, EB ≈ 100 meV, is given by the difference between the BCB edge at ∆t = 0.7 ps" (p. 6)

**Internal evidence.** The upper ("BCB") peak cools from about 0.365 eV to 0.244 eV and ends at the same energy as the "exciton" peak, 0.244 eV (Fig. 2b). In Fig. 2a the two components at 3.0 and 26.5 ps sit at nearly the same energy with different widths. So the 100 meV is how far the hot-carrier peak relaxes, not a separation between a band edge and a bound state. Fig. 2b starts near 1.5 ps although the definition uses 0.7 ps. The caption also calls the "overall shift" of the upper peak EB, about 120 meV.

**Literature.** An excitonic feature lies one binding energy below the conduction-band minimum [C-014]; that requires the minimum measured after cooling.

**Alternatives.** Hot-carrier cooling within a multiband conduction band, which the paper notes, calling the value an upper bound. That caveat does not remove the finding: p. 6 still uses EB as an energy scale of a bound state, and these data do not separate it from zero.

**Standard practice.** Separation from the thermalised band edge, or a resonance energy from optics (P-13).

**Strongest reading.** EB lies between zero and about 100 meV; these data do not resolve a nonzero value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** simultaneous resolution of the conduction edge and a separate feature below it after thermalisation.
- **Summary:** Both fitted peaks end at the same energy.

### D-02: a 20 meV BCS gap opens

**Claim (verbatim).** "the displacement of the excitonic state by 20 meV down in energy … may be interpreted as the second energy scale, the opening of gap ∆ in the excitonic energy level." (p. 6)

**Internal evidence.** The k = 0 position moves from about 0.259 eV to 0.244 eV (Figs. 2b, 3b), 15-20 meV, against 50 meV resolution. No gap is observed: there is one feature, no second branch, and no splitting from a reference. At 300 K, where the paper says there is no pairing, the single fitted peak also moves down. Its whole shift (65-83 meV; C-05) includes hot-carrier cooling, like the 110 K upper peak, so it is not the like-for-like number. After cooling, from 3.0 to 26.5 ps, the 300 K peak still moves about 16 meV (Fig. 3c), against about 9-12 meV for the 110 K lower peak (Figs. 2b, 3b). So drifts of this size occur without pairing and do not by themselves identify a gap. The paper words the reading as "may be interpreted", but uses the value as Δ in Fig. 2 and to compute Tc. The SPV bound is of the same size (B-05).

**Literature.** For 3D topological insulators Triola et al. estimate an excitonic gap below 1 meV for a dielectric constant of about 100 [C-001]. That is a theory estimate for a different parameter set, not a limit for this compound.

**Alternatives.** Cooling, band-gap renormalization with changing density, slow SPV, fit mixing. None excluded.

**Standard practice.** A gap seen as two branches or back-bending, vanishing above Tc, with uncertainty (P-2, P-14).

**Strongest reading.** The fitted peak at Γ drifts down by 15-20 meV between about 1 and 27 ps.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3b, 3c, 8c; C-001
- **Would settle it:** temperature dependence of a directly resolved splitting or back-bending with one analysis model.
- **Summary:** A small drift of one peak, comparable to late-time drift at 300 K, is read as a gap.

### D-03: Tc of about 150 K, a lower bound

**Claim (verbatim).** "From this relation, we can estimate the pairing temperature in MBST as Tc ≈ 150 K." (p. 6-7; also conclusion)

**Internal evidence.** The input is Δ = 20 meV at 110 K (D-02). The formula used is not written. With the weak-coupling interpolation Δ(T) = 1.764 kB Tc tanh(1.74 sqrt(Tc/T - 1)): Tc = 150 K gives Δ(110 K) = 22.8 x 0.782 = 17.8 meV; Tc = 160 K gives 24.3 x 0.826 = 20.1 meV. So the arithmetic is about right if the input were a BCS gap. No uncertainty is given. A higher real temperature would raise Tc, which is the lower-bound argument; it assumes the signatures are condensation.

**Literature.** Ref. 34 is the BCS theory (not opened); its weak-coupling relation is not shown to apply to a photoexcited, non-equilibrium population.

**Alternatives.** As D-02.

**Standard practice.** Measured Δ(T) or an observed onset (P-2, P-7).

**Strongest reading.** If a 20 meV weak-coupling gap existed at 110 K, Tc would be about 160 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: p. 6-7
- **Would settle it:** a temperature series showing the onset of the signature.
- **Summary:** Tc is computed from one unestablished gap value at one temperature.

### D-04: Tc compared with other systems

**Claim (verbatim).** "The inferred Tc is on par with charge-density wave exciton insulator candidates [5], and orders of magnitude higher than in 2D electron-hole bilayers [10]." (p. 7)

**Internal evidence.** Rests on D-03.

**Literature.** Kogar et al. give 190 K for TiSe2 [C-011]; Qi et al. find condensates up to about 1.8 K in MoSe2/hBN/WSe2 [C-006]. The reference values are as described.

**Alternatives.** Not applicable.

**Standard practice.** A comparison needs an established value on both sides (P-7).

**Strongest reading.** The literature values are right; this work's Tc is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: p. 7; C-006; C-011
- **Would settle it:** an established Tc for this material.
- **Summary:** The comparison rests on an unestablished Tc.

### D-05: 2D equilibrium condensates occur only at milli- to few kelvin

**Claim (verbatim).** "our system represents a high-temperature counterpart to electrostatic ECs achieved in 2D materials at a milli- to few-kelvin range [6–10]." (p. 10)

**Internal evidence.** None; a literature statement.

**Literature.** The paper's own refs. 8 and 9 report monolayer WTe2 excitonic-insulator behaviour far above a few kelvin: Sun et al. from room temperature to 100 K with excitons formed and condensing "at high temperature" [C-004]; Jia et al. insulating behaviour with a regime boundary near 100 K [C-005]. Ref. 10's bilayers condense below about 1.8 K [C-006].

**Alternatives.** The sentence says "electrostatic ECs", which may intend gate-defined bilayers only; the cited list includes the monolayers.

**Standard practice.** Restrict the comparison to the systems it holds for (P-9).

**Strongest reading.** Bilayer electron-hole condensates appear at kelvin temperatures or below.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005; C-006
- **Would settle it:** rewording to bilayers and citing only those.
- **Summary:** Two of the cited works report much higher temperatures.

### D-06: larger gap than the undoped parent

**Claim (verbatim).** "Moreover, we observe a larger band gap in MBST compared to MnBi2Te4 without any Sb-doping." (p. 6)

**Internal evidence.** No gap is measured for either compound in this paper: no conduction-band minimum in equilibrium, and no parent data.

**Literature.** No reference is given.

**Alternatives.** Not applicable.

**Standard practice.** Both gaps from data under like conditions (P-4).

**Strongest reading.** None beyond the assertion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** equilibrium or pumped gap values for both compounds.
- **Summary:** Asserted without data.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
