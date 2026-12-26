# Group F: Kitaev interpretation and imported literature

Sources opened for this group: Do et al. 2017 [C-001] (arXiv full text, published abstract); Sandilands et al. 2015 [C-002]; Banerjee et al. 2017 [C-003]; Sandilands et al. 2016 [C-004] (abstract only); Nasu et al. 2015 [C-005]; Yoshitake et al. 2016 [C-006]; Yang et al. 2023 [C-007]; Koitzsch et al. 2026 [C-008]; Chatterjee et al. 2019 [C-009]; Nasu et al. 2016 [C-010]. Details in `04_references/`.

### F-01: α-RuCl3 as a Kitaev QSL candidate

**Check.** Standard background; the opened sources describe α-RuCl3 as a proximate Kitaev material ([C-001], [C-003]).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: Neutron continuum to ~20 meV and ~120 K

**Check.** Banerjee et al. 2017 report the Γ-point continuum "present from low (T=5 K<TN) all the way to high (T=120 K >> TN) temperatures" [C-003]; above TN it extends "nearly to 15 meV" there, and Do et al. report an hour-glass spectrum "extended to about 20 meV" [C-001]. The statement is supported by the cited set.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-03: Raman continuum to 100 K and JK ≈ 8 meV ≈ 93 K

**Claim (verbatim).** "Raman measurements have reported unusual magnetic scattering27, characterized by a broad continuum persisting over a wide temperature range up to 100 K … It coincides with the energy scale of Kitaev exchange interactions JK ~8 meV, giving JK /kB ~93 K" (p.4)

**Internal evidence.** 8 meV / kB = 92.8 K (recomputed; correct).

**Literature.** Sandilands et al. [C-002]: the Eg continuum "loses intensity before reaching a minimum near 100 K. Below 100 K, the continuum gains intensity"; JK ~ 8 meV comes from "Equating 3JK with the experimental upper cutoff of continuum scattering of 20−25 meV". The source ties the 100 K change to "the suggested onset of in-plane spin correlations", not to JK/kB. The JK/kB ≈ 93 K coincidence is the present paper's addition. "Persisting … up to 100 K" misdescribes the source: the continuum is present above 100 K and grows below it.

**Alternatives.** Not applicable.

**Standard practice.** P-4.

**Strongest reading.** Raman shows a magnetic continuum whose spectral weight grows on cooling below ~100 K, and an estimate JK ≈ 8 meV (≈ 93 K) from its high-energy cutoff; the source does not equate the two.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Rewording to what the source reports.

### F-04: Linear magnetic specific heat between 50 and 100 K

**Check.** Do et al. (arXiv full text, Fig. 2 caption): "CM exhibits a T-linear dependence in the intermediate temperature 50 K ≲ T ≲ TH as shown in the inset, reflecting metal-like density of states of the itinerant Majorana fermions", with TH ≃ 100 K [C-001]. The citation is accurate. (The published-version text could not be read beyond its abstract; the arXiv preprint was used.)

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-05: Temperature scale consistent with Kitaev ~8 meV (headline)

**Claim (verbatim).** "This temperature scale is consistent with the energy scale associated with Kitaev interactions (∼8 meV)" (Abstract)

**Internal evidence.** 8 meV ↔ 93 K is arithmetically right. But (i) the T1 decrease has no sharp onset at 100 K; the flake-induced rate grows below ~60 K (B-04); (ii) the paper itself quotes Kitaev estimates of ~5–15 meV (p.2), i.e. ~58–174 K, so almost any onset in this window would be "consistent"; (iii) on p.6 the paper uses TH ≈ 0.375|K| for the 50 K feature, which with |K| = 8 meV gives ~35 K. One |K| cannot assign 100 K to |K| and 50 K to 0.375|K| except loosely.

**Literature.** In the Kitaev-model calculations the paper cites, the scale at which low-frequency spin fluctuations (NMR 1/T1, the ω→0 limit relevant to GHz noise) begin to grow is TH ≈ 0.375 J, not J ([C-006]: "exhibits two crossovers at TH ∼ 0.375 and TL ∼ 0.012"; "1/T1 begins to increase below the temperature where the static spin correlations saturate"). Do et al. identify TH ≈ 100 K in α-RuCl3 with |JK| = 16.5 meV [C-001]. In that framework a ~100 K scale corresponds to TH, not to |K| ≈ 8 meV.

