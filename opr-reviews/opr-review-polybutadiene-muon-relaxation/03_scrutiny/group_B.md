# Group B: Analysis framework

### B-01: LKT fits imply a Lorentzian field distribution

**Claim (verbatim).** "the observed LF-μSR time spectra are well reproduced by the Lorentzian Kubo-Toyabe (LKT) function ... This means that the local nuclear dipolar field distribution n(H) follows a Lorentzian shape" (Sec. IV, p. 3)

**Internal evidence.** Fig. 2 shows ZF and LF (6, 10, 20 Oe) spectra of PBL-P at 160 K with fits that follow the data. No other sample or temperature, no residuals and no χ² are shown (P-15, P-37). The paper itself notes that a pure Lorentzian has undefined moments and gives no motional narrowing, and replaces it with Eq. (3), an exponential form whose rate is equated with a Gaussian width [24].

**Literature.** [24] not opened.

**Alternatives.** At 160 K the 3.3M sample is in the narrowing regime (Fig. 3b), where a dynamic Gaussian KT, a distribution of Gaussian widths, or a stretched exponential would also fit near-exponential spectra. No comparison is reported (P-38).

**Standard practice.** Compare LKT with Gaussian KT (or a Gaussian-broadened Gaussian) at the lowest temperature, where the lineshape is most informative, and report χ².

**Strongest reading.** At 160 K in PBL-P the LKT function fits the ZF/LF spectra well; that n(H) is Lorentzian is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** low-temperature ZF spectra of each sample fitted with Lorentzian and Gaussian KT, with χ² and residuals.

### B-02: LKT is a good approximation of G^EA

**Claim (verbatim).** "we find that the μSR spectra observed in PBL samples are well reproduced by Eqs. (12) and (13), indicating that GLz(t; Λeff, νeff) serves as a good approximation of GEAz(t; Λ, ν, Φ)." (Sec. IV, p. 4)

**Internal evidence.** The evidence is that Eq. (12) fits the data (Fig. 2). That a function fits the data does not show that it approximates a different function, G^EA, whose parameters are then inferred through Eqs. (5)–(8). No simulated G^EA spectra (Lorentzian, multi-mode, with an activation-energy distribution) fitted with LKT are shown, which is how [9] validated the approach.

**Literature.** [9] (C-002, full text) validates the effective-parameter mapping for the Gaussian KT function with one fluctuating mode (Q = 0.8 and 0.5) and recovers the simulated activation energy. [8] (not opened) provides G^EA by Monte Carlo. Neither, as read, covers the Lorentzian multi-mode case used here.

**Alternatives.** The good fits are equally consistent with LKT being an adequate phenomenological description without any particular mapping to (Λ, Φm, νm).

**Standard practice.** Benchmark the mapping on simulated spectra with known inputs for the case used (P-34, P-38), as [9] did for its case.

**Strongest reading.** The LF/TF spectra are well described by LKT with effective parameters Λeff and νeff; the mapping to the EA parameters is an extrapolation of [9] beyond its validated range.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: Fig. 2; Sec. IV; C-002
- **Would settle it:** simulated G^EA spectra for the Lorentzian multi-mode case, fitted with LKT and passed through Eqs. (5)–(11) to recover the input parameters.

### B-03: Multi-mode generalization, Eqs. (4)–(7)

**Claim (verbatim).** "Here, to account for the complex relaxation process of polymer glass, we generalize Eq. (1) as follows ... The corresponding relationship between two sets of parameters are then given by the following equations" (Sec. IV, p. 4)

**Internal evidence.** Eqs. (5) and (6) are written as sums over modes of the single-mode formulae of [9]. No derivation is given, and the additivity of the effective rates over modes, the treatment of the Lorentzian lineshape and the dimensionless argument of e^-νm in Eq. (5) are not explained (ν must be scaled by some rate for the expression to be dimensionless; [9] has the same form). Λpm is called phenomenological; how many modes to include is decided by the fits (P-34).

**Literature.** [9] (C-002) supports the single-mode Gaussian form only.

**Alternatives.** Not applicable.

**Standard practice.** Either a derivation or a simulation benchmark (see B-02); state the scaling in Eq. (5).

**Strongest reading.** Eqs. (5)–(6) are a plausible heuristic sum of [9]'s single-mode formulae.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (4)–(7); C-002
- **Would settle it:** a simulation benchmark of Eqs. (5)–(6) for two or more modes with a Lorentzian static distribution.

### B-04: ν0 fixed at 10^12 s^-1

**Check.** A stated fitting choice. [6] (C-001) reports E-process prefactors of 3.1(9) and 2.8(9) × 10^12 s^-1 for PB, so "close to that of the E process" holds. Its consequences for the JG energies are judged in E-09; no sensitivity test is reported (P-39).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: Mode near 0.118 eV is E; all higher modes are JG

**Claim (verbatim).** "we presumed that the process with the activation energy close to 0.118 eV (2.69 kcal/mol) corresponds to the E process known for cis-PB [3, 6], and that all modes exhibiting activation energies greater than this value originate from the JG process." (Sec. V, p. 5)

**Internal evidence.** Two separate presumptions. The first is a labelling anchored on a literature value. The second assigns every higher-energy mode to JG without a test: the α process, side-group (vinyl) motions and methyl rotation of chain ends (abundant in the 0.45k sample) are not considered. The word "presumed" is the paper's own.

**Literature.** [6] (C-001, full text) gives 2.84(15) and 2.55(15) kcal/mol for the two radical components; their mean is 2.695 kcal/mol = 0.117 eV, matching 0.118 eV. [3] (C-004, abstract only) concerns the JG process in PB and could not be checked for an E-process energy.

