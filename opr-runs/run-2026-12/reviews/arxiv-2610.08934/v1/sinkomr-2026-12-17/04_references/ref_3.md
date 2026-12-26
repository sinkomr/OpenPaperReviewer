# Reference [3]: M. Borst et al., Observation and control of hybrid spin-wave-Meissner-current transport modes, Science 382, 430 (2023)

**Why it is on the reading list.** High priority in Phase 1: it is the theoretical basis and the only precedent for the method (C-01, B-05, C-02).

## 1. Record

Record check: matches (doi:10.1126/science.adj7576; first author, year and title agree).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv version, 14 Jul 2023, with Supplementary Text). Read at: https://arxiv.org/abs/2307.07581v1 and https://arxiv.org/pdf/2307.07581v1. The published Science version was not opened.

## 3. What the source reports

- System, material or population: a 245 nm yttrium iron garnet (YIG) ferromagnetic film under a 140 nm molybdenum-rhenium (MoRe) superconducting strip.
- Method: spin waves are imaged by nitrogen-vacancy spins in diamond. The back-action of Meissner currents induced by the spin-wave stray field is put into the Landau-Lifshitz-Gilbert equation, giving a dispersion shift that depends on the London penetration depth λL, the superconductor thickness and the YIG thickness. The dispersion form contains the factor (kλL + 1)² − (kλL − 1)² e^(−2h/λL), the same structure as the paper's Eq. 4 with κ = 1/λL.
- Conditions or regime: bias field in the film plane, temperatures from 5.5 K through Tc, microwave drive near 3 GHz (skin depth discussed for ω/2π = 3 GHz), conventional superconductor, kinetic inductance dominates, approximation stated to hold when k²λL² ≪ 1.
- Main results: λL = 405(10) nm at 5.5 K, which "agrees well with static-field nano-squid measurements"; λL(T) extracted through Tc from the spin-wave number; Meissner screening of the bias field does not play a significant role in the wavelength shift (checked with a second field orientation).
- Limitations its authors state: vortices are not observed to matter ("Our measurements did not reveal effects caused by Abrikosov vortices"), and the vortex distribution is presumably influenced by the excitation laser; the approximation requires kinetic-inductance dominance and k²λL² ≪ 1.

Supporting quotation: "From this fit we extract a London penetration depth λL = 405(10) nm at T = 5.5 K, which agrees well with static-field nano-squid measurements [25]." (Sec. III, p. 4 of the arXiv version)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 1: "…renormalizes the magnon dispersion [3]" | the coupling of magnon dipolar fields to Meissner currents renormalizes the dispersion | B-05 |
| SI Sec. 1.4 and SI [4] | the self-consistent field calculation follows Ref. [3] ("We use the same self-consistent equation in Ref. [4]", SI p. 9) | C-02 |

## 5. Alignment

- Same system, material or population? No. Ferromagnet (YIG) and a conventional s-wave film against an antiferromagnet (CrSBr) and a layered d-wave cuprate flake.
- Same regime? No. About 3 GHz, zero or small in-plane field, and k²λL² ≪ 1 against about 26 GHz, 0.15 to 0.40 T and a Josephson-vortex state. The paper's k range (up to about 2 µm⁻¹) with λL about 300 to 500 nm has kλL up to about 1, outside the stated approximation of the cited work (the paper's Eq. 4 is not the approximated form, so it may not need it).
- Same quantity? Yes: λL from the dispersion shift. In the cited work the extracted value was checked against an independent measurement; the paper does not do this.
- Experiment or theory, and does the paper treat it as the right one? Theory plus a validation experiment; the paper uses the theory and extends it, which the cited work does not cover.
- Does the source report the opposite, or a null result? No. It reports that vortices did not matter in its conditions.

## 6. Citation verdict

Supports in part: the source supports the coupling mechanism and the extraction of λL for a ferromagnet under a conventional superconducting film at low frequency, with an independent check; it does not cover antiferromagnetic magnons, a cuprate, tens of GHz, or the vortex state in a parallel field.

## 7. Consequence

C-01 and B-05 are judged with this in view: the mechanism has a validated precedent, the quantitative extraction in the new system has no equivalent independent check. Verdicts set in Phase 3.

Citation id in the citations table: C-001
