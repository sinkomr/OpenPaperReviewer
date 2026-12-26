# Group D: Voltammetry and scan-rate analysis

Passages re-read: §2.1, §2.3 (p. 3), §3.4–3.4.1 (pp. 7–9), Figs. 5–7. Fig. 5 and Fig. 6 were rendered at 600 dpi. Fig. 6 is embedded at only 198 ppi, so its readings carry about ±10 % (and about ±0.003 mA cm⁻² near zero). Fig. 7 was read from the embedded image (532 ppi) to ±0.01 in log j.

Regressions (calculation; ordinary least squares on log10 j vs log10 ν; standard error of the slope in parentheses):
- Fig. 7 points as plotted: FeHCF b = 0.71 (0.10, 2 dof); CoHCF 0.55 (0.003, 2 dof); NiHCF, three points only, 0.28 (0.18, 1 dof).
- Fig. 6 peak readings: FeHCF anodic 0.75 (0.24), cathodic 0.72 (0.21); CoHCF cathodic peaks (there is no anodic peak) 0.59 (0.01); NiHCF anodic peaks at 10–50 mV s⁻¹ 0.86 (0.07), cathodic peaks at 10–100 mV s⁻¹ 1.23 (0.25).

Deposition charge vs thickness (calculation): 50 mC on ∼0.5 cm² is 100 mC cm⁻². For KFe[Fe(CN)6] (M = 307 g mol⁻¹; four formula units per cubic cell of a = 10.2 Å, so ρ ≈ 1.92 g cm⁻³) with one electron per formula unit at 100 % efficiency, that deposits 1.04 µmol cm⁻², or 1.66 µm. This matches the thick films (0.6–1.7 µm, Table 3). A 200 nm film needs ≈12 mC cm⁻², ≈6 mC on 0.5 cm². Assumptions: one electron per formula unit (ferricyanide reduction to ferrocyanide during growth) and the density above. A different water content changes ρ by perhaps 10–20 %.

### D-01: CV window 0.0–0.6 V vs SCE

**Check.** Figs. 5 and 6 are plotted from −0.2 to 0.6 V vs SCE, not 0.0–0.6 V as §2.3 states. Conclusions do not depend on the lower limit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.3 p. 3; Figs. 5–6 axes
- **Would settle it:** State the window actually used.
- **Summary:** The plotted CVs span −0.2 to 0.6 V, not the stated 0.0–0.6 V.

### D-02: Substrate contributes negligibly

**Claim (verbatim).** "The voltammetric response confirms that the observed faradaic processes originate from the formation and redox activity of the PBA films, while the Au/Cr/Si substrate contributes negligibly within the investigated potential window." (§3.4, p. 7)

**Internal evidence.** No CV of the bare Au/Cr/Si electrode is shown, either in the deposition bath or in 1 M KCl. In Fig. 5b,c and Fig. 6b,c the anodic current rises steeply towards the 0.6 V vertex. CoHCF shows no anodic peak at any scan rate (Fig. 6b). That is the signature of a process other than the film's redox. The paper itself chose 0.6 V to limit Au oxidation in chloride (§2.3).

**Alternatives.** Au oxidation or chloride adsorption at the vertex, or a second redox couple of the film, could produce the rise. A substrate blank would separate them.

**Standard practice.** A bare-substrate CV under the same conditions (P-6).

**Strongest reading.** Untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5b,c, 6b,c; §2.3 p. 3
- **Would settle it:** CV of bare Au/Cr/Si in the deposition bath and in 1 M KCl over the same window.
- **Summary:** No substrate blank is shown, and steep anodic tails at 0.6 V are unexplained.

### D-03: KCl gives the sharpest features and highest currents

**Check.** Fig. 5: for FeHCF, KCl peaks (≈+4.7 / −10 mA cm⁻²) are several times those in other electrolytes, and visibly sharper. For CoHCF and NiHCF, KCl gives the largest cathodic peaks (≈−0.085 and −0.07 mA cm⁻²), but its anodic branch is a rising tail, not a peak. Peak separations are not given; they can be judged only for FeHCF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Tabulate peak currents and ΔEp for each film.
- **Summary:** Highest currents in KCl hold for all metals; sharpest peaks and smallest ΔEp are visible only for FeHCF.

### D-04: KCl CVs indicate fast kinetics and efficient insertion

**Claim (verbatim).** "indicating relatively fast charge-transfer kinetics and efficient ion insertion into the PBA framework." (§3.4, p. 8)