**Alternatives.** Any magnet with exchange of a few meV develops short-range correlations, and growing low-frequency noise, at temperatures of order the exchange; the coincidence is not specific to the Kitaev term.

**Standard practice.** P-9, P-36.

**Strongest reading.** The flake-induced relaxation grows below a temperature (~60–100 K) that lies within the range of published estimates of the dominant exchange in α-RuCl3.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.2, p.4, p.6; Figs. 2a, S4, S6; C-001; C-006
- **Would settle it:** A quantitative model of Γ_ex(T) from a Kitaev (or Kitaev–Heisenberg–Γ) spin model with the NV geometry, compared with the measured curve.

### F-06: Emergence of low-energy fractionalized excitations; itinerant Majoranas and Z2 fluxes (headline, tier 3)

**Claim (verbatim).** "and the emergence of low-energy fractionalized excitations." (Abstract); "is consistent with dynamic features associated with itinerant Majorana fermions and thermally excited ℤ2 gauge fluxes6,7,23." (p.9)

**Internal evidence.** The only link between the NV data and fractionalization is the coincidence of temperature scales with Raman, neutron and specific-heat literature (pp.4–5). The paper presents no calculation of the NV relaxation expected from fractionalized excitations (magnitude, frequency, distance or thickness dependence), no measurement that would differ between fractionalized and conventional paramagnetic fluctuations, and no comparison material. The two NV frequencies (C-03) and three thicknesses (D-01) are not analysed against any model.

**Literature.** The proposal papers the authors cite identify how NV relaxometry could diagnose fractionalized excitations: through the dependence of 1/T1 on "qubit level splitting, sample temperature, and qubit-sample distance" [C-009]. None of these dependences is analysed here. Kitaev-model theory predicts that low-frequency spin fluctuations (ω → 0) grow below TH and peak near TL, at "very different T scales" from the inelastic continuum [C-006]; with |K| ≈ 8 meV, TH ≈ 35 K, below the ~60–100 K at which the NV signal grows. The neutron continuum the paper invokes is "almost independent of temperature up to around 100 K" [C-003], so neutron data do not show the spectral-weight increase below 100 K that the paper cites them for. Even in conventional paramagnets, low-frequency spin noise grows on cooling as correlations develop ([C-006] notes the nearest-neighbour 1/T1 component "increases gradually with decreasing T" above TH), and toward an ordering transition (TN ≈ 7–14 K here).

**Alternatives.** (i) Growth of conventional short-range (zigzag) correlations and critical slowing down above TN. (ii) Structural/stacking changes in the flake. (iii) Background-subtraction effects (B-06). Nothing in the paper distinguishes these from fractionalized excitations.

**Standard practice.** CL-EXOTIC-GROUND-STATES 3 (P-22) asks for positive evidence specific to the claimed state; C-EVIDENCE 1 (P-9) asks tier-3 claims to exclude ordinary explanations; P-36.

**Strongest reading.** α-RuCl3 flakes add GHz magnetic noise that grows on cooling below ~60–100 K, a range in which other probes have reported continua and entropy release attributed by their authors to fractionalized excitations. The NV data neither test nor distinguish that interpretation.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp.4–5, p.9; Fig. 2a; C-006; C-003; C-009
- **Would settle it:** Distance- (or thickness-) and frequency-resolved Γ_ex(T) compared quantitatively with Kitaev-model predictions and with a conventional (non-fractionalized) paramagnet model, ideally alongside a non-Kitaev van der Waals antiferromagnet measured identically.

### F-07: NV results as the GHz extension of the Raman/neutron continuum (headline, tier 3)

**Claim (verbatim).** "we can attribute our NV spin-noise spectroscopy results to the GHz-frequency extension of the magnetic continuum observed in Raman and neutron scattering studies." (p.4)

