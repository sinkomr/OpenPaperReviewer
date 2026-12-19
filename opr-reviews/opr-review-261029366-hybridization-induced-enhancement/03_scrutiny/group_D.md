# Group D: Nernst effect

### D-01: Nernst linear in B, negligible above TF, maximum near 20 K

**Claim (verbatim).** "the Nernst signal Syx = Ey /∇x T varies nearly linearly with magnetic field up to 9 T at all measured temperatures. Above TF , Syx is nearly negligible. Upon cooling below this temperature, it increases rapidly and develops a maximum around 20 K [Fig. 3(b)]." (p5)

**Internal evidence.** Fig. 3(a): Syx(B) is linear in B at 2–100 K with noise of ~±0.2 µV/K; the 80 and 100 K traces are flat. Fig. 3(b): |Syx(9 T)| is ~0 at 80–100 K, ~0.25 at 70 K, rises to ~4.4 µV/K at 17–20 K, and falls to ~0.8 at 2 K. Magnitudes in (a) and (b) agree (the sign differs, see D-02). The raw field sweeps are shown (P-15), which is good practice.

**Literature.** Not needed.

**Alternatives.** A misalignment pickup of Sxx would be even in B and is removed by antisymmetrization (A-03).

**Standard practice.** Adequate; error bars absent (P-21).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a,b)

### D-02: Sign of Syx in Fig. 3(b)

**Claim (verbatim).** "(b) Temperature dependence of Syx measured at 9 T." (Fig. 3 caption)

**Internal evidence.** In Fig. 3(a), Syx at B = +9 T is negative at every temperature below 80 K (e.g. ~−4.5 µV/K at 15–20 K). Fig. 3(b) plots the same quantity as positive (~+4.4 µV/K at 20 K). Either (b) shows −Syx or |Syx|, or (a) uses the opposite field convention. Magnitudes agree, and Fig. 3(c,d) use magnitudes or normalized values, so no conclusion changes.

**Strongest reading.** Fig. 3(b) shows the magnitude of Syx at 9 T.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3(a), Fig. 3(b)
- **Would settle it:** a statement of the sign convention, or plotting Syx(+9 T) with its sign.

### D-03: Nernst enhancement from correlated quasiparticles; phonon drag not dominant at 30–80 K

**Claim (verbatim).** "The rapid enhancement of Syx below TF suggests that the Nernst signal is strongly modified by the emergence of correlated quasiparticles. Although a phonon-drag contribution may generate a peak-like Nernst response, it is unlikely to be the dominant contribution, particularly over the intermediate-temperature range of 30–80 K." (p5)

**Internal evidence.** The onset at TF (D-01) is the main evidence; phonon drag is set aside above ~37 K by the ΘD/5 rule of thumb (C-07). At 40–70 K the Nernst signal is 0.25–2.6 µV/K, i.e. already a large fraction of the peak, outside the window, which supports a non-phonon-drag origin there. The semiclassical estimate (D-06) overestimates the signal above 20 K by factors of 2–20, so the quantitative electronic account is weakest exactly in the 30–80 K range.

**Literature.** As in C-03: [29] and [28] place flat-band coherence and short-range order at the same temperature [C-002, C-003].

**Alternatives.**
1. Fermi-surface change or anomalous Nernst-like contributions from short-range magnetic order at TF: not tested (no magnetization or field-angle data).
2. Multiband (ambipolar) Nernst from electron and hole pockets whose mobilities change below TF: possible in a flat-plus-dispersive system; not tested (single-band Hall analysis only, B-06).
3. Phonon drag above 37 K: argued against by a heuristic; not measured.

**Standard practice.** P-27 asks that other carriers and phonons be estimated and excluded when a transverse signal is attributed to a particular source. Phonons are argued; multiband and magnetic contributions are not addressed.

**Strongest reading.** The Nernst signal appears below TF and is large between 30 and 80 K, above the expected phonon-drag window; an electronic origin linked to the low-temperature state is likely, but its link to hybridization rather than to the magnetic correlations or multiband transport is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b), p4–5; C-002; C-003
- **Would settle it:** a two-band analysis of ρxx, ρyx and Syx (or measured Peltier coefficient αxy) showing which carriers carry the 30–80 K Nernst signal.

### D-04: m* ≈ 60 m0 from γ/γ0, agreeing with [26]

**Claim (verbatim).** "Using the carrier density n = 1.3×1020 cm−3 measured at 2 K, we obtain γ0 ≈ 1.5 mJ mol−1 K−2 and m∗ ≈ 60m0 , in good agreement with the previous report [26]." (p5)

**Internal evidence.** Recomputed: kF = (3π²n)^(1/3) = 1.57×10⁹ m⁻¹; N(EF) = m0kF/(π²ħ²); γ0 = (π²/3)kB²N(EF)V NA = 1.51 mJ/mol K²; γ/γ0 = 90/1.51 = 59.8. The arithmetic is right. The method assigns all of γ (which in a flat-band system is mostly flat-band density of states) to the single electron band seen by the Hall effect, and m* scales as γ/n^(1/3), so the factor-of-ten uncertainty in n between crystals carries into m* (P-22, P-31).

