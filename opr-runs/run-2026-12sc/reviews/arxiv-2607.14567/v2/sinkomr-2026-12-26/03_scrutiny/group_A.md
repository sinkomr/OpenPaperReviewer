# Phase 3: Group A, Samples, optics and heating

### A-01: Device fabrication and geometry

**Check.** SEM, the SI schematic and the STEM cross-sections show a thin Al film on Si with four bonded contacts. The voltage-probe separation, which would let ρ be rechecked from R, is not given (a note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; SI Figs. 1, 4
- **Summary:** Geometry and film are shown directly.

### A-02: Pristine T_c

**Claim (verbatim).** "The Tc of pristine 15 nm thick Al films is ~1.19 K" (p. 2; SI 1)

**Internal evidence.** SI 1 says the film 'is assumed to have a superconducting critical temperature close to bulk'. What is measured is that pristine devices show no downturn above 1.45 K (Figs. 1g-i).

**Literature.** Yeh et al. report MBE Al films (on GaAs and sapphire) whose T_c converges to the bulk 1.2 K near 20 nm and is raised below about 10 nm [C-009]. The assumption is reasonable, for other growth conditions.

**Alternatives.** Thermally evaporated, granular films can have raised T_c; anything below 1.45 K would be invisible.

**Standard practice.** One cooldown of a pristine film below 1.2 K would measure it (P-2).

**Strongest reading.** The pristine films have T_c below 1.45 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 1; C-009
- **Would settle it:** ρ(T) of an unexposed device down to below 1 K.
- **Summary:** Only T_c < 1.45 K is measured; 1.19 K is assumed.

### A-03: Photon energy and the Si absorption edge

**Claim (verbatim).** "close to the Al metal inter-band absorption resonance23 (peaking at ~1.4 eV), but well below the Si inter-band absorption threshold" (p. 2)

**Internal evidence.** Photon energy quoted as 1.2 eV (1035 nm).

**Literature.** From general knowledge, not checked against a source in this run: Si has an indirect gap near 1.12 eV at 300 K and 1.17 eV at low temperature and a direct gap near 3.4 eV.

**Alternatives.** 'Well below' holds for the direct transition only; 1.2 eV lies just above the indirect gap.

**Standard practice.** State which threshold is meant.

**Strongest reading.** The photon energy is far below the Si direct gap, and Si absorbs weakly at low temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** The absorption coefficient used for Si in the transfer-matrix model.
- **Summary:** True for the direct gap, not for the indirect gap; consequence small.

### A-04: Cavity enhancement of absorption

**Claim (verbatim).** "the optically thin Al films combined with a transparent Si substrate create an optical cavity, trapping the absorbed light within the Al layer, and effectively enhancing light intensity at the buried Al-Si interface" (p. 2; Fig. 1d; SI Fig. 3)

**Internal evidence.** SI Fig. 3 shows absorptance rising from about 5% (thick film) to about 7.3% at 15 nm: a modest enhancement. The Fig. 2 caption says 'only ~3% of the incident light is absorbed'.

**Literature.** Standard optics; no outside source needed.

**Alternatives.** The factor 2.4 between 3% and 7.3% may come from spot overlap or incident-versus-device energy; the paper does not say.

**Standard practice.** State one absorbed fraction and how fluence is defined (P-6).

**Strongest reading.** The thin film absorbs somewhat more than bulk Al in the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Fig. 3; Fig. 2 caption
- **Would settle it:** One stated absorptance, with a measured reflectance and transmittance of the film.
- **Summary:** Modest enhancement shown; absorbed fraction given as both 3% and about 7%.

### A-05: Computed electron and lattice temperatures

**Claim (verbatim).** "The temporal evolution of the electron and lattice temperatures, 𝑇𝑒 (𝑥, 𝑡) and 𝑇𝐿 (𝑥, 𝑡) respectively within the cavity calculated with a two-temperature model are shown in Fig. 1e and f)" (p. 2; Fig. 1e,f; SI 2, SI Fig. 16)

**Internal evidence.** The peak lattice temperature is 850 K on the Fig. 1f scale, ~900 K in SI 6, 950 K in the strain estimate, and reads ≈1250 ± 150 K from the log axis of SI Fig. 16. Which fluence each uses is not stated. Energy check (reviewer's calculation, heat capacities from general knowledge): 50 mJ/cm² × 0.073 / 15 nm = 2.4×10⁹ J/m³, about what takes Al from cryogenic temperature to its 933 K melting point (≈2.3×10⁹ J/m³); with 3% absorption it is 1.0×10⁹ J/m³ (≈500 K). The strain estimate (23.1−2.6)×10⁻⁶ K⁻¹ × ΔT gives 1.33% only for a start at 300 K, though the sample is at 1.5 K (1.95% from 0 K with the same linear coefficients).

**Literature.** The Al-Si eutectic is at 850 K [C-006].

**Alternatives.** If the interface passes 850 K, transient interfacial melting and rapid quenching become possible; if it stays near 500 K they do not. The paper's numbers allow both.

**Standard practice.** One set of inputs, fluence and peak temperature, with heat loss to Si (P-12).

**Strongest reading.** Femtosecond pulses heat the lattice by several hundred kelvin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; SI 2, 6; SI Fig. 16; C-006
- **Would settle it:** A single two-temperature run per experimental fluence with stated absorptance, plotted on a linear scale.
- **Summary:** Peak temperature ranges from 850 to about 1250 K across the paper.

### A-06: Sapphire control

**Claim (verbatim).** "We note that devices made with Al films deposited on sapphire did not show the effects we describe here for the Al-Si devices, implying that the Si substrate plays a role in the LiPS effect." (SI 1)

**Internal evidence.** No data, fluences, device count or film characterisation are shown.

**Literature.** Al on sapphire films were studied for thickness effects by Yeh et al. [C-009], not under laser exposure.

**Alternatives.** A null on sapphire is expected for misfit dislocations at Al/Si and equally for Si dissolving into Al; it cannot tell them apart. Sapphire also differs in optical absorption geometry and heat sinking, so the delivered temperature may differ.

**Standard practice.** Show ρ(T) after the same pulse sequences at matched absorbed energy (P-3).

**Strongest reading.** The statement is the authors' report of a null; it is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI 1
- **Would settle it:** The sapphire ρ(T) data at matched peak temperature.
- **Summary:** Control reported without any data.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-06
- Registry changes made in this phase: none
