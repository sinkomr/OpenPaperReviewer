# Group B: Ambient-pressure transport

### B-01: Tc suppression by Fe

**Check.** Fig. 2c gives onset Tc = 5.3, 4.7, 2.0, 1.9, 1.85 ± 0.1 K for x = 0 … 0.48, and Fig. 3a gives 5.3 and 4.7 K diamagnetically for x = 0, 0.10, consistent with the text. For x = 0.27–0.48 the transitions are resistive only (³He data in Figs. S7–S12, not supplied), and the absence of SC for x = 0.67 to 0.4 K rests on Fig. S14 (not supplied). The trend itself is plain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Tc values in Fig. 2c and 3a agree with the text; low-temperature curves are in the unavailable SI.

### B-02: Bulk transition for x = 0, 0.10

**Check.** Fig. 2g shows clear specific-heat anomalies near 4.5 K for x = 0 and 0.10 and none above 2 K for higher x, as stated; a heat-capacity jump is the standard bulk test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2g shows the specific-heat jumps that establish bulk SC for x = 0 and 0.10.

### B-03: Negative, quasi-linear Hall resistivity

**Check.** Fig. 2b: all ρyx(H) at 10 K are negative; x ≥ 0.10 are close to linear, while x = 0 is visibly concave (steeper below ≈ 3 T), a sign of more than one carrier type. "Dominant electron-type carriers" is a fair reading of the sign; the curvature for x = 0 is a caveat that matters for B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The Hall slopes are negative for all x; x = 0 shows some curvature, which matters for the carrier-density analysis, not for this observation.

### B-04: Single-band carrier density and its doping trend

**Claim (verbatim).** "The electron carrier density ne can thus be estimated from ne = 1/(eRH) … the carrier density ne initially increases with doping and then plateaus upon further Fe substitution." (p. 6, Fig. 2c)

**Internal evidence.** Recomputed from Fig. 2b at 9 T (calculation): x = 0: RH = 11.9 × 10⁻⁸ Ω m / 9 T = 1.32 × 10⁻⁸ m³ C⁻¹ → ne = 4.7 × 10²⁶ m⁻³; x ≥ 0.27: 2.1 × 10⁻⁸ / 9 = 2.33 × 10⁻⁹ → 2.7 × 10²⁷ m⁻³. These agree with Fig. 2c (0.4 and 2.5–2.6 × 10²⁷) within reading. With a = 9.909 Å and Z = 2 (cell volume 9.73 × 10⁻²⁸ m³), the parent value is 0.23 electrons per formula unit and the doped value 1.3 per formula unit. Fe has one d electron fewer than Rh, and the paper itself says "Fe doping can introduce holes" (p. 13). Substituting 0.27 Fe would remove ≈ 0.27 electrons per formula unit in a rigid-band picture, yet the single-band ne increases by ≈ 1.0 electron per formula unit between x = 0.10 and 0.27, then stays flat to x = 0.67. No uncertainties are given.

**Literature.** Naren et al. [C-001] discuss Rh17S15 as a multiband system with "a strong compensation due to oppositely charged carriers", which is the situation in which 1/(eRH) does not measure any one carrier density. The paper's introduction (p. 3) notes a Hall-sign reversal near 60 K in the parent, also a multiband signature.

**Alternatives.** In a compensated two-carrier metal, RH = (nhµh² − neµe²)/[e(nhµh + neµe)²]; a change in the mobility ratio (for example extra scattering of one carrier type by Fe moments) changes RH by large factors with no change in either density. That reading accounts for a step in |RH| on doping that runs opposite to the electron count; the single-band reading does not.

**Standard practice.** Multiband Hall data are fitted with a two-carrier model jointly with MR, or ne is presented explicitly as an effective single-band value with that caveat (P-25, P-3).

**Strongest reading.** The Hall coefficient at 10 K drops by about a factor of five between x = 0.10 and 0.27 and then stays constant. Its conversion into an electron density is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c, p. 13; C-001
- **Would settle it:** a two-band fit of ρyx(H) and MR at several temperatures, or quantum-oscillation / ARPES carrier counts, for x = 0 and one doped sample.
- **Summary:** RH is measured, but its single-band conversion to ne is doubtful in a compensated multiband metal and runs opposite to the hole doping Fe should give.

### B-05: Logarithmic upturn consistent with Kondo scattering

**Claim (verbatim).** "revealing a clear-cut logarithmic increase in resistivity with decreasing temperature, which is consistent with a Kondo-like scattering scenario" (p. 7)

**Internal evidence.** Fig. 2e: for x = 0.27 the −lnT line follows the data from ≈ 10 to ≈ 33 K, a span of about half a decade, and the upturn amplitude is ≈ 3.8 µΩ cm, ≈ 1.7% of ρ. The semi-log plot (Fig. S7) and the field dependence are in the SI.

**Literature.** The cited works (refs. 30–33) are not opened; the claim is only of consistency.

**Alternatives.** Over half a decade, lnT cannot be told apart from the T^(−1/2) form of electron–electron interaction or from weak-localization corrections; the paper says it excludes these in the SI (B-06). Spin-disorder scattering from dilute Fe moments with RKKY interactions also gives an upturn.

**Standard practice.** A Kondo lnT is normally shown over at least a decade, with the field dependence and a fit compared with the alternatives (P-8, P-11).

