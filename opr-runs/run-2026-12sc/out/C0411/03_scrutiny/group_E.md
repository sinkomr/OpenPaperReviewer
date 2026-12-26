# Phase 3: Group E, Loss versus temperature and quasiparticle analysis

### E-01: TLS loss fit saturates too early

**Claim (verbatim).** "the resulting Qi fit increases and then begins to saturate within the temperature scale of hfr/kB, while the measured Qi continues to increase until ∼ 6 K." (Sec. IV, p. 5; Fig. 4(b))

**Internal evidence.** For T ≫ hf/2kB, Eq. 10 gives QTLS ≈ 2kBT/(hf FδTLS'): linear growth, no saturation. Anchored to 5.4×10³ at 0.085 K for resonator 1C it would give about 4×10⁴ at 1 K. The dashed curve is instead reproduced to rms 0.4 (in Qi) by 1/Qi = 1.335×10⁻⁴ + 6.47×10⁻⁵ tanh(hf/2kBT), f = 4.93 GHz.

**Literature.** Constant plus TLS loss is the usual decomposition [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Write the fitted function, including the background term (P-15).

**Strongest reading.** TLS loss plus a constant loss cannot follow the rise from 1 to 6 K, because the tanh term is nearly exhausted there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 10, Fig. 4(b)
- **Would settle it:** State the fitted expression and the background value.
- **Summary:** The plotted TLS curve includes a constant loss that is not in Eq. 10; Eq. 10 alone rises linearly with T instead of saturating.

### E-02: Approximately logarithmic loss

**Claim (verbatim).** "the low-temperature loss follows an approximately logarithmic temperature dependence" (Abstract; Sec. IV; Table A1)

**Internal evidence.** Reviewer refits of all ten Fig. 2(c) curves below 5 K (vector data): relative rms of Qi = A + B ln T is 0.4 to 0.9 % (chip 1) and 2.5 to 3.3 % (chip 2); of 1/Qi = a − b ln T it is 0.8 to 2.0 % and 1.0 to 3.3 %. Fitted A, B are close to Table A1.

**Literature.** Not needed.

**Alternatives.** A weak power law would also describe under two decades; 'approximately' covers this.

**Standard practice.** The functional form that is logarithmic (Qi or 1/Qi) differs between chips and should be stated.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c), Fig. 4(b), Table A1
- **Summary:** All ten resonators follow a logarithm in Qi or in 1/Qi to within a few per cent below 5 K.

### E-03: Fig. 4(b) shows fits to Eqs. 10 and 11

**Claim (verbatim).** "Temperature dependence of Qi of a representative resonator at low temperature fitted to Eq. 10 and 11." (Fig. 4(b) caption)

**Internal evidence.** The solid curve is reproduced exactly (rms < 0.1 in Qi) by 1/Qi = 1.451×10⁻⁴ − 1.506×10⁻⁵ ln T, and not by A + B ln T (rms 119). It is curved on the log-T axis, where Eq. 11 is a straight line. With Table A1 values for 1C, Eq. 11 gives 5.13×10³ at 0.06 K and 8.0×10³ at 5 K; the plotted curve gives 5.34×10³ and 8.28×10³. The data themselves match Eq. 11 with those values (rms 34).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Plot the equation that the table reports.

**Strongest reading.** Eq. 11 with the tabulated A and B describes the 1C data; the plotted curve is a different function.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), Eqs. 10, 11, Table A1
- **Would settle it:** Replot Fig. 4(b) with Eq. 11, or state the loss-logarithm form.
- **Summary:** The solid curve is a logarithmic fit of 1/Qi, not Eq. 11, and the dashed curve has a constant term absent from Eq. 10.

### E-04: σ1 values and trend

**Claim (verbatim).** "σ1 falls in the range of 106 S/m and increases with temperature, consistent with previous observations [18, 27, 36]." (Sec. IV, p. 4; Fig. 4(a))

**Internal evidence.** Fig. 4(a): 0.65 to 3.9×10⁶ S/m, rising with T. For 1C the total loss at the Qi maximum (1.26×10⁻⁴) is already two thirds of that at 0.086 K (1.84×10⁻⁴), so part of 1/Qi just above the maximum comes from the low-temperature channel. σ1 also scales with 1/(αλ²), inheriting A-03.

**Literature.** Hosseini et al. find σ1 rising with T below a broad peak in crystals [C-004]; no quantitative comparison is made.

