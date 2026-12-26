# Group D: Scattering analysis and interpretation

### D-01: Scattering loss from deformation

**Claim (verbatim).** "The resultant loss in scattering below Ts, … can be largely attributed to the Fermi surface deformation." (Abstract; Fig. 5(b); §3.4)

**Internal evidence.** I recomputed Fig. 5(b) from Fig. 7, Fig. 5(a) and m* = 6 mₑ: agreement is within 1 % (for example x = 0 at 100 K, 3.98 against 3.99 ps⁻¹). Since τ⁻¹ = ne²ρ/m*, ln τ⁻¹ changes split exactly into n and ρ parts. From Ts + 6 K to 20 K the n share is 41, 51 and 42 % (x = 0, 0.127, 0.152); from Ts + 6 K to Ts/2 it is 55, 60 and 37 % (for x = 0.152, Ts/2 = 15.5 K is below the 20 K limit the paper sets for τ⁻¹, so that figure carries little weight).

**Literature.** [15] offers the reverse reading: anisotropic scattering with no change of volume [C-002]. [35] finds Drude weight and scattering rate both at work in the anisotropy [C-008].

**Alternatives.** Ordinary freezing-out of scattering with T (the ρ part); anisotropic or multiband scattering, for which one isotropic Drude rate is not meaningful. The paper states that the single-band model is insufficient.

**Standard practice.** An independent carrier or plasma-frequency measurement (P-7).

**Strongest reading.** Within this one-band model, carrier loss accounts for about half (roughly 40–60 %) of the fall in the computed τ⁻¹, the rest being the measured resistivity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, 7, Eq. 3; C-002
- **Would settle it:** Hall or optical measurements of n(T) across Ts on these crystals.
- **Summary:** Half of the drop is the resistivity itself, and the n part inherits the untested model of C-03.

### D-02: m* = 6 mₑ from quantum oscillations

**Claim (verbatim).** "the approximate band-averaged quasiparticle mass measured directly by quantum oscillation experiments on FeSe [18]" (§2.3, p. 9)

**Internal evidence.** m* sets the absolute scale of Fig. 5(b); it does not change relative drops.

**Literature.** [18] (arXiv:1611.07424) reports masses of ≈ 4(1) mₑ (outer hole orbits), ≈ 7(1) mₑ (outer electron), ≈ 6 mₑ for one further orbit and ≈ 1.7 mₑ for a small pocket, for x ≥ 0.04; it does not report a band-averaged FeSe value of 6 mₑ [C-005].

**Alternatives.** The authors may have averaged values from other work.

**Standard practice.** Give the orbits, weights and source (P-3).

**Strongest reading.** 6 mₑ is within the range of reported cyclotron masses; with 4 mₑ all τ⁻¹ values would be 1.5 times larger.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** The average, its inputs and its source.
- **Summary:** The cited source reports a spread of masses, not the stated average.

### D-03: Scattering-only analyses over-simplistic

**Claim (verbatim).** "The present results suggest that this assumption is over-simplistic in the nematic state, where substantial changes in carrier density arise directly from the evolving Fermi surface." (§3.3, p. 11)

**Internal evidence.** Rests on C-03 and D-01. Section 3.3 calls the volume evolution "experimentally constrained"; the constraint is δ(T) for the time dependence only, while the size of the change comes from the model.

**Literature.** [15] reported a drop in Hall-derived n below Ts in 2015 [C-002], so temperature-dependent n is already part of the discussion. [35] does not attribute the response to scattering alone: it reports an interplay of Drude weight and scattering rate, with scattering dominant in the dc anisotropy [C-008].

**Alternatives.** As for D-01.

**Standard practice.** A measured n(T) or a multiband transport fit that improves with the model n(T) (P-10, P-11).

**Strongest reading.** A temperature-dependent carrier density is a possibility transport models should test.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.3; C-002; C-008
- **Would settle it:** Apply the model n(T) to Hall and magnetoresistance data and show it fits better than constant n.
- **Summary:** The implication is stated more firmly than an unvalidated model allows.

### D-04: Length scale of local distortions

**Claim (verbatim).** "pair distribution function measurements have detected local (smaller than ∼40 nm) fluctuating orthorhombic structural distortions in FeSe that persist up to at least 300 K" (§3.4, p. 11)

**Internal evidence.** Used to argue that bulk XRD would miss fluctuations.

**Literature.** [39] (arXiv:1902.08732) reports a correlation length of about 4 nm [C-012]; [38] (arXiv:1904.06440) about 1 nm at 300 K, growing to several nm on cooling [C-013].

**Alternatives.** A transcription of 40 Å as 40 nm.

**Standard practice.** Quote the sources’ value (P-12).

**Strongest reading.** Local orthorhombic distortions of about 1–4 nm persist to at least 300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-012; C-013
- **Would settle it:** Correct the length to about 4 nm (40 Å).
- **Summary:** True as an upper bound but about ten times the reported length.

### D-05: Electron–phonon candidate

**Claim (verbatim).** "Above Ts, τtr−1 (T) is quasi-linear (prior to the onset of saturation near room temperature), making electron-phonon scattering a natural candidate for the dominant scattering mechanism." (§3.4, p. 11)

**Internal evidence.** τ⁻¹ is close to linear between Ts and 200 K. The stated saturation "near room temperature" is not shown: Fig. 5(b) and 7 end at 200 K.

**Literature.** [42] (arXiv:1401.3782) computes strong orbital-dependent electron–phonon coupling [C-015]; [41] (arXiv:2602.20756) reports fluctuation-enhanced coupling [C-014].

**Alternatives.** Spin or nematic fluctuations can also give T-linear rates.

**Standard practice.** A quantitative estimate of the coupling needed for the slope (P-7).

**Strongest reading.** Electron–phonon scattering is one candidate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b)
- **Would settle it:** A slope-based coupling estimate and data to 300 K.
- **Summary:** The candidate is fair; the room-temperature saturation it mentions is not shown.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
