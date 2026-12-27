# Group B: Resistivity and its temperature dependence

Claims B-01 to B-09. Verbatim texts are in `02_claims_registry.md`.

### B-01: No low-temperature resistivity upturn

**Check.** In Fig. 3(a) the pO2 = 3e-4 torr film has rho of about 3.3e-3 ohm cm at 2 K and about 2.6e-3 ohm cm at 4 to 8 K: resistivity rises on cooling below about 5 K. In Fig. 3(c), several of the series (for example the 22.3 nm and 32.5 nm films) show rho at 2 K at or above rho at 4 K. The curves have only about 20 points below 300 K, and few below 10 K. The effect is small for the optimum films, but 'complete absence ... across all' is not what the figure shows.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Fig. 3(c)
- **Would settle it:** Densely sampled rho(T) below 10 K for each film.

### B-02: Orders of magnitude of resistivity versus pO2

**Check.** Fig. 3(a): rho(2 K) falls from about 3e-3 to 7e-8 ohm cm (4.6 orders); rho(300 K) falls from about 6e-2 to 2.5e-4 (2.4 orders). The caption says four orders, the text five; neither matches both temperatures, and the compared pressures are 3e-4 and 3e-5 torr, not 1e-4 and 1e-5 as the caption says.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3(a) and caption

### B-03: RRR values and RRR as a defect metric

**Claim (verbatim).** "The residual resistivity ratio (RRR = ρ300 K /ρ2 K ), which serves as a metric for crystalline defect concentration, increases by two orders of magnitude—from 31 to 3897—as pO2 is lowered." (Sec. III.B, p.4; Fig. 3(a,b,d))

**Internal evidence.** The numbers are shown (31 to 3897 is 125-fold). The same section later concludes that 'electrical transport cannot be fully accounted for by intrinsic conduction through the bulk STA layer alone' (see B-05). A parallel channel with low resistance at 2 K but not at 300 K inflates RRR without any change in the film's defect concentration. The film with RRR 3897 is not identified by thickness; Fig. 3(d) places RRR 3897 at 8.3 nm, while the other five thicknesses have 1.2e3 to 3.3e3.

**Literature.** [28] (C-002, full text): STA grown under identical conditions on insulating GdScO3 shows an RRR 'similar to that of SrVO3' (of order a few), and the authors conclude 'the single-slab-interpretation is not valid'; the RRR of about 10,000 on SrTiO3 reflects the entire STA/STO system.

**Alternatives.** Parallel conduction in doped STO or at the interface raises RRR independently of STA quality.

**Standard practice.** Quote RRR as a film-quality metric only for a single conducting channel, or compare with the same film on an insulating substrate (P-6, P-29). (checklist: P-6, P-8, P-18)

**Strongest reading.** RRR rises from 31 to 3897 as pO2 is lowered, but it is a property of the whole film plus substrate system; it is not a measure of the defect concentration of the STA film.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a), 3(d); Sec. III.B parallel-channel conclusion; C-002
- **Would settle it:** RRR of the same STA film on an insulating substrate.

### B-04: Thickness dependence of resistivity and RRR

**Check.** Fig. 3(d): rho(300 K) falls from 3.7e-4 (56.8 nm) to 1.05e-4 ohm cm (11.4 nm) but is 2.65e-4 at 8.3 nm, so it does not fall all the way down to 8.3 nm; RRR is non-monotonic as stated (about 2.5, 1.8, 2.4, 1.2, 3.2, 3.9 e3 from 56.8 to 8.3 nm). Table S1 rho0 falls from 0.138 to 0.035 uohm cm for 56.8 to 11.4 nm and rises to 0.068 at 8.3 nm. One film per thickness, and no uncertainty.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(d); Table S1

### B-05: Parallel conduction channels

**Claim (verbatim).** "This anomaly strongly suggests that electrical transport cannot be fully accounted for by intrinsic conduction through the bulk STA layer alone. Instead, parallel conduction channels—specifically the STO/STA interfacial 2DEG and an oxygen-deficient bulk STO substrate—must be taken into account." (Sec. III.B, p.5)

**Internal evidence.** The 'anomaly' (resistivity does not rise as thickness falls) is a non-monotonic trend over six single films (B-04) and is not a strong discriminator by itself. No control isolates the substrate: there is no STA film on an insulating substrate, no bare STO annealed at 750 C and 3e-5 torr, and no high-pO2 film on STO. Conduction outside the STA film is nonetheless plausible, and [28] supports it.

**Literature.** [28] (C-002, full text) models the STA/STO sample as G_total = G_STO + G_2DEG + G_STA, shows that the same STA on GdScO3 behaves differently (high rho, low RRR), and concludes the STO side contributes. [30] (C-001) used an insulating LSAT substrate 'to exclude interface conduction' and notes that oxide semiconductor near the interface 'could contribute to conduction'. So extra channels are supported by the literature; their separation into an interfacial 2DEG and a doped bulk substrate is not shown here.