**Literature.** [26] also gives m*/m0 = 60 [C-001], but from γ = 75 mJ/mol K² and a carrier density of ~10¹⁹ cm⁻³, both different from this paper's γ = 90 and n = 1.3×10²⁰. The equal m* values therefore do not reflect agreement of the measured inputs.

**Alternatives.** If the Hall carriers are a light dispersive band while γ is dominated by flat-band states, the mass relevant to µ/EF for those carriers can be much smaller than 60 m0, and EF much larger.

**Standard practice.** P-13, P-47: an independent mass (quantum oscillations, optical spectral weight, ARPES band velocity) would test the one-band assignment; none is used.

**Strongest reading.** Under a single parabolic band carrying all of γ, the thermodynamic mass is ~60 m0 for this crystal; the agreement with [26] is numerical only.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p5, Fig. 1(e), Fig. 2(b); C-001
- **Would settle it:** an independent determination of the effective mass of the Hall carriers, e.g. ARPES band velocity of the dispersive pocket or quantum oscillations.

### D-05: EF ~ 18 K and ~36 K

**Check.** Recomputed EF = ħ²(3π²n)^(2/3)/(2m*): with m* = 60 m0, 18.1 K at n = 1.3×10²⁰ and 35.0 K at n = 3.5×10²⁰ cm⁻³ (20 K, read from Fig. 1e). Agrees, given m* (D-04). The implication that T/TF ≈ 0.55 at 20 K is taken up at D-06.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: Semiclassical Syx^sc reproduces order of magnitude and broad enhancement

**Claim (verbatim).** "As shown in Fig. 3(b), Syx sc reproduces the order of magnitude and the overall broad low-temperature enhancement of the measured Nernst signal." (p6)

**Internal evidence.** Fig. 3(b): Syx^sc is 1.5 (2 K), ~4.6 (10 K), ~7 (20 K), 7.8 (30 K, its peak), 4.8 (70 K), 2.3 µV/K (100 K); measured 0.8, ~3.0, 4.4, ~3.6, 0.25, ~0. Agreement is within a factor of ~2 below 20 K and degrades to a factor ~20 at 70 K, with Syx^sc remaining large where the data vanish. The paper says this itself. The comparison uses Eq. (4), a T ≪ TF result, at T/TF ~ 0.5 (D-05), and uses m* from D-04.

**Literature.** [30] gives Eq. (4) for the zero-temperature regime and treats agreement as order-of-magnitude [C-005].

**Alternatives.** Order-of-magnitude agreement over a factor-of-two band is a weak test when the input m* is itself uncertain by a large factor (D-04).

**Standard practice.** P-48: the regime of Eq. (4) is not met at 20 K; P-22: no propagation of the m* uncertainty.

**Strongest reading.** Below ~20 K the semiclassical estimate with m* = 60 m0 matches the measured Nernst signal within a factor of about two; it does not reproduce the temperature dependence above 20 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 3(b); C-005
- **Would settle it:** the same estimate with an independently determined mass and EF for the Hall carriers.

### D-07: Electronic quasiparticle contribution with small EF and high mobility

**Claim (verbatim).** "the order of magnitude agreement between the estimated Syx sc and the measured Syx supports a substantial electronic quasiparticle contribution to the Nernst enhancement, associated with the small renormalized EF and enhanced mobility of the correlated state." (p6)

**Internal evidence.** Rests on D-06 and the Fig. 3(c) point (D-08). Both use m* from D-04 and the single-band µ. The agreement is within a factor of ~2 at 2–20 K only.

**Literature.** [30] shows Eq. (4) holds to an order of magnitude over six decades of µ/EF in the T → 0 regime, so agreement is expected for most metals whatever their correlations; it shows the signal size is ordinary for a metal with this µ/EF, not that the EF is renormalized by hybridization [C-005].

**Alternatives.** The same size would follow from a light dispersive band with a small bare EF (low n) and moderate mobility, without mass renormalization: with the bare mass, EF ≈ 1100 K at 2 K, so µ/EF is 60 times smaller and the estimate falls well short. The paper's choice of m* = 60 m0 is what makes the agreement; this is evidence for a heavy mass only if the one-band assignment of γ holds (D-04). Phonon drag at 20 K is acknowledged as possible.

**Standard practice.** P-27, P-48.

**Strongest reading.** If the Hall carriers carry the full thermodynamic mass, a semiclassical electronic contribution of the measured size at T ≲ 20 K is expected; the paper shows consistency, not that the Nernst enhancement comes from renormalized quasiparticles.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 3(b,c), p5–6; C-005
- **Would settle it:** an independent mass for the Hall carriers (as for D-04), together with the low-temperature slope S/T, which gives EF through Behnia's S/T relation without the one-band γ assignment.

