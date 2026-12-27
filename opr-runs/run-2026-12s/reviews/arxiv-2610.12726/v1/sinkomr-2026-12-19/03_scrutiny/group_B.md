# Group B: Zero-field µSR of Ba3HoRu2O9

### B-01: Two-exponential fit of the ZF spectra

**Check.** Fig. 2a shows the fitted curves following the spectra at 2, 10, 46 and 100 K over 0–12 µs. No χ² is given and it is not said whether Abg or α are free; as a description of what fits, the statement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The curves follow the data; no fit-quality statistic is given.

### B-02: "nearly a 2/3 drop" near TN2

**Check.** Read from Fig. 3a (300 dpi): A1 + A2 is 21–22 % (±2 %) at 60–100 K and 4.3–5.0 % (±0.5 %) at 2–7 K. That is a 78 ± 3 % loss, not about 66 %; separately, A1 falls from about 9.5 to 2.4 % across 10 K (75 %) and A2 from about 10.5 to 2 % (80 %). For a static powder state, 1/3 of the signal should remain, ≈ 7.3 % of 22 %; the fitted tail (4.7 ± 0.5 %) is smaller, so the tail itself is relaxing within the window, in line with the large λ1 of Fig. 3b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, p. 4
- **Summary:** The asymmetry loses about three quarters of its high-temperature value, more than the stated 2/3.

### B-03: "nearly long-range magnetic order"

**Check.** A loss of at least 2/3 of the ZF asymmetry means static fields at essentially all muon sites, which is what long-range or quasi-static order gives; the neutron work in C-001 (K1 below TN1, K1 + K2 below TN2) agrees. The statement is a standard reading and is consistent with the cited neutron result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The asymmetry loss shows static fields at most muon sites, matching the neutron ordering.

### B-04: Absence of oscillations "suggests that the internal fields are broadly distributed"

**Claim (verbatim).** "The absence of oscillations suggests that the internal fields are broadly distributed, pointing toward multiple local magnetic configurations." (p. 3; Sec. IV)

**Internal evidence.** Fig. 2a shows no precession at 2 or 10 K. The paper adds that "the oscillation frequency [may lie] beyond the time resolution of the ISIS pulse width". Its own fields (776–1678 G, p. 9) correspond to precession at 10.5–22.7 MHz (ν = 135.5 MHz/T × B), periods of 44–95 ns; its Gd fields (3248, 5095 G) would be 44 and 69 MHz. The ISIS muon pulse is ≈ 80 ns FWHM wide and the frequency limit of a conventional measurement there is ≈ 6 MHz (C-013, full text, opened in Phase 7; the first version relied on recollection), so precession at 10.5–22.7 MHz, and at 44–69 MHz for the Gd fields, is above the limit and strongly damped.

**Literature.** C-004 (full text): the finite muon pulse width "leads to an upper limit on precession frequencies which can be measured"; C-013 (full text) puts that limit at ≈ 6 MHz at ISIS. An absence of oscillation at ISIS is therefore uninformative about the width of the distribution when fields are tens of MHz.

**Alternatives.** (i) Fields large enough that precession is lost to the pulse width; (ii) a broad static distribution (the paper's reading); (iii) fast fluctuations; (iv) dephasing among several muon sites (the paper's own calculation gives two sites per phase). Nothing in the paper separates (i) and (ii) from each other.

**Standard practice.** Test the pulse-width cutoff with a continuous-beam (PSI, TRIUMF) ZF measurement, or fit a damped-oscillation model (P-26).

**Strongest reading.** At ISIS, no precession is seen; this alone does not tell the field distribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, p. 3, p. 9; C-004; C-013
- **Would settle it:** ZF data at a continuous source, or a fit including a damped precession term with pulse-width correction.
- **Summary:** A missing oscillation at a pulsed source cannot distinguish a broad distribution from a frequency above the cutoff.

### B-05: Two components: "the magnetic state is heterogeneous"

**Claim (verbatim).** "The fact that these two relaxations remain present throughout the entire temperature range suggests that the magnetic state is heterogeneous, with different magnetic regions evolving on different timescales." (p. 3)

**Internal evidence.** The two-exponential fit is used at every temperature from 2 to 100 K, including 60–100 K, far above any ordering (≈ 46–50 K). There A1 ≈ 11–13.5 % and A2 ≈ 8–10 % (±2 %) and λ1 ≈ 0.5, λ2 ≈ 0.2 µs⁻¹ (Fig. 3a,b): two exponentials with rates differing by a factor of 2.5. Two such components cannot be separated from a stretched exponential or a distribution of rates at this signal-to-noise. Between 20 and 45 K A1 and A2 swap in a mirror pattern with their sum fixed at ≈ 21 % (Fig. 3a), and single points at 43 and 46 K fall outside neighbouring error bars (A1 9.4, 4.9; A2 11.3, 16.0), the usual sign of fit degeneracy. The paper itself lists "multiple muon sites" as an alternative (p. 3) and on p. 9 says "the crystal geometry dictates the presence of the two relaxation channels", which contradicts the reading in this sentence.