**Internal evidence.** The Fig. 5 CVs were "recorded during in situ electrodeposition" (caption), in the bath containing 0.25 mM K3[Fe(CN)6] and 0.25 mM metal precursor. The current therefore includes the redox of dissolved ferricyanide and metal ions and ongoing film growth, as well as the film's own insertion redox. The amount of film on the electrode also differs between electrolytes: thick-film thickness varies 0.61–1.57 µm for FeHCF at equal charge (Table 3). A larger peak current can mean more material, not faster kinetics. No kinetic quantity (ΔEp vs ν, k⁰) is extracted for the electrolyte series. The paper says that "Electrolyte-specific kinetic effects therefore remain outside the scope of the present study" (p. 9).

**Literature.** [73], [74], [71] concern PBA cathodes in electrolytes free of precursor; not opened. The record found for [73] has a different first author and year (Phadke, Mysyk, Anouti, 2020; C-007).

**Alternatives.** Differences in film loading, in solution-phase redox and in growth rate between baths can each make the KCl CV the largest. None is excluded.

**Standard practice.** CVs of rinsed films in precursor-free electrolyte, normalized by charge or mass, with ΔEp vs ν (P-6, P-8).

**Strongest reading.** In the deposition bath, KCl gives the largest FeHCF redox currents.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-03
- **Basis:** paper: Fig. 5 caption; §3.4.1 p. 9; Table 3
- **Would settle it:** Scan-rate CVs and EIS of rinsed films from each electrolyte, measured in a common precursor-free electrolyte and normalized by redox charge.
- **Summary:** Deposition-bath CVs mix film redox with solution redox and growth; they do not isolate insertion kinetics.

### D-05: LiCl, NaCl and NH4Cl voltammetric descriptions

**Claim (verbatim).** "LiCl produces broader peaks with significantly larger peak separation, consistent with slower kinetics caused by the high hydration energy of Li+ … NaCl exhibits intermediate behavior, whereas NH4Cl yields comparatively symmetric redox peaks with reduced polarization" (§3.4, p. 8)

**Internal evidence.** In Fig. 5a, the LiCl CV is almost featureless (|j| ≲ 0.6 mA cm⁻²). No peaks can be placed well enough to judge their separation. NaCl and NH4Cl show small, broad features. No ΔEp values are reported. These are deposition-bath CVs (D-04).

**Standard practice.** Quantified ΔEp and peak widths (P-3).

**Strongest reading.** LiCl, NaCl and NH4Cl give much smaller FeHCF currents than KCl in the deposition bath.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** Tabulated ΔEp and FWHM of the redox peaks for each electrolyte.
- **Summary:** The LiCl CV has no measurable peaks, and no separations are given.

### D-06: FeHCF b ≈ 0.71 and CoHCF b ≈ 0.55

**Claim (verbatim).** "FeHCF exhibits the highest apparent exponent (b ≈ 0.71), indicating mixed surface-controlled and diffusion-influenced kinetics. CoHCF presents an intermediate response (b ≈ 0.55)" (§3.4.1, p. 9)

**Internal evidence.** Refitting the Fig. 7 points reproduces 0.71 and 0.55. The points do not all match Fig. 6. For FeHCF, the 10 and 25 mV s⁻¹ CVs in Fig. 6a nearly coincide (anodic ≈0.75 and ≈0.8 mA cm⁻²). Fig. 7 has 0.65 and 1.38 mA cm⁻², a factor of 2.1. Refitting the Fig. 6a peaks gives 0.75 ± 0.24 (anodic) and 0.72 ± 0.21 (cathodic); the uncertainty is large because the 10→25 step is nearly flat while the 25→50 step is a factor of ≈3.6. For CoHCF there is no anodic peak (Fig. 6b). The Fig. 7 values (0.084–0.298 mA cm⁻²) match the anodic markers on the rising branch near 0.54 V, not peak maxima as §2.3 states. The cathodic peaks give 0.59 ± 0.01, close to the quoted value. No uncertainty is given in the paper (P-3, P-4). The range spans one decade of scan rate.

**Literature.** b ≈ 0.5 and ≈ 1 as diffusion and surface limits follow the method of [77] (record only, C-003). [76] is a review of grid battery systems (abstract read, C-005; ref_76); its abstract does not mention scan-rate or b-value analysis, and the full text was not read.