### D-08: Fig. 3(c) star at 20 K, 9 T

**Check.** Recomputed: ν/T = (4.4/9)/20 = 0.024 µV K⁻² T⁻¹; µ/EF = 0.005 T⁻¹/36 K = 1.4×10⁻⁴; 283 µ/EF = 0.039. The star (x ~ 1–2×10⁻⁴, y ~ 2×10⁻²) is placed correctly and lies a factor ~1.6 below the line, within the scatter of the other materials.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-09: Universal scaling 30–80 K with T* = 80 K

**Claim (verbatim).** "the Nernst coefficient of CsCr6 Sb6 between 30 and 80 K can also be well reproduced by the universal scaling curve with T ∗ = 80 K, ν ∗ = −1.22 × 10−3 µV K−1 T−1 and ν0 = 0.43 µV K−1 T−1 ." (p6)

**Internal evidence.** Recomputed (ν − ν*)/ν0 from Fig. 3(b) values against Eq. (5): 30 K 0.93 vs 0.98; 40 K 0.68 vs 0.60; 50 K 0.35 vs 0.34; 60 K 0.24 vs 0.16; 70 K 0.07 vs 0.05. Agreement is within ~0.08 in normalized units, matching the stars in Fig. 3(d). Three parameters are fitted to about ten points of a monotonic decay that vanishes near 80 K; ν* is effectively zero and T* sits at the signal onset, so the fit is essentially one shape parameter plus normalization. No uncertainties on T* or ν0, no residuals, no comparison with other forms (P-40, P-42, P-43, P-45).

**Literature.** [56] reports the scaling "from T* down to the peak temperature" in f-electron heavy fermions, with T* fitted [C-004]. The 30–80 K window is within that range.

**Alternatives.** Any signal that rises smoothly below an onset temperature would be fitted comparably; the test has low discriminating power, and the paper does not overstate it ("can also be well reproduced").

**Standard practice.** P-49: T* fitted rather than fixed independently, as in [56]; acceptable for the descriptive claim.

**Strongest reading.** As written: the 30–80 K data are described by Eq. (5) with T* = 80 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b,d), Eq. (5); C-004

### D-10: T* ≈ 80 K ties the Nernst signal to the correlated quasiparticle state

**Claim (verbatim).** "Importantly, T ∗ ≈ 80 K is close to the incoherence-to-coherence crossover of the flat-band resonance directly observed by ARPES experiments [29]. This suggests that the enhanced Nernst signal in the intermediate-temperature range of 30–80 K is closely tied to the emergence of the correlated quasiparticle state." (p6)

**Internal evidence.** T* is the fitted onset of the signal (D-09), so its closeness to TF restates D-01. The functional form adds little because of its low discriminating power (D-09).

**Literature.** [29] places the crossover at ~72 K [C-002]; [28] places the short-range magnetic onset at ~80 K [C-003], which matches T* = 80 K at least as well. [56] itself found fitted T* differing by a factor ~2 from independent coherence scales in two of seven compounds and does not exclude other mechanisms [C-004].

**Alternatives.** As D-03: magnetic order, multiband transport. Not excluded.

**Standard practice.** P-49, P-9.

**Strongest reading.** The Nernst signal at 30–80 K sets in at the temperature where both flat-band coherence and short-range AFM appear, and its shape matches a heavy-fermion scaling form; a tie to the correlated state (in the paper's broad sense) is plausible, but a specific tie to hybridization-driven quasiparticles is not separated from the magnetic onset.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d), p6; C-002; C-003; C-004
- **Would settle it:** an independent T* (e.g. Knight-shift anomaly, as the paper proposes) compared with the magnetic onset, or a tuning parameter that separates the two.

### D-11: Asymmetric DOS and Fano lineshape

**Claim (verbatim).** "it is likely related to an asymmetric heavy-quasiparticle DOS associated with hybridization [56]. Indeed, an asymmetric Fano line shape in CsCr6 Sb6 has been revealed by STS measurements [27]." (p6)

**Internal evidence.** None from this paper; the statement is a proposed explanation.

**Literature.** [56] proposes, tentatively, that the scaling reflects an asymmetric quasiparticle DOS [C-004]. [27] could not be read [C-008].

**Alternatives.** The paper itself says the microscopic origin "remains unclear".

**Standard practice.** A test would relate the sign and size of ν to the measured asymmetry (e.g. S/ν relation as in [55]).

**Strongest reading.** A possible explanation offered from theory and from a CsCr6Sb6 STS result not verified here.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p6; C-004; C-008
- **Would settle it:** a quantitative link between the STS asymmetry parameter of [27] and the measured ν, or energy-resolved data on the same crystals.

## Group D summary

- Verdicts: 4 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04, D-07, D-09, D-10
- Registry changes made in this phase: none