**Alternatives.** Only the oxygen-deficient STO (surface layer reduced during growth); only an accumulation layer; both.

**Standard practice.** A same-growth film on an insulating substrate and a treated bare substrate (P-6). (checklist: P-6, P-8, P-29)

**Strongest reading.** Conduction outside the STA film contributes at low temperature; whether it is an interfacial 2DEG, reduced STO, or both is not distinguished.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Sec. III.B; Fig. 3(d); C-002; C-001
- **Would settle it:** STA grown on an insulating substrate and a bare STO substrate taken through the same growth cycle, both measured by Hall and MR.

### B-06: 2 K resistivity near 1e-8 ohm cm

**Check.** Table S1 gives rho0 = 3.5e-8 ohm cm for 11.4 nm and 6.8e-8, 9.0e-8, 9.0e-8, 1.85e-7, 1.4e-7 ohm cm for the others, against room-temperature 1.05e-4 to 3.7e-4 ohm cm. So 'approximately 1e-8 ohm cm' and 'four orders of magnitude' hold for the 11.4 nm film; the other films are 6e-8 to 2e-7 (about three orders). The word 'nominal' is apt: the resistivity is t times the sheet resistance, and not all current flows in the STA film. [37] is the same work as [28], which reports 8e-9 ohm cm.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; Fig. 3(c)

### B-07: Fermi-liquid form of rho(T)

**Check.** Eq. (1) is rho0 + A T^2 + B T^3. The T^3 term is a phenomenological electron-phonon term, not Fermi-liquid; the fits in Fig. S7 span 2 to 250 K on linear axes, where a three-term polynomial can follow the curve without implying a Fermi-liquid ground state, and no fit-quality number is given. For the films where B T^3 exceeds A T^2 above about 18 K (B-09) the curve is not T^2 dominated over most of the fitted range.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1); Fig. S7; Table S1

### B-08: Fit parameters stated in the text

**Check.** Table S1 lists rho0 = 0.035 to 0.185 uohm cm (mean 0.101, matching the text value), A = 0.71e-4 to 2.11e-4 uohm cm K^-2 (mean 1.2e-4) and B = 0.11e-6 to 7.7e-6 uohm cm K^-3 (mean 2.9e-6). The text values A = 5.54e-6 and B = 5.54e-8 do not appear in Table S1 and are 20 and 50 times smaller than the means; A and B in the text are also identical in their digits (5.54). Consistency with [41] was not assessed (not opened), only the internal mismatch.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B versus Table S1
- **Would settle it:** State which values are right and which sample they belong to.

### B-09: Electron-electron scattering dominates

**Claim (verbatim).** "Because the electron-phonon coefficient B is found to be orders of magnitude smaller than the electron-electron coefficient A, the resistivity follows a dominant T 2 dependence. This confirms that low-temperature transport is primarily governed by electron-electron interactions" (Sec. III.B, p.6; Eq. (1); Table S1)

**Internal evidence.** A (uohm cm K^-2) and B (uohm cm K^-3) have different units, so 'orders of magnitude smaller' has no meaning without a temperature. From Table S1, A T^2 = B T^3 at T = A/B = 17.7, 19.1 and 17.0 K for the 11.4, 22.3 and 32.5 nm films, so B T^3 exceeds A T^2 above about 18 K for those three (B T^3 is 0.06 to 0.12 against A T^2 0.04 to 0.08 uohm cm at 25 K). For the other three films the crossover is above 780 K. So B is not generally 'orders of magnitude' below A in effect.

**Literature.** [42] (C-003, full text): in SrTaO3, SrNbO3, SrVO3 and related oxides, 'electron-phonon scattering results in quadratic-scaling resistivity due to the shape of the Fermi surface and the thermal activation of optical phonons'; and electron-electron scattering is 'highly unlikely to determine transport in moderately correlated metals' at the elevated temperatures where T^2 is observed. The paper cites [42] as if it supported the opposite interpretation.

**Alternatives.** Electron-phonon scattering that gives T^2; a rho(T) curve of the parallel STA/STO system (not the STA film alone).

**Standard practice.** A T^2 coefficient does not discriminate scattering mechanisms by itself; the Kadowaki-Woods ratio or an independent probe is normally given. (checklist: P-30, P-8, P-16)

**Strongest reading.** rho(T) at low temperature is well described by rho0 + A T^2 (+ B T^3); which scattering gives the T^2 is not established.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-08
- **Basis:** paper: Table S1; C-003
- **Would settle it:** State the temperature range where each term dominates, and either show an e-e-specific signature or drop the attribution.

## Group B summary

- Verdicts: 0 Supported, 6 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 feeds B-05; B-08 feeds B-09; B-05 feeds E-09
- Registry changes made in this phase: none