**Alternatives.** For a ∼200 nm redox film, thin-layer behaviour gives b → 1 at low ν. Uncompensated resistance lowers b, and here R is up to kΩ. Neither is considered.

**Standard practice.** True peak currents after background subtraction, iR correction, a wider ν range, and a slope uncertainty (P-27).

**Strongest reading.** FeHCF b ≈ 0.7 with an uncertainty of about ±0.2; CoHCF cathodic b ≈ 0.6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 6a,b, 7; C-005
- **Would settle it:** Tabulated anodic and cathodic peak currents for all four scan rates, with fitted b and its standard error.
- **Summary:** The values are roughly reproduced, but the FeHCF 25 mV s⁻¹ point and the non-peak CoHCF currents do not match Fig. 6.

### D-07: NiHCF b ≈ 0.29, with peaks disappearing at high scan rate

**Claim (verbatim).** "whereas NiHCF exhibits a markedly lower apparent exponent (b ≈ 0.29), accompanied by broad, poorly defined redox peaks that progressively disappear at higher scan rates." (§3.4.1, p. 9)

**Internal evidence.** Fig. 7 plots NiHCF at 10, 25 and 50 mV s⁻¹ only, with j = 0.0060, 0.0097 and 0.0091 mA cm⁻². The 50 mV s⁻¹ value is below the 25 mV s⁻¹ one. Fig. 6c does not show these currents. Its marked 50 mV s⁻¹ anodic peak is ≈+0.032 mA cm⁻² and its cathodic peak ≈−0.037 mA cm⁻², 3.5–4 times the Fig. 7 value. The anodic peaks at 10, 25 and 50 mV s⁻¹ (≈0.008, 0.016, 0.032) give b ≈ 0.86. The cathodic peaks grow from ≈0.008 to ≈0.133 mA cm⁻² over 10–100 mV s⁻¹, giving b ≈ 1.2. At 100 mV s⁻¹ the cathodic peak is the largest and best-defined in the panel, at 0.55 V; only the anodic peak becomes a shoulder (near 0.4 V) on the rising tail. That contradicts "progressively disappear at higher scan rates" for the cathodic branch, and the 100 mV s⁻¹ point is omitted from Fig. 7. Background subtraction cannot reconcile the values: §2.3 (p. 3) states that peak currents "were obtained directly from the corresponding peak maxima without baseline correction", and the Fig. 6 caption says the highlighted markers are the currents used. Even taking Fig. 7 as plotted, the three-point slope is 0.28 ± 0.18 (1 dof), which cannot be distinguished from 0.5 or from 0.

**Alternatives.** Some other current (e.g. at a fixed potential) may have been plotted. That would have to be stated, and would not be a peak current.

**Standard practice.** Peak currents from the plotted CVs, all scan rates, slope with uncertainty (P-10, P-22, P-27).

**Strongest reading.** From Fig. 6c, NiHCF peak currents rise with scan rate at least as fast as FeHCF's (b ≳ 0.8); the value 0.29 is not supported by the CVs shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c; Fig. 7; §2.3 p. 3
- **Would settle it:** Tabulated NiHCF anodic and cathodic peak currents at all four scan rates as read from the CVs in Fig. 6c.
- **Summary:** Fig. 6c peaks give b ≈ 0.9 (anodic) and ≈1.2 (cathodic), not 0.29; the cathodic peak is clearest at 100 mV s⁻¹.

### D-08: Progressive decrease of b from FeHCF to NiHCF indicates disorder-related dispersion

**Claim (verbatim).** "The progressive decrease in b from FeHCF to NiHCF therefore indicates increasing transport dispersion associated with structural disorder rather than a simple transition between diffusion- and surface-controlled processes." (§3.4.1, p. 9)

**Internal evidence.** The decrease to NiHCF is contradicted by the paper's own CVs (D-07). What remains is FeHCF (≈0.7 ± 0.2) versus CoHCF (≈0.6): two compounds that differ in their redox centres and their peak current (by a factor of about 15–30 at 50 mV s⁻¹, Fig. 6a,b). Their b difference lies within the FeHCF uncertainty. Nothing links b to disorder rather than to metal chemistry (D-10). The Conclusions repeat "lower apparent kinetic exponents" with increasing disorder (p. 12).

**Literature.** C-003 (record only) for the b-value method.

**Alternatives.** Different redox couples, electronic conductivity, active-material loading and iR drop each change b. None is controlled.

**Standard practice.** b with uncertainties for several films per compound, and the same structure measured on those films (P-20, P-21).

