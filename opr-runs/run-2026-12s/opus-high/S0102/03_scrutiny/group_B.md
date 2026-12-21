# Group B: Ba3HoRu2O9, zero-field µSR

### B-01: Two-exponential fits describe the ZF spectra

**Check.** Fig. 2a shows the fits passing through the data at 2, 10, 46 and 100 K; Fig. 3 gives the parameters at about 30 temperatures. No goodness-of-fit value is given and no other model (single exponential, stretched exponential, Gaussian or Kubo-Toyabe term) is compared (P-28). As a description of the spectra the statement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fits shown follow the spectra; no goodness of fit or model comparison is given, which matters for later claims.

### B-02: Two components mean a broad range of local environments

**Claim (verbatim).** "The presence of two relaxation components indicates that the implanted muons experience a broad range of local magnetic environments." (p. 3)

**Internal evidence.** Two components with distinct rates are a minimum of two environments, not a broad range. The paper itself later assigns the two components to two crystallographic muon sites, 24l and 12j: "The identification of multiple stopping sites ... naturally explains the baseline origin of the two-component exponential relaxation" (p. 9). It also lists the site explanation here ("or have multiple muon sites", p. 3) without excluding it.

**Literature.** C-001: exponential relaxation can come from fast fluctuations (motional narrowing) as well as from a broad static distribution, so the exponential shape alone does not fix the field distribution.

**Alternatives.** (1) Two muon sites, which the paper itself proposes; (2) in the ordered state, the transverse (2/3) and longitudinal (1/3) parts of the polarization relax differently in a powder, giving two components from a single environment (C-001); (3) fit degeneracy between two exponentials with rates in a ratio of about 3 (Fig. 3b, 20–40 K). Nothing in the paper excludes any of them.

**Standard practice.** Test the site assignment and compare fit models (P-8, P-24, P-28).

**Strongest reading.** Muons sense at least two distinguishable relaxation channels.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; p. 9; Fig. 3b; C-001
- **Would settle it:** a site-resolved analysis, such as a TF measurement in the paramagnetic state resolving two Knight shifts with amplitude ratio matching the site populations.
- **Summary:** Two components show at least two channels; the paper's own two-site assignment and the powder 2/3–1/3 split explain them without a broad distribution.

### B-03: Two components at all temperatures mean a heterogeneous magnetic state

**Claim (verbatim).** "The fact that these two relaxations remain present throughout the entire temperature range suggests that the magnetic state is heterogeneous, with different magnetic regions evolving on different timescales." (p. 3)

**Internal evidence.** The two components persist from 2 K to 100 K (Fig. 3a,b), including 50–100 K, which the paper itself labels paramagnetic (Table I). A component structure that is unchanged across paramagnetic and ordered regimes points to something temperature-independent, such as two muon sites, more than to magnetic regions. A1 + A2 ≈ 19–21 % from 12 to 100 K (Fig. 3a): no volume fraction is lost anywhere between 12 and 100 K.

**Literature.** None cited for the inference.

**Alternatives.** Two muon sites with different coupling to the fluctuating Ho3+ moments give two rates in the paramagnet, and that needs no magnetic regions. The paper's own site calculation (E-07) supports this alternative.

**Standard practice.** Separate site effects from regions, for instance by showing that the amplitude ratio follows a magnetic volume fraction (P-8, P-11).

