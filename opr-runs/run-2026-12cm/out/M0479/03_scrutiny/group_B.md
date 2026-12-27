# Phase 3: Group B, NIR relaxation

### B-01: Two-component fit

**Check.** Fig. 2(c) shows the decomposition of the 1700 nm trace into a fast and a slow component that reproduce the data. Fit uncertainties and residuals are not given (P-9, P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Summary:** The trace is visibly non-single-exponential and the two-component fit follows it.

### B-02: Photogalvanic term small

**Check.** The right panel of Fig. 2(b) shows no strong diagonal oscillation at zero pump delay, unlike the Si study [C-001]. The residual is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Summary:** No prominent diagonal feature is visible.

### B-03: Times rise toward the edge

**Check.** Fig. 2(d): slow 10.3, 6.4, 4.2, 4.4, 4.1 ps and fast 1.5, 1.17, 0.54, 0.46, 0.46 ps with rising excess energy. The rise is in the two lowest points; above 0.05 eV both are flat. No error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)
- **Summary:** The plotted times rise toward low photon energy.

### B-04: Band-edge times of 1.4 and 10 ps

**Check.** Both values match the lowest-energy points of Fig. 2(d) (read 1.5 and 10.3 ps). Each is a single fit at one wavelength (1850 nm, the weakest absorption), over a window shown to 12 ps, with no uncertainty. As fitted numbers they stand; their meaning is judged in B-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)
- **Summary:** The quoted numbers match the plotted fit results, which have no stated uncertainty.

### B-05: Fast component matches the hole scattering time

**Claim (verbatim).** "The fast relaxation times in Fig. 2(d) align with 𝜏ℎ (ε), corresponding to the relaxation of anisotropic conductivity arising from the asymmetric hole distribution." (p. 4–5, Fig. 2(d,e))

**Internal evidence.** Reading Fig. 2(d,e): fast/τh is about 1.5/0.72, 1.17/0.54, 0.54/0.27, 0.46/0.20, 0.46/0.17, that is 2.1, 2.2, 2.0, 2.3, 2.7. The trend and the order of magnitude agree; the values differ by a factor of 2 or more.

**Literature.** Eqs. (2)–(4) rest on [37] [C-011]; parameters are in the missing SM.

**Alternatives.** Carrier-envelope effects of the fit, a velocity-relaxation factor differing from the total scattering time, or a different effective mass could account for the factor.

**Standard practice.** A comparison said to "align" should state the factor and its uncertainty (P-3, P-12).

**Strongest reading.** The fast times follow the energy trend of τh and are within a factor of about 3 of it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d,e)
- **Would settle it:** Fit uncertainties and the calculated curve overlaid on the data.
- **Summary:** Fast times follow the calculated trend but are two to three times longer.

### B-06: Longer slow times explained by thermalization

**Claim (verbatim).** "slow relaxation times saturate whereas 𝜏𝑒 (ε) continues to decrease. This is reasonable because the photoexcited hot carriers would immediately start to thermalize within each valley" (p. 5, Fig. 2(d,e))

**Internal evidence.** The argument is that carriers cool before scattering, so the relevant energy is lower than the excess energy. But the paper's own curve (Fig. 2e) has its maximum at ε = 0, τe ≈ 5.3 ps. Lowering the energy can never give more than that, while the measured slow times are 10.3 and 6.4 ps at the two lowest photon energies. With four equivalent valleys the polarization decays at 4w when each valley scatters out at 3w, so the valley lifetime is 3/4 of the out-scattering time (at most about 4 ps), if Eq. (1) is the total out-scattering rate. Thermal carriers at 300 K have mean energy 39 meV: averaging 1/τe from Fig. 2(e) over a Maxwell–Boltzmann distribution gives τe ≈ 1.8 ps and a valley lifetime ≈ 1.4 ps (curve read by eye, about ±20 %).

**Literature.** Eq. (1) is the standard deformation-potential form of [37] [C-011]; its parameter values are in the missing SM.

**Alternatives.** Smaller true deformation potentials than the literature set; a slow component that is not the electron valley population; a fit artefact at low signal. None is tested.

**Standard practice.** Calculated rates should be averaged over the carrier distribution and compared quantitatively (P-3, P-15).

**Strongest reading.** At high photon energy, cooling can explain part of why measured times exceed τe(ε). It cannot explain 6–10 ps. Those two values occur at excess energies of 11 and 29 meV, below the 39 meV thermal mean, so thermalization would raise the carrier energy there, not lower it.

**Authors' possible reply.** The sentence mainly addresses saturation at large excess energy (4.1–4.4 ps, within 5.3 ps), and literature parameters are uncertain; the paper's Monte Carlo gives 2.5–3.6 ps, longer than the 1.4 ps estimate here, which is therefore uncertain by about a factor of two. Neither changes that the plotted curve stays below the 6.4 and 10.3 ps points.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), Fig. 2(e), Eq. (1)
- **Would settle it:** Publish the parameters and a thermally averaged valley-decay curve beside the data; a disagreement would then show.
- **Summary:** The calculated time never exceeds about 5.3 ps, so cooling cannot produce the measured 6 and 10 ps.

### B-07: Electron and hole contributions separated

**Claim (verbatim).** "these distinct relaxation timescales allow us to distinguish the electron and hole contributions to the anisotropic conductivity" (p. 5)

**Internal evidence.** The separation rests on two time scales and their resemblance to calculated curves. Both comparisons are off by factors of 2 to 5 (B-05, B-06), and both components have nearly the same energy dependence, so time scale alone does not identify the carrier.