**Strongest reading.** For x = 0.27 there is a small upturn compatible with lnT over ≈ 10–33 K; it is consistent with Kondo scattering among other mechanisms.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Would settle it:** ρ(T, H) over a wider temperature range, fitted with lnT, T^(−1/2) and weak-localization forms with residuals.
- **Summary:** The upturn is compatible with lnT over only half a decade; "consistent with" holds, "clear-cut" is not shown in the main text.

### B-06: Exclusion of EEI and weak localization

**Check.** The reasons are stated to be in the Supplementary Information, which was not supplied; nothing in the main text shows the comparison.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** the SI analysis of ρ(T) and magnetoconductance against EEI and WL forms.
- **Summary:** The exclusion of electron–electron interaction and weak localization is argued only in the unavailable SI.

### B-07: Negative MR and the onset of Kondo scattering

**Claim (verbatim).** "Similar negative MR behavior has been reported in Kondo systems 36,37. These results suggest that the resistivity minimum at 33 K mark the onset of Kondo scattering" (p. 7)

**Internal evidence.** Fig. 2d shows small negative MR at low fields for x = 0.27–0.67 (several curves scaled ×10, so the raw MR is of order 0.1%), including x = 0.48 and 0.67, which have no resistivity upturn (p. 6). Negative MR thus does not track the upturn.

**Literature.** Refs. 36, 37 not opened. That negative MR also comes from field suppression of spin-disorder scattering by any paramagnetic moments is a standard result; it is used here only as reasoning.

**Alternatives.** Field alignment of paramagnetic or glassy Fe moments reduces spin-disorder scattering in all doped samples whatever the Kondo physics. The temperature of a resistivity minimum is set by the balance between the phonon term and the upturn term, not by TK.

**Standard practice.** Kondo scaling of MR (MR as a function of H/(T + TK)) or Hamann-type fits of ρ(T) give TK (P-8).

**Strongest reading.** Doped samples carrying Fe moments show negative MR, consistent with magnetic scattering; identifying the 33 K minimum as a Kondo onset temperature is a label, not a measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, p. 6
- **Would settle it:** MR scaling with H/(T + T0) at several temperatures for x = 0.27.
- **Summary:** Negative MR appears also in samples without an upturn; it shows magnetic scattering, not specifically a Kondo onset at the minimum.

### B-08: T* = 7 K as Kondo-lattice coherence

**Claim (verbatim).** "Below 𝑇 ∗ , as coherence develops among the scatterers, the resistivity begins to decrease again (Fig. S3). We therefore identify 𝑇 ∗ = 7 K as the coherence temperature for x = 0.27 sample" (p. 7)

**Internal evidence.** Fig. 2e: ρ peaks at 7 ± 1 K and falls by ≈ 0.4 µΩ cm (≈ 0.2%) to 2 K. The same sample has a spin-freezing temperature Tf = 2.7 K (Fig. 3a) and a resistive Tc onset ≈ 2.0 K (Fig. 2c). T* ≈ 2.6 Tf for x = 0.27 and T* ≈ 6 K ≈ 2 Tf for x = 0.34 (Fig. 3d). In the Kondo-lattice scenario the moments are a dense lattice, but here the moments are 0.27 Fe per 17 transition-metal atoms (≈ 1.6% of sites). The "T* = 60 K" of the parent (p. 7, Fig. 3d) is a different feature, a broad hump with no preceding lnT rise, yet it is drawn on the same T* line. Were the lattice formed by the local Rh moments the paper proposes (p. 12), dilution would not apply; but those moments are not established (D-01: ≈ 10⁻⁴ µB/f.u.; D-10 Cannot Evaluate), and the 7 K maximum is seen only in an Fe-bearing sample, just above its own Tf and Tc (Phase 7 defence pass).

**Literature.** CeCoIn5 and CeCu6 (refs. 43, 44) are stoichiometric Ce lattices; their coherence maxima are tens of per cent of ρ. A resistance maximum above the freezing temperature in dilute spin-glass alloys is described by Ford & Mydosh [C-008], record only, unverified, so it is used here as a hypothesis, not as a basis.

**Alternatives.** (i) Freezing of interacting Fe moments, which reduces spin-disorder scattering below a temperature of a few Tf; Tf is measured on this very sample. (ii) Superconducting fluctuations above the 2.0 K onset. (iii) Inter-impurity (RKKY) interactions in a dilute alloy, which also produce a maximum without coherence. Nothing in the paper tests these.

**Standard practice.** A Kondo-lattice coherence claim normally rests on a dense moment lattice, a coherence peak of large amplitude, Fermi-liquid T² below it, and a thermodynamic or spectroscopic signature of hybridization (P-8, P-12).

**Strongest reading.** x = 0.27 shows a small resistivity maximum at 7 K above its spin freezing and superconducting temperatures; its origin is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. 3a, Fig. 3d, Fig. 2c
- **Would settle it:** ρ(T) for x = 0.27 in fields that suppress both SC and spin freezing, together with the field dependence of Tf, to see whether the 7 K maximum follows Tf or stays put.
- **Summary:** A 0.2% resistivity drop at ≈ 2.6 Tf in a dilute (1.6% of sites) Fe alloy has ordinary explanations the paper does not exclude.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04 (C-03, C-04, C-08, C-09); B-05, B-07, B-08 (heavy-fermion narrative, F-03)
- Registry changes made in this phase: none