**Internal evidence.** The attribution rests on "the clear signature of an increased spectral weight associated with the magnetic scattering continuum below 100 K observed in Raman spectroscopy and neutron scattering" (p.4). The NV probes ~2–2.6 GHz (~10 µeV); the continua are observed at ~2–20 meV, three orders of magnitude higher in energy. No model connects the two.

**Literature.** Raman: spectral weight (2.5–12.5 meV) does increase below ~100 K [C-002]. Neutron: the continuum is "almost independent of temperature up to around 100 K" [C-003]; Do et al. find the low-energy (1.5–3 meV) intensity grows below TH [C-001]. Theory: the inelastic continuum and the quasi-elastic (low-frequency) response grow at "very different T scales" in the Kitaev model [C-006], so the low-frequency noise is not simply a downward extension of the continuum.

**Alternatives.** As F-06.

**Standard practice.** P-9, P-36.

**Strongest reading.** The NV-detected noise grows in a temperature range where Raman spectral weight also grows; a physical connection is not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.4; C-002; C-003; C-006
- **Would settle it:** A calculation of the spectral density at GHz frequencies implied by the measured continuum (or by a spin model fitted to it), compared with the measured Γ_ex(T) in magnitude and temperature dependence.

### F-08: Intermediate-temperature fractionalized regime (refs 57, 58)

**Claim (verbatim).** "This behavior may be related to the evolution of low-energy magnetic excitations in the intermediate-temperature fractionalized regime57,58, where thermally excited 𝑍2 fluxes modify the itinerant Majorana spectrum and generate finite low-energy spectral weight." (pp.4–5)

**Internal evidence.** Hedged ("may be related"); no data are tied to it.

