# Group C: Electron injection and trapping

### C-01: Increase after 100 V irradiation

**Check.** Fig. 3 and Fig. 4(a): after the 100 V irradiation (blue) the DOS lies above the annealed curve (red) by a factor of about 2–5 between about 5 and 2.7 eV (e.g. 3 × 10¹⁵ against 1 × 10¹⁵ at 4.0 eV, ± 0.15 decade), well above the visible point-to-point scatter there. It is one spectrum per condition. Fig. S3 shows the DOS of the irradiated sample changing by factors of 2–4 over 48 h, so an annealed baseline taken at an earlier time than the irradiated spectrum could carry a comparable offset; the time between the two spectra is not stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A factor 2–5 increase is visible in one run; no replicate or stated timing.

### C-02: Further increase at 200 V

**Check.** In Fig. 3 the 200 V curve (purple) is above the 100 V curve by about a factor of 3 between 3 and 6 eV, with a bump near 6.0 eV peaking at about 5 × 10¹⁸ cm⁻³ eV⁻¹. Between 7 and 8 eV the four curves converge within the figure's scale, so "3–8 eV" is a slight overstatement: the visible difference ends near 7 eV (± 0.2). It is not stated whether the 200 V sample was the one irradiated at 100 V earlier (cumulative) or a fresh one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible increase between about 3 and 7 eV; cumulative or fresh sample not stated.

### C-03: Trapping states over a broad energy range

**Claim (verbatim).** "their marked increase after electron injection revealed that electron-trapping states are distributed over a broad energy range" (Abstract)

**Internal evidence.** Evidence for trapping: the increase grows with irradiation bias (100 V < 200 V, C-01, C-02) and the signal partly decays with time (Fig. S3). Against: nothing in the paper measures the injected or retained charge or the surface potential after irradiation (the Kelvin probe was used before the measurement only, SM p. 1). The "electron beam" is an ion gauge run with a positive sample bias for 10 min (p. 3), with no emission current, dose, pressure or geometry given. A hot-filament gauge also emits photons, and electron impact on a surface can desorb or deposit adsorbed species; the paper does not exclude these (reasoning, not measured). The decay in Fig. S3 does not restore the annealed spectrum; at 28 and 48 h the DOS lies below the annealed curve at 3–5 eV (by a factor 2–4 at 4 eV, read at 150 dpi), and the paper writes that its origin "remains unclear" (SM p. 3). A baseline that drifts by as much as the effect can also produce an "increase". The increase at 100 V is also not saturated (200 V is higher), so the occupied DOS after irradiation is a partial filling in a partly decayed state, not the distribution of trap states. Sanity check by estimate: a trapped density of 1 × 10¹⁶ cm⁻³ spread through 100 nm is 1.6 × 10⁻⁴ C/m² and would raise the surface potential by up to about 0.46 V (ε_r = 3.9, sheet at the surface); the common edge at 2.1 eV of Fig. 3 moves by no more than about 0.1 eV, so the charge must be confined to the top few nm, or compensated, or the density smaller. The paper does not say which; this is an estimate, not a measurement.

**Literature.** Refs. 22–24 report trap levels at 2.1, 2.8 and 3.2 eV below the CBM by other methods (C-005 and C-006 are abstract-level; Ref. 22 is a record only). Ref. 3 (C-004) calculates negatively charged defects on hydroxylated silica. These support that deep electron traps exist in SiO₂; they do not show that the CFS-YS increase is from them.

