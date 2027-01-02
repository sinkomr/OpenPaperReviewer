# Scrutiny, group A: System, calibration and background

### A-01: Kondo-lattice realization

**Claim (verbatim).** "Moiré semiconductors built on angle-aligned transition metal dichalcogenide (TMD) heterobilayers provide a physical realization of the Kondo lattice model … MoTe2/WSe2 moiré bilayers, which realize a chiral Kondo lattice" (Abstract, p. 1)

**Internal evidence.** Supp. Fig. 2 shows a coherence downturn in Rxx(T) in region V; the Kondo-lattice identification rests mainly on earlier work.

**Literature.** [18] (C-001) reports heavy fermions and field-induced Fermi-surface reconstruction in AB-stacked MoTe2/WSe2; [23] (C-005) predicts a chiral (p-wave) Kondo exchange. "Chiral" is a theoretical property of the model, not something measured here.

**Alternatives.** A two-band metal with layer-dependent mass without Kondo coherence is argued against in [18] by the Fermi-surface jump.

**Standard practice.** Established by prior measurement; P-9 met for the Kondo lattice, theory-based for "chiral".

**Strongest reading.** The system is an experimentally supported Kondo lattice whose exchange is predicted to be chiral.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-005
- **Summary:** Rests on earlier experiments and theory that were read and agree.

### A-02: Independent tuning of ν and E

**Check.** Standard dual-gate geometry; the (ν,E) maps show the two axes varied independently. The conversion from gate voltages and its uncertainty are not given (P-4), which is covered by A-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard dual gating, shown by the maps.

### A-03: Moiré period and density, Device I

**Claim (verbatim).** "The 7% lattice mismatch between the Mo- and W-layer gives a moiré period 𝑎𝑀 ≈ 4.8nm and a moiré density 𝑛𝑀 ≈ 4.5 × 10^12 cm-2." (Results, p. 2)

**Internal evidence.** For a triangular lattice n_M = 2/(√3 a_M²). a_M = 4.8 nm gives 2/(1.732 × (4.8×10⁻⁷ cm)²) = 5.0×10¹² cm⁻², not 4.5×10¹² (11 % apart); n_M = 4.5×10¹² cm⁻² gives a_M = 5.06 nm. p. 3 gives 4.6×10¹² with the same 4.8 nm (a_M = 5.0 nm).

**Literature.** Earlier work on this system quotes a_M ≈ 5 nm, n_M ≈ 5×10¹² cm⁻² [18] (C-001), a self-consistent rounded pair.

**Alternatives.** A 4.8 nm value from nominal lattice constants alongside an SdH-calibrated density would explain it; the text presents them as one pair.

**Standard practice.** P-4, P-12: the SdH calibration is named but neither procedure nor uncertainty is given.

**Strongest reading.** Each number is a plausible estimate, but the two cannot both be right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, p. 3 (triangular-lattice geometry)
- **Would settle it:** State the calibration, its uncertainty, and a_M derived from the calibrated n_M.
- **Summary:** a_M and n_M do not satisfy the triangular-lattice relation.

### A-04: Five-region phase diagram

**Check.** [22] (C-003) reports exactly a Mott insulator at ν = 1 and a band insulator at ν = 2 for Mo-layer-only doping.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited source states it.

### A-05: Weak correlation in the W layer

**Check.** [22] (C-003) reports a metal with no correlated insulator in the W-only region and attributes it to weak correlation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the cited source.

### A-06: Chiral Kondo model

**Check.** [23] (C-005) derives a p-wave chiral form of the interlayer coupling and a topological hybridization gap (mean-field theory).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the cited theory.

### A-07: Prior observations of chiral Kondo physics

**Check.** [18] (C-001) reports items 1 and 2, [21] (C-002) item 3 and [22] (C-003) item 4 as experimental evidence. [21] and [22] are preprints.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Each item is reported by the cited sources.

### A-08: Field-tuned phases at ν = 1

**Check.** Fig. 1e shows Rxx at 0 T, not Rxy or a magnetic probe, so the phase identities are taken from earlier work; [30] (C-010) reports this sequence. A note, not a fault: the sentence says "in agreement with previous studies".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the cited sequence; identities rest on prior work.

### A-09: Decoupled hole gas after breakdown

**Claim (verbatim).** "𝑅𝑥𝑦 (< 0) corresponds to a hole Fermi surface with density 𝜈𝑊 in most of the accessible area within region IV." (Results, p. 3, Fig. 1g)

**Internal evidence.** Fig. 1g shows the sign of Rxy (negative, pale) over much of region IV; no Hall density is extracted and the ±30 kΩ colour scale cannot show the magnitude. Vertical SdH stripes in Fig. 1f show a Fermi surface independent of E.

**Literature.** [18] (C-001) extracts Hall density ≈ hole density x above the breakdown field in the same material.

**Alternatives.** Any hole-like pocket of another size would give the same sign.

**Standard practice.** P-3: a Hall density against ν_W would be the normal support.

**Strongest reading.** Region IV is hole-like above breakdown, consistent with a density ν_W as found earlier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1g; C-001
- **Would settle it:** Plot the Hall density at 4.4 T against ν − 1.
- **Summary:** Sign is shown; the density ν_W is not extracted.

### A-10: Density calibration

**Claim (verbatim).** "We calibrated the moiré density and moiré period from the SdH oscillations observed in the 𝑅𝑥𝑥 map versus 𝜈 and 𝐸 at high magnetic fields." (Methods, p. 7)

**Internal evidence.** No oscillation analysis, fit or uncertainty is shown; the quoted outputs are inconsistent (A-03). The filling 4/3 of the headline state depends on this calibration: a 1 % error in n_M moves ν by 0.013.

**Literature.** [18] (C-001) uses the same kind of calibration.

**Alternatives.** Calibration from gate capacitance alone; not excluded or needed.

**Standard practice.** P-4: a short description and uncertainty on ν are expected.

**Strongest reading.** Quantum oscillations were used; their accuracy is unknown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 7; pp. 2, 3
- **Would settle it:** Show the Landau-fan fit and quote δn_M and δν.
- **Summary:** Method named without procedure or uncertainty.

## Group A summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