**Literature.** Neither cited source addresses it. Ref. [57] reports RIXS of spin-orbit and d-d excitations in exfoliated nanolayers ([C-007]: "we observe a pronounced red-shift and broadening of the d-d excitations in layers with thickness below ∼7 nm"). Ref. [58] reports optical transmission versus thickness and strain ([C-008]). The physical picture itself appears in Kitaev-model theory: flux fluctuations near the low-T crossover disturb the itinerant Majorana spectrum [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Kitaev-model theory [C-005] contains the described mechanism; the cited references [57], [58] do not support it, and its relation to the NV data is speculative.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007; C-008; C-005
- **Would settle it:** Citing the theoretical works that contain the statement (e.g., ref. [65]).

### F-09: Fano line shape signifying metallicity

**Claim (verbatim).** "In general, a Fano-line usually arises from the interaction between discrete phonon modes and electronic states, signifying metallicity in phase-separated systems54–56." (p.4)

**Internal evidence.** A sentence of background with no data attached.

**Literature.** The general Fano mechanism (a discrete state coupled to a continuum) is standard (ref. [55], record checked). "Metallicity in phase-separated systems" refers to manganites (refs [54], [56], records checked, not opened) and does not transfer to insulating α-RuCl3, where the Raman source the paper relies on attributes the Fano shape to spin–phonon coupling: "the Fano line shape of the Eg phonons is a signature of spin-phonon coupling" [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable; no conclusion depends on the sentence.

**Strongest reading.** Fano line shapes indicate coupling of a phonon to a continuum; in α-RuCl3 the cited Raman work identifies that continuum as magnetic.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Removing the metallicity inference or restricting it to the manganite systems cited.

### F-10: Specific-heat bump below 50 K matches the bi-exponential onset

**Claim (verbatim).** "specific heat measurements of α−RuCl3 crystals reveal a broad maximum in the range TN < T< 50 K, attributed to the localized Majorana fermion excitations23, that closely matches the inception temperature of our bi-exponential feature." (p.6)

**Internal evidence.** The bi-exponential "inception" at 45–50 K is where the fit model was switched (D-02); η falls continuously from ~70–100 K (D-04).

**Literature.** Do et al. [C-001] (Fig. 2 caption): "the broad bumps in TN ≲ T ≲ 50 K and around T = TH ≃ 100 K … are associated with excitations of localized and itinerant Majorana fermions, respectively." The citation is accurate. The source's text places that low-T maximum "near TN", and notes TL "would be somewhat lower than TN"; 50 K is the upper edge of the range, not the maximum.

**Alternatives.** The onset temperature of the two-component description is set by the fitting choice.

**Standard practice.** P-31.

**Strongest reading.** The bi-exponential regime (≤ 45 K) lies within the temperature range of the low-T specific-heat bump reported by Do et al.; the match at 50 K is with the upper edge of that range, and the onset itself is not sharply defined.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Figs. 3d, S7
- **Would settle it:** A model-comparison criterion (e.g., information criterion) at each temperature to locate the onset of the two-component regime with an uncertainty.

### F-11: Bifurcation below ~50 K consistent with TH ≈ 0.375|K|

**Claim (verbatim).** "bifurcation of T1 below ~50 K is consistent with the Kitaev crossover scale temperature TH ~0.375|K| (K is the Kitaev energy scale), below which optical spectroscopy reveals a marked redistribution of spectral weight" (p.6)

**Internal evidence.** With the paper's own |K| ≈ 8 meV (≈ 93 K), 0.375|K| ≈ 35 K; matching 50 K requires |K| ≈ 11.5 meV. The same paragraph structure assigns the ~100 K feature to |K| itself (F-05).

**Literature.** TH ≈ 0.375 J is the value in Kitaev-model calculations [C-006], confirmed. In α-RuCl3, Do et al. identify TH ≃ 100 K experimentally [C-001], not 50 K. The optical source [63] was reached only at abstract level [C-004]; the abstract reports "a redistribution of spectral weight over a broad energy range that is associated with nearest-neighbor spin-spin correlations" "At higher temperatures", without a temperature that can be checked.

**Alternatives.** The ~50 K boundary is set by fitting choices (D-02).

**Standard practice.** P-4.

**Strongest reading.** The theoretical ratio TH ≈ 0.375|K| is quoted correctly; with the paper's |K| it gives ~35 K, and the experimental TH reported for α-RuCl3 in the paper's own reference [23] is ~100 K, so the 50 K match is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4, p.6; C-006; C-001; C-004
- **Would settle it:** A single, stated |K| (with source) used consistently for both the 100 K and 50 K assignments.

### F-12: Kitaev theory predicts NMR 1/T1 enhancement below TH

**Claim (verbatim).** "Theoretical calculations for the Kitaev model predict an enhancement of the nuclear magnetic resonance (NMR) spin-lattice relaxation rate 1/ T1 below TH as the Ru electronic spins become progressively correlated64" (p.7)

**Internal evidence.** A citation; no data attached.

**Literature.** Yoshitake et al. [C-006] predict that "1/T1 begins to increase below the temperature where the static spin correlations saturate, and shows a peak at very low T". The mechanism is the opposite of the paper's paraphrase: the enhancement occurs "despite the saturation of equal-time correlations" and "is regarded as the consequence of thermally excited fluxes above TL".

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Kitaev-model theory predicts 1/T1 enhancement below TH, attributed to thermally excited fluxes, not to progressively growing spin correlations.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** Rewording to the source's mechanism.

### F-13: Bi-exponential onset relates to the Kitaev regime change

**Claim (verbatim).** "The emergence of bi-exponential NV T1 relaxation below 50 K in thicker (> 90 nm) flakes indicates an additional change in the local magnetic dynamics and closely relates with the spin dynamics regime change calculated theoretically and observed in thermodynamic and optical measurements." (p.9)

**Internal evidence.** Rests on D-07 (heterogeneity of magnetic dynamics: Unsupported), F-10 (match with C bump: Partially Supported) and F-11 (match with TH: Unsupported). No additional evidence.

**Literature.** As F-10, F-11.

**Alternatives.** Geometric or coverage heterogeneity (D-06) made visible by the growing flake noise, with no change in dynamics at 50 K.

**Standard practice.** P-8, P-9.

**Strongest reading.** Below ~45 K the NV relaxation under thick flakes becomes resolvably two-component; this occurs in a temperature range where other probes report changes, but no link is demonstrated.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07, F-11
- **Basis:** paper: p.6, p.9; C-001; C-006
- **Would settle it:** As D-06, plus a stated |K| and a model prediction for the temperature at which a second relaxation channel should appear.

## Group F summary

- Verdicts: 3 Supported, 6 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-06, F-07 (G-01)
- Registry changes made in this phase: none