**Alternatives.** Higher-energy modes could be the α process near Tg (165–180 K, where the short-chain peaks sit), vinyl side-group motion (vinyl content 8–15 %, varying between samples) or end-group motion.

**Standard practice.** Compare the mode rates with the known JG and α relaxation maps of PB (P-9, P-30); test whether the peak temperatures follow Tg (α) or not.

**Strongest reading.** The 0.118 eV E-process value is supported by [6]; the JG label for every other mode is an assumption.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V, p. 5; C-001
- **Would settle it:** overlaying the fitted νm(T) on the dielectric or neutron α and JG relaxation maps of PB of matching microstructure.

### B-06: E_JG from Λeff equals the average Em (m ≥ 1) from νeff

**Claim (verbatim).** "Therefore, E JG, derived from Λeff(T) using Eqs. (8) and (9) can be regarded as the average value of Em with m ≥ 1 derived from νeff(T) using Eqs. (6) and (7)." (Sec. IV, p. 4)

**Internal evidence.** Table III: E_JG from Λeff = 0.172, 0.173, 0.172, 0.196 eV (3.3M, 33k, 2k, 0.5k); average Em (m ≥ 1) from νeff = 0.290, 0.223, 0.226, 0.236 eV. Every Λeff value is lower, by 0.04–0.12 eV. The prefactors differ too (να0 = 2.4 × 10^14, 9.4 × 10^11, 4.1 × 10^12, 2.5 × 10^12 s^-1 vs fixed 10^12). Recomputed rates at 200 K: for 3.3M, the Λeff JG rate is 2.4 × 10^14·exp(−0.172/kBT) = 1.1 × 10^10 s^-1, while the νeff modes give 2.5 × 10^5 (m = 1) and 1.0 × 10^4 s^-1 (m = 2), four to six orders of magnitude apart; for 2k, 1.9 × 10^8 vs 2.0 × 10^6 s^-1. The two analyses of the same data do not describe the same JG rates.

**Literature.** Not applicable.

**Alternatives.** Strong parameter correlation between Eα and να0 in the Λeff fits (no uncertainties or correlations are given, P-35) could make the Λeff values poorly determined; that would weaken the Λeff analysis rather than reconcile the two.

**Standard practice.** Report parameter uncertainties and correlations, and fit Λeff and νeff jointly with shared mode parameters.

**Strongest reading.** Both analyses place the second family of modes above the E process in energy; they disagree on its energy and rate.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Table III
- **Would settle it:** a joint fit of Λeff(T) and νeff(T) with shared Em and νm0, with uncertainties.

### B-07: E0 ≈ 0.05–0.08 eV with Ed corresponds to E_E ≈ 0.12 eV

**Claim (verbatim).** "which is assigned to the E process with E0 ≈ 0.05–0.08 eV and Ed ≈ 0.02–0.03 eV (which correspond to EE ≈ 0.117–0.125 eV in Eqs. (8)–(10))." (Sec. V, p. 5)

**Internal evidence.** Eq. (10) as printed gives ν = ν00·exp(−E0/kBT + Ed²/2(kBT)²). Its apparent Arrhenius energy is −d ln ν/d(1/kBT) = E0 − Ed²/kBT, which is smaller than E0, not larger. Recomputed for 3.3M (E0 = 0.065, Ed = 0.022 eV): 0.009 eV at 100 K and 0.028 eV at 150 K; for 0.5k (E0 = 0.051, Ed = 0.024 eV) it is negative below about 130 K, i.e. Eq. (10) would make the rate rise on cooling. A mean energy of 0.12 eV is about E0 + 2.5–3 Ed, the slow tail of the distribution; the paper does not say that this is what "correspond" means, nor how the distribution enters Eq. (6).

**Literature.** Not applicable.

**Alternatives.** The fits may have used a different construction (for example, integrating Γ(ν(E)) over p(E)), in which case the text and Eq. (10) do not describe the analysis (P-14).

**Standard practice.** Write out the fitted function for νeff, including how p(E) enters.

**Strongest reading.** The νeff and Λeff analyses each contain a low-energy mode; their quantitative correspondence is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Eq. (10); Table III
- **Would settle it:** the explicit νeff model with the distribution, and the effective Arrhenius energy it implies over 90–300 K.

### B-08: Ad dip near T* from signal counted in Af

**Claim (verbatim).** "Ad tends to decrease in the temperature range where Λeff decreases sharply with increasing temperature. This is interpreted as resulting from the fact that, because the fluctuation frequency of H(t) has a distribution (see below), the component with a rapidly decreasing depolarization rate originating from its high-frequency components was counted as the Af component" (Sec. V, pp. 4–5)

**Internal evidence.** Fig. 3(a) shows Ad falling from about 0.08 to 0.05 (3.3M, 140 K) and to 0.04 (0.5k, 175 K) and recovering above. The dips coincide with each sample's Λeff drop, as stated. The interpretation is not tested, and the lost amplitude (up to half of Ad) is precisely where Λeff and T* are determined (P-16).

**Literature.** None.

**Alternatives.** A genuinely two-component signal (for example, two Mu+ environments with different dynamics) would also produce it.

**Standard practice.** Fit with Ad fixed (or with a two-component model) and show how Λeff and T* change.

**Strongest reading.** The Ad dip coincides with motional narrowing and is plausibly a fitting artefact of a distribution of rates.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** refits with Ad fixed at its plateau value, reporting the resulting Λeff(T) and T*.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04, B-05, B-07
- Registry changes made in this phase: none