**Literature.** None needed beyond [18] (C-001), which reports coexisting K1 and K2 phases only below TN2, not at 60–100 K.

**Alternatives.** Two inequivalent muon sites (24l and 12j, multiplicity 2:1, by the paper's own calculation); fit degeneracy; a paramagnetic impurity phase such as Ho2O3 (no characterisation shown); a distribution of electronic fluctuation rates in a single phase. The paper excludes none of these before p. 9, where it adopts the multi-site one.

**Standard practice.** Show the paramagnetic-range ZF fit with one stretched component, report χ² for 1 vs 2 components, and fix the rate ratio across temperature (P-11, P-23).

**Strongest reading.** The ZF relaxation is not single exponential at any temperature; two components describe it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b, p. 3, p. 9
- **Would settle it:** A comparison of one- and two-component fits, with χ², above 60 K, and sample characterisation.
- **Summary:** Two components appear at 100 K and are equally explained by two muon sites or fit degeneracy.

### B-06: λ maxima at 10 K as critical slowing down

**Check.** Fig. 3b shows maxima at 10–11 K: λ1 = 4.7 ± 0.3 µs⁻¹ and λ2 = 0.69 ± 0.02 µs⁻¹. A ZF rate maximum at an ordering temperature is the usual signature of slowing and of the onset of static fields; at 10 K the sample is already in the K1-ordered phase (TN1 ≈ 50 K, C-001) and a second, shorter-range phase (K2) appears, so the peak need not be critical in the usual sense. The peak is real; "critical slowing down" is the common but not unique reading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-001
- **Summary:** The maxima at 10 K are in the data; "critical" slowing is one of several readings.

### B-07: Finite relaxation "up to nearly TN1 ~ 46 K"

**Check.** Fig. 3b shows λ1 ≈ 0.5 µs⁻¹ and λ2 ≈ 0.18–0.2 µs⁻¹ nearly constant from 60 to 100 K, the highest temperature measured; relaxation does not end at 46 K. Both rates rise gradually below about 60 K (λ2 0.19 → 0.36 µs⁻¹ from 60 to 20 K). Finite relaxation in the paramagnetic state is expected for a compound with 4f and 4d moments. The statement as written (a persistence "up to" 46 K) misdescribes the figure; what the figure shows is a gradual upturn below ≈ 60 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, p. 4
- **Summary:** Relaxation is finite up to 100 K and rises gradually below about 60 K; it does not end near 46 K.

### B-08: A 46 K energy scale from µSR

**Claim (verbatim).** "The higher temperature scale around 46 K is likely related to correlated interactions between Ru dimers and Ho moments and their cooperative order" (p. 4; Abstract)

**Internal evidence.** The abstract states "The µSR results identify two characteristic magnetic energy scales near 46 and 10 K". In the ZF data (Fig. 3a,b) the 10 K scale is clear. For 46 K the data show: a gradual rise of λ2 and λ1 below ≈ 60 K with no step; one-point bumps at 46 K (λ1 0.86 vs 0.60 at 43 and 48 K; λ2 0.285 vs 0.24); and the same single point in the amplitudes (A1 4.9, A2 16.0). The LF data show finite relaxation to 60 K (Figs. 5–8) but nothing at 46 K specifically. The value 46 K and the association with Ru–Ho cooperative order are carried from [18] (C-001), where ordering of Ho and Ru moments below TN1 ≈ 50 K is established by neutron diffraction.

**Alternatives.** The upturn below 60 K can come from any growth of spin correlations or slowing of 4f fluctuations, including crystal-field depopulation of Ho3+; a single-point bump is within fit scatter.

**Standard practice.** Locate an onset by a fit with a stated criterion (derivative, step in a fitted amplitude) with uncertainty (P-11, P-3).

**Strongest reading.** ZF relaxation rises gradually below ≈ 60 K, consistent with, but not identifying, the TN1 ≈ 50 K of [18].

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b, p. 4; C-001
- **Would settle it:** Fine temperature steps through 40–60 K, with an onset criterion and uncertainty, or a measurement of the paramagnetic rate in an isostructural non-magnetic-Ln analogue.
- **Summary:** µSR shows a gradual upturn below ~60 K, not an identified 46 K scale; the assignment is from neutron work.

### B-09: Quasi-static magnetism near 10 K

**Check.** The ZF rates peak at 10–11 K and the amplitudes fall steeply between 11 and 8 K (Fig. 3a,b); the 2000 G scan shows a matching redistribution at 5–8 K (Fig. 8). This is the standard signature of the onset of quasi-static fields and matches TN2 ≈ 10 K of [18] (C-001).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 10 K scale is visible in rates and amplitudes and matches the neutron TN2.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05, B-08
- Registry changes made in this phase: none