**Literature.** In the authors' Si study the two were separated by rotating the crystal so that the electron valley polarization is forbidden (Configuration 2) [C-001].

**Authors' possible reply.** Theory predicts a shorter hole time, the MIR data and Monte Carlo show a few-ps electron signal, and the Si study found holes faster than electrons [C-001]. This makes the assignment likely but does not replace the Ge control.

**Alternatives.** Slow component from hole alignment, trapping or thermal relaxation; fast component partly electronic (Γ–L transfer, cooling). The slow signal in the MIR data and the Monte Carlo decay times favour an electron origin for a few-ps component.

**Standard practice.** The Ge analogue of the Si control (pump ∥ [100]/[010], where all four L valleys are equivalent, with the probe at 45°) should remove the slow component (P-5, P-12). The main text shows none.

**Strongest reading.** A slow, few-ps component plausibly from electron valley polarization and a faster one plausibly from holes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)–(e); C-001
- **Would settle it:** Pump along [100] and [010] with the probe at 45°: only hole anisotropy should remain.
- **Summary:** The assignment is plausible but rests on time-scale resemblance, with no geometry that switches the electron signal off.

### B-08: Valley relaxation time reaching 10 ps

**Claim (verbatim).** "we reveal a valley relaxation time reaching 10 ps near the band edge of Ge(001) at room temperature" (Abstract; p. 5; conclusion p. 7)

**Internal evidence.** The 10 ps is one point, the slow fit at 1850 nm (Fig. 2d). The other four points are 4.1–6.4 ps. In the MIR experiment, where electrons had relaxed for about 100 ps before being driven, the slow time is 3.6–4.0 ps at all fluences from 7 to 53 µJ/cm2 (Fig. 3f), and the paper's Monte Carlo gives 2.5–3.6 ps. The paper's own rates give less still (B-06).

**Authors' possible reply.** The MIR-driven electrons are heated and correspond to 50–100 meV photoexcited ones (p. 7), so 4 ps need not contradict 10 ps at the band edge. That equivalence rests only on equal decay times (D-10), and the time does not change over an eightfold drive fluence.

**Literature.** Gindl et al. [26] apply the same 100 ps waiting step so that carriers are at lattice temperature before driving [C-002].

**Alternatives.** At 300 K carriers reach the lattice temperature quickly compared with 10 ps, so a lifetime that depends on photon energy at these delays needs explanation. Ordinary candidates: fit instability on a weak signal over a short window, a long-lived non-valley offset, or excitonic/hole contributions near the edge.

**Standard practice.** An exceptional point needs repeat measurements, an error bar and the window dependence (P-11, P-15).

**Strongest reading.** A valley (slow-component) relaxation time of several ps at room temperature, about 4 ps in the mid-infrared experiment. 10 ps is a single fitted value near the edge.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. 3(f), Fig. 2(e)
- **Would settle it:** Repeat the 1850 nm delay scan to several tens of ps, with uncertainties and alternative fit windows.
- **Summary:** Only one unreplicated fit gives 10 ps; the paper's own mid-infrared data, on pre-relaxed carriers, decay in about 4 ps.

### B-09: Agreement with low-temperature extrapolation

**Claim (verbatim).** "which is consistent with an extrapolation of previous low-temperature acoustoelectric experiments below 100 K to room temperature [30]" (p. 5)

**Internal evidence.** No extrapolation is shown.

**Literature.** Abstract of [30]: phonon scattering via a 6.6 THz LA phonon [C-007]. A review estimate, assuming 100 ps at 100 K and a rate proportional to the phonon occupation times a slowly varying density-of-states factor, gives roughly 5–10 ps at 300 K.

**Alternatives.** The result depends on which temperature the 100 ps refers to and on impurity scattering in the doped samples.

**Standard practice.** Show the extrapolation (P-7).

**Strongest reading.** An extrapolation can give several ps, but it cannot be checked from the paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-007
- **Would settle it:** The extrapolation law, reference temperature and value.
- **Summary:** The extrapolation is not shown and the source full text was not opened.

### B-10: Order of magnitude longer than Si

**Claim (verbatim).** "the valley polarization lifetime in Ge is an order of magnitude longer than that of Si [24], which can be attributed to its smaller density-of-states mass and higher mass density" (p. 5)

**Internal evidence.** 10 ps against the Si bound of more than 1.5 ps. With the 4 ps of the mid-infrared data (B-08) the ratio is below about 3 against that bound.

**Literature.** [24] gives a lower bound, not a value [C-001]; [26] reports 730 fs for Si at room temperature [C-002]. The mass and density argument is in the missing SM.

**Alternatives.** Different phonon energies and deformation potentials also set the ratio.

**Standard practice.** Compare values measured the same way, with uncertainties (P-8).

**Strongest reading.** Ge valley times are longer than Si values in these two studies; the factor is uncertain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002; paper: Fig. 3(f)
- **Would settle it:** Si and Ge measured under matched conditions with error bars.
- **Summary:** The factor depends on using the single 10 ps point against a Si lower bound.

### B-11: Neglect of carrier and impurity scattering

**Check.** No rate estimate, doping level or resistivity is given for either statement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix A
- **Would settle it:** Sample resistivity and estimated electron–hole and impurity rates.
- **Summary:** Stated without numbers for doping or the neglected rates.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04, B-08
- Registry changes made in this phase: splits or merges, or none: none