**Alternatives.** (i) Electron-stimulated desorption or readsorption of surface water or hydroxyl (the paper itself argues in the next section that these change the DOS by two orders); (ii) defect generation by 100–200 eV electrons or ion-gauge photons (the paper's argument from partial decay does not exclude a mixture); (iii) time drift of the surface (Fig. S3); (iv) surface-potential shift of the energy axis (A-05; the common 2.1 eV edge argues against it); (v) a change of yield (lamp, alignment) between sessions, which would multiply the whole spectrum.

**Standard practice.** The Kelvin-probe surface potential (or injected charge) after irradiation; an irradiation control that shows no change when the beam is blocked or the bias reversed; repeated runs (P-6, P-8, P-27).

**Strongest reading.** Irradiation by electrons from an ion gauge, increasing with the sample bias, increases the occupied in-gap DOS of the annealed film between about 2 and 7 eV, partly and slowly reversibly; the increase is consistent with trapped electrons, and the spectra are not a measure of the full trap distribution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3–4, SM p. 1, Fig. S3
- **Would settle it:** Surface potential or injected charge measured after the irradiation, and an irradiation control without bias or with the beam blocked.
- **Summary:** Increase is real and bias-dependent; assignment to trapped electrons and a trap-state distribution is not tested against ion-gauge side effects and drift.

### C-04: Decay as detrapping

**Claim (verbatim).** "The increased signal partially decayed over time, consistent with electron detrapping (Figure S3 of the supplementary material), indicating that the increase was unlikely to result from irreversible defect generation by electron irradiation." (p. 4)

**Internal evidence.** Fig. S3 shows decay at 9, 28 and 48 h. Energetics: the energy at which thermal release to the conduction band can occur in time t is E ≈ kT ln(ν t). For t = 48 h = 1.7 × 10⁵ s, T = 300 K (kT = 0.0259 eV), ν = 10¹³ s⁻¹: E ≈ 0.0259 × ln(1.7 × 10¹⁸) = 1.09 eV; for ν = 10¹² to 10¹⁶ s⁻¹ it is 1.03 to 1.26 eV. With the CBM about 0.8 eV below the vacuum level (Fig. 2), the data at 2.0 eV binding energy and deeper lie at least 1.2 eV below the CBM. A trap at 3 eV binding (2.2 eV below the CBM) would hold for about 10²⁴ s. The decay seen in 3–5 eV is therefore not thermal detrapping to the conduction band; neutralisation by other routes (surface conduction, recombination, measurement light, drift) remains possible, and the decay below the annealed baseline points to a changing surface.

**Literature.** None needed for the estimate.

**Alternatives.** Photodepopulation of traps by the 4–8 eV measuring photons (the spectra are repeated scans), surface conduction through adsorbed water, readsorption of water on the annealed surface in the vacuum chamber.

**Strongest reading.** The excess signal after irradiation decreases over about two days; that it is electron detrapping, and that this excludes damage, is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, SM p. 3; estimate in this block
- **Would settle it:** Time evolution with the measuring light blocked between scans, and a repeated annealed-only sample followed over the same time.
- **Summary:** Decay shown; thermal detrapping is energetically excluded for these depths and the label is not established.

### C-05: Overlap with reported trap energies

**Check.** The markers in Fig. 3 (2.9, 3.6, 4.0 eV from Refs. 22–24, assuming the CBM at about 0.8 eV) fall inside the 3 eV wide increase of the 100 V curve (2–5 eV). With a range that wide, overlap with any three levels is expected, so it does not discriminate. A shift of the CBM by ± 0.3 eV moves the markers equally. Photoemission gives vertical binding energies of occupied traps, whereas reported trap depths are thermal or optical energies of other kinds, which differ from the vertical value by the lattice relaxation (reasoning; not checked in a source).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 markers
- **Would settle it:** A statement of the relaxation energy expected for each trap type, or a narrower feature.
- **Summary:** Overlap holds but is non-discriminating over a 3 eV wide band.

### C-06: Si⁻ and SiO⁻ energies

**Claim (verbatim).** "the additional intensity at Vₛ = 200 V overlapped the theoretically predicted energies of Si⁻ (Iᵥ = 6.02 eV) and SiO⁻ (Iᵥ = 7.32 eV) in β-cristobalite" (p. 4)

**Internal evidence.** In Fig. 3 the 200 V curve has a bump near 6.0 eV (about 5 × 10¹⁸) that coincides with the first marker (6.02 eV). Near 7.3 eV the curves converge and no extra intensity is separable. The additional intensity is broad (3–7 eV), so overlap with two levels is not specific.

**Literature.** Ref. 3's abstract (C-004) describes calculations for the non-bridging oxygen centre and the silicon dangling bond on hydroxylated silica surfaces and their negatively charged forms; the abstract gives no energies and does not mention β-cristobalite, so the numerical values and their model were not checked.

**Alternatives.** The bump at 6 eV may be the plateau changing (the pre-existing DOS is 10¹⁸ there; the change is a factor of 3), which is also a place where an unchanged substrate signal sits.

**Strongest reading.** The 200 V increase has a maximum at about 6.0 eV, equal to one calculated level; the second is not resolved. The paper concedes the origin "remains unclear" (p. 4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3, p. 4; C-004 abstract only
- **Would settle it:** The cited energies from the text of Ref. 3 and a thickness or dose dependence of the 6 eV bump.
- **Summary:** One of two levels coincides with a bump; the values themselves are not checked.

### C-07: Experimental access to predicted states

**Check.** The statement says CFS-YS "offer experimental access" to predicted defect states. The technique does reach occupied states at those energies; that these are the predicted defects is not shown, as the paper says in the preceding sentences. As a statement about capability it holds; as a statement about observing those defects it does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** An independent identification (EPR on the same film, or defect-specific annealing).
- **Summary:** The technique reaches the energy range; assignment to the predicted defects is not shown.

### C-08: Broader than previously reported

**Check.** Reported traps cluster at 2.1–3.2 eV below the CBM (about 2.9–4.0 eV binding energy). The irradiated spectra differ from the annealed baseline over about 2–7 eV. States at 6–7 eV (5–6 eV below the CBM, about 3–4 eV above the VBM) sit on a pre-existing DOS of 10¹⁸ cm⁻³ eV⁻¹ and change by a factor of about 3, so whether these are trapped electrons depends on C-03. The comparison is also between a technique sensitive to occupied states and methods that observe thermal or optical release.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 3, p. 4
- **Would settle it:** Evidence per C-03 that the 5–7 eV increase is injected charge.
- **Summary:** Holds only to the extent that the increase is trapped charge (C-03).

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