**Strongest reading.** FeHCF may have a slightly higher b than CoHCF; NiHCF does not have a lower b in the CVs shown.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Depends on:** D-06, D-07
- **Basis:** paper: Fig. 6c; Fig. 7; §3.4.1 p. 9
- **Would settle it:** Peak currents and b with uncertainties, from all four scan rates, for replicate films of each compound.
- **Summary:** The NiHCF end of the trend is contradicted by Fig. 6c; the Fe–Co difference is within uncertainty and not tied to disorder.

### D-09: Low NiHCF b reflects breakdown of power-law scaling

**Claim (verbatim).** "Rather than representing a conventional kinetic regime, the unusually low apparent b value of NiHCF most likely reflects the breakdown of ideal power-law scaling under strongly heterogeneous transport conditions." (§3.4.1, p. 9)

**Internal evidence.** It explains a value that Fig. 6c does not support (D-07). No test of power-law breakdown is shown, for example local slopes or a wider ν range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Fig. 6c; Fig. 7
- **Would settle it:** Establish the NiHCF b from the CVs first (D-07).
- **Summary:** It interprets a b value that the plotted CVs do not support.

### D-10: Identical films, so differences are intrinsic to the framework

**Claim (verbatim).** "Because all measurements were performed using identical thin films in the same electrolyte, the observed differences primarily reflect intrinsic framework-dependent transport properties." (§3.4.1, p. 9)

**Internal evidence.** The ∼200 nm thickness is nominal. It is not measured, and the protocol that gives it is not stated. The one protocol given, deposition to 50 mC, gives ≈1.7 µm (calculation above), matching the thick films. The films are not identical in electroactive content: at 50 mV s⁻¹ the peak currents are ≈2.9 (FeHCF), ≈0.12 (CoHCF, cathodic) and ≈0.035 mA cm⁻² (NiHCF) (Fig. 6). That is a factor of ≈80 between FeHCF and NiHCF, so the electroactive amount, or the fraction of it accessible, differs greatly. The compounds also differ in their redox centres: Fe in FeHCF; Co and Fe in CoHCF; only the hexacyanoferrate Fe in NiHCF (general PBA chemistry; not tested here). They differ in morphology too: KCl NiHCF is cracked and KCl CoHCF is not (Fig. 3).

**Alternatives.** Differences in loading, thickness, redox chemistry, electronic conductivity and cracking each produce different b and impedance without any "intrinsic transport" difference. None is excluded.

**Standard practice.** Measured thickness and redox charge for each film, with currents and impedances normalized to them; replicate films (P-8, P-20).

**Strongest reading.** Three different compounds, nominally equal in thickness, give different electrochemical responses in the same electrolyte.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.1 p. 3 (50 mC); §2.3 p. 3; Fig. 6; Fig. 3a–c
- **Would settle it:** Measure each electrochemistry film's thickness and redox charge, and normalize b, R and n comparisons to them.
- **Summary:** The films' thickness is not measured, and their electroactive content differs about 80-fold, so "identical" is not shown.

### D-11: Same protocol, so structure transfers between thick and thin films

**Claim (verbatim).** "Since both film types were prepared using the same electrodeposition protocol, the observed structural and electrochemical differences are attributed primarily to the influence of the supporting electrolyte on the resulting PBA framework rather than to differences in the deposition procedure." (§2.3, pp. 3–4)

**Internal evidence.** The thick (0.6–1.7 µm) and thin (∼200 nm) films cannot both come from deposition to 50 mC (calculation above). So the protocols differ at least in charge, and how they differ is not stated. No structural measurement of the 200 nm films is reported. Thickness varies with electrolyte and metal (Table 3). Strain, cracking and hydration, which the paper itself relates to growth (§3.3), can depend on thickness. All the structure–transport correlations (F-01, F-03, F-08) assume that the structure of the thick films holds for the thin ones.

**Standard practice.** XRD (grazing incidence) and Raman on the films used for electrochemistry (P-2, P-8).

**Strongest reading.** Thick and thin films were made from the same bath and potential; their structural equivalence is assumed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.1 p. 3; §2.3 p. 3; §3.5 p. 9; Table 3
- **Would settle it:** Raman and grazing-incidence XRD on the ∼200 nm films used for scan-rate and EIS measurements.
- **Summary:** The thin-film protocol is not stated, and their structure is assumed equal to that of the thick films.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 6 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07, D-08, D-10, D-11
- Registry changes made in this phase: none