**Strongest reading.** Two relaxation channels are present at every measured temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; Table I; p. 9
- **Would settle it:** show that the two components behave differently from what two sites in a paramagnet would give, for example by a volume-fraction measurement (weak TF) across 10–100 K.
- **Summary:** Two components persist into the paramagnetic regime up to 100 K, which fits two muon sites (the paper's own explanation) as well as magnetic heterogeneity.

### B-04: Loss of about two thirds of the asymmetry at 10 K

**Check.** Fig. 3a: A1 + A2 falls from ≈ 19.5 % at 12 K to ≈ 4.4–5.3 % at 2–8 K (read ± 0.5 %), a loss of 73–78 %, at or a little above the 2/3 expected for quasi-static order in the whole volume of a powder (C-001). This supports quasi-static order in essentially the full sample volume below 10 K. The loss exceeds 2/3, so part of the 1/3 tail also relaxes within the first bins; the paper does not comment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-001
- **Summary:** A ≈ 75 % loss of asymmetry below 10 K establishes quasi-static order in essentially the whole volume.

### B-05: Rate maxima near 10 K are critical slowing down

**Check.** λ1 peaks at ≈ 4.7 µs⁻¹ (10 K) and λ2 at ≈ 0.69 µs⁻¹ (11 K) in Fig. 3b, at the transition where the asymmetry is lost (Fig. 3a) and where neutron diffraction places TN2 (C-002). A peak in the relaxation rate at an ordering temperature is the standard signature of critical slowing down.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Both rates peak at the 10 K transition, as expected for critical slowing down.

### B-06: Absence of oscillations means broadly distributed fields

**Claim (verbatim).** "absence of oscillations suggests that the internal fields are broadly distributed, pointing toward multiple local magnetic configurations. It is also possible that the oscillation frequency lies beyond the time resolution of the ISIS pulse width, as these compounds have large internal fields." (p. 3)

**Internal evidence.** The paper's own calculated fields at the muon sites are 776.8–1678.3 G for Ho (p. 9). Converted with γµ/2π = 13.55 kHz/G (calculation) these give 10.5–22.7 MHz. A pulsed source has an upper limit on measurable frequencies set by the pulse width (C-001), and these frequencies are at or above what ISIS normally resolves, so a coherent precession would not be seen even for a narrow field distribution. The paper states this alternative on p. 3, but the Conclusion (p. 11) then lists the "absence of coherent oscillation below the ordering temperature" among the observations that "indicate a broad distribution of local magnetic environments".

**Literature.** C-001, as above.

**Alternatives.** Frequencies above the pulsed-source cutoff, which the paper's own numbers make likely. Nothing excludes it.

**Standard practice.** Before reading the absence of oscillations as evidence of disorder, compare the expected frequency with the instrument's cutoff, or measure at a continuous source (P-26).

**Strongest reading.** No oscillation is resolved at ISIS. That is consistent with either reading.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; p. 9; Conclusion p. 11; C-001
- **Would settle it:** ZF measurement at a continuous-beam source (e.g. GPS at PSI) below 10 K to look for precession at 10–25 MHz.
- **Summary:** The paper's own calculated fields imply frequencies beyond the ISIS cutoff, so missing oscillations cannot show a broad distribution; the conclusion uses them anyway.

### B-07: Finite relaxation persists up to nearly 46 K

**Claim (verbatim).** "finite relaxation remains visible well above the low-temperature transition and persists up to nearly TN1 ∼ 46 K, close to the previously reported transition below 50 K [18]." (p. 3)

**Internal evidence.** Fig. 3b shows finite relaxation at every measured temperature up to 100 K (λ1 ≈ 0.45 µs⁻¹, λ2 ≈ 0.16 µs⁻¹ at 100 K), not only up to 46 K. At 46 K there is a one-point bump (λ1 ≈ 0.86 vs ≈ 0.6 µs⁻¹ at 43 and 48 K). Nothing marks 46 K as the upper limit of the relaxation.

**Literature.** [18] (C-002) gives TN1 ≈ 50 K.

**Alternatives.** Relaxation from paramagnetic Ho3+ fluctuations, present at all temperatures.

**Standard practice.** Show the high-temperature baseline the relaxation is compared with (P-21).

**Strongest reading.** Finite relaxation is present from 2 K to 100 K, with a small anomaly at 46 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** a statement of how the relaxation above 46 K differs from that below it, with uncertainties.
- **Summary:** Relaxation is finite at every temperature up to 100 K, so "up to nearly 46 K" misplaces the limit; only a one-point anomaly marks 46 K.

### B-08: Magnetic correlations survive far above 10 K

**Claim (verbatim).** "This shows that magnetic correlations survive far above the main ordering temperature and that the system does not simply change from a paramagnetic state to a fully ordered one." (p. 3)

**Internal evidence.** The ZF relaxation at 20–40 K (λ1 ≈ 1.0–0.8, λ2 ≈ 0.36–0.26 µs⁻¹) is of the same order as at 60–100 K (λ1 ≈ 0.5, λ2 ≈ 0.16–0.19 µs⁻¹; Fig. 3b). Relaxation alone does not separate correlated from uncorrelated (single-ion) Ho3+ fluctuations.

**Literature.** [18] (C-002) independently reports K1 long-range order between ≈ 10 and ≈ 50 K, so the second half of the claim (no simple paramagnet-to-order change) is established by neutron diffraction.

**Alternatives.** Paramagnetic Ho3+ fluctuations account for finite relaxation above 10 K without correlations.

**Standard practice.** A µSR demonstration of correlations needs a change of relaxation shape or of volume fraction, or a comparison with a non-magnetic analogue (P-8).

**Strongest reading.** Neutron diffraction establishes an intermediate ordered phase between ≈ 10 and ≈ 50 K; the µSR relaxation is consistent with it but does not by itself show correlations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-002
- **Would settle it:** a comparison of the relaxation with that of a non-magnetic-Ln analogue, or a weak-TF volume-fraction scan from 10 to 100 K.
- **Summary:** The intermediate phase is established by neutrons; the µSR relaxation does not by itself separate correlations from paramagnetic fluctuations.

### B-09: Two energy scales near 46 K and 10 K

**Claim (verbatim).** "The µSR results identify two characteristic magnetic energy scales near 46 and 10 K, associated with correlated Ru-Ho interactions and quasistatic magnetic ordering, respectively." (Abstract)

**Internal evidence.** The 10 K scale is clear: loss of ≈ 75 % of the asymmetry (B-04) and peaks in both rates (B-05). The 46 K scale rests on single points: λ1 ≈ 0.86 µs⁻¹ at 46 K vs ≈ 0.6 at 43 and 48 K (Fig. 3b), A1 and A2 at 43 and 46 K swinging by ≈ 4.5 % in opposite directions (Fig. 3a), with no repeat measurement and no fit-uncertainty analysis. A1 + A2 does not change at 46 K (≈ 20–21 % at 40–50 K).

A check on the 46 K scale (calculation, assumptions stated). [18] (C-002, Table 1) reports static K1 order at 30 K with Ho ≈ 1.04 µB and Ru ≈ 0.82 µB. Scaling the paper's own K1 dipolar fields (1678 G and 1448 G for Ho 4.952 µB, Ru 0.524 µB; p. 9) by the Ho moment gives ≈ 300–350 G. Allowing for the larger Ru moment and different moment directions, a factor of 2 either way, gives ≈ 150–700 G, i.e. γµB ≈ 13–60 µs⁻¹. Static fields of that size in the whole volume would show as oscillations at 2–9 MHz, or as a large fast-relaxing or lost fraction. The data show full asymmetry and λ1 ≈ 1 µs⁻¹ at 20–40 K. Where muons are, then, no static order of the size implied by the neutron moments is seen between 10 and 46 K. The conclusion depends on linear scaling of the dipolar field with moment (sensitivity: factor ≈ 2) and on the muon sites being those of p. 9. The paper does not discuss this.

**Literature.** C-002 and C-003 establish ordering near 50 K and 10 K. The association of the upper scale with "correlated Ru-Ho interactions" comes from them, not from the µSR data.

**Alternatives.** The 46 K point is a statistical fluctuation or a fit-covariance artefact (P-23); no repeat or error analysis excludes this.

**Standard practice.** A transition identified by µSR is normally shown by a change of volume fraction (weak TF), a change of relaxation shape, or a rate anomaly over several points with uncertainties (P-13, P-21).

**Strongest reading.** µSR establishes the 10 K ordering scale. Near 46 K it shows at most a weak one-point anomaly, consistent with but not independent of the neutron TN1. The neutron K1 moments imply larger static fields between 10 and 46 K than the µSR data show.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-04, B-07
- **Basis:** paper: Fig. 3a,b; p. 9; C-002
- **Would settle it:** a dense ZF and weak-TF temperature scan from 35 to 60 K with fit uncertainties, showing whether a volume fraction or rate change occurs at TN1.
- **Summary:** µSR establishes the 10 K scale; the 46 K scale is a one-point anomaly that echoes the neutron TN1, and the static fields the neutron moments imply are not seen.

### B-10: Ba3HoRu2O9 shows only exponential relaxation

**Claim (verbatim).** "On the other hand, Ba3HoRu2O9 exhibits only exponential relaxation, indicating a much broader and more complicated distribution of local magnetic fields and fluctuation rates." (p. 5)

**Internal evidence.** The Ho spectra were fitted with two exponentials (Eq. 2) and the Gd spectra with exponential plus Gaussian (Eq. 3). No fit of Eq. (3) to the Ho data, or of Eq. (2) to the Gd data, is reported, and no goodness of fit is given. "Only exponential" is thus a property of the model chosen, not a demonstrated property of the data. Exponential relaxation also arises from fast fluctuations of a narrow distribution (motional narrowing, C-001), so it does not by itself imply a broader distribution.

**Literature.** C-001.

**Alternatives.** Both compounds fitted equally well by either model; nothing excludes it.

**Standard practice.** Apply the same model family to both compounds and compare χ² (P-6, P-11, P-28).

**Strongest reading.** With the chosen models, the Ho spectra are described by two exponentials.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-01, D-01
- **Basis:** paper: Eqs. (2), (3); pp. 3–5; C-001
- **Would settle it:** fit both compounds with both Eq. (2) and Eq. (3) and report χ² per temperature.
- **Summary:** The exponential/Gaussian contrast comes from different models chosen for the two compounds; no comparison of models is shown.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (B-10, E-07), B-04 (B-09, C-05), B-09 (F-02), B-10 (F-01)
- Registry changes made in this phase: none