**Alternatives.** Residual loss from another source would bias σ1 high, most at the low end.

**Standard practice.** Subtract or model the residual loss; give uncertainties.

**Strongest reading.** An effective σ1 of order 10⁶ S/m that rises with temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(c), 4(a)
- **Would settle it:** σ1 with the extrapolated low-temperature channel subtracted.
- **Summary:** Order of magnitude holds as an effective value, but all loss is assigned to quasiparticles although a non-thermal channel is evidently present.

### E-05: Scattering time of about 1 ps

**Claim (verbatim).** "previous studies have reported τ in the range of 1 ps for YBCO [18, 36]. This results in ωτ ≪ 1" (Sec. IV, p. 5)

**Internal evidence.** ω = 2π × 5 GHz gives ωτ = 0.03 for 1 ps and 0.6 for 20 ps.

**Literature.** Hosseini et al.: width about 8 GHz, nearly independent of T up to 20 K, τ ≈ 2×10⁻¹¹ s [C-004]. Bonn et al. 1993 could be read only as an abstract [C-012].

**Alternatives.** Films scatter much faster than such crystals, so ps values may well apply to these films; the cited source does not show it.

**Standard practice.** Cite a film measurement.

**Strongest reading.** ωτ below 1, so σ1 still increases with τ; 'much less than 1' is not established by [18] at low T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** A film value of τ with its source.
- **Summary:** Hosseini et al. report about 20 ps below 20 K in pure crystals, giving ωτ near 0.6 at 5 GHz.

### E-06: Kondo seen in cuprates with heavy impurities

**Check.** Sekitani et al. study log-T upturns in underdoped Ce-doped films [C-014]; Rullier-Albenque et al. use electron irradiation to create defects [C-016, C-017]. 'Kondo-like behaviour in disordered cuprates' would match them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-014; C-016; C-017
- **Summary:** The cited works concern electron-irradiation defects and underdoped electron-doped films, not heavy impurities.

### E-07: Kondo scattering unlikely

**Claim (verbatim).** "We therefore conclude that Kondo scattering is likely not responsible for the observed logarithmic trend." (Sec. IV, p. 5)

**Internal evidence.** σ1 ∝ τ/(1+ω²τ²); for ωτ < 1, Qqp ∝ 1/τ. Kondo 1/τ ∝ −ln T then makes Q fall as T rises, opposite to the data.

**Literature.** Holds also with the longer τ of E-05 as long as ωτ < 1.

**Alternatives.** Kondo effects on the density of states in a d-wave gap are outside this Drude argument.

**Standard practice.** Adequate for a hedged statement.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 7, 8
- **Summary:** With ωτ below 1, Q scales as 1/τ, so a Kondo rise of scattering on cooling gives the opposite sign.

### E-08: Not captured by d-wave quasiparticle models

**Claim (verbatim).** "is not captured by existing models of either TLS loss or quasiparticle dissipation in d-wave superconductors." (Sec. I, p. 1)

**Internal evidence.** Sec. IV says quasiparticle loss 'may also dominate' at low T and argues only that λab and nqp should be nearly constant and that one mechanism (Kondo) has the wrong sign. The TLS half of the sentence is covered by E-01.

**Literature.** Hirschfeld, Putikka and Scalapino calculate d-wave microwave conductivity with impurity and spin-fluctuation scattering, and note it does not simply follow the linear-T quasiparticle number (abstract read) [C-018]; the paper does not compare its low-T data with such a calculation.

**Alternatives.** A temperature-dependent impurity scattering rate or residual conductivity in a d-wave film could give the observed trend; nothing excludes this.

**Standard practice.** Compute σ1(T) for a disordered d-wave model, or state that none was tested (P-8).

**Strongest reading.** The paper identifies no quasiparticle mechanism. Sec. IV itself says quasiparticle loss may dominate, and the abstract and Sec. VI call the origin unresolved, so only the Sec. I sentence overreaches.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** A dirty d-wave σ1(T) calculation compared with Fig. 2(c) below 6 K.
- **Summary:** No d-wave quasiparticle loss model is calculated or fitted to the low-temperature data.

### E-09: Loss tied to the paramagnetic degrees of freedom

**Check.** Both features occur below about 6 K; no correlation across resonators or other test is shown. The paper words it as speculation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V
- **Summary:** Only a shared temperature range is offered.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
