# Reference [8]: Hoang et al., Nat. Commun. 16, 7966 (2025)

**Why it is on the reading list.** Not on the Phase 1 list (checklist: medium). It is the one reference [8] cited by name for the sentence on the conventional-ferroelectric contrast (Introduction p. 4), and it is first in the group [8]-[15] behind F-04 (Discussion p. 23). Added in Phase 4 because F-04 is a tier-3 claim and this is its closest outside support.

## 1. Record

Record check: matches. Crossref and the publisher page give: Hoang, Pesquera, Hinsley et al., "Ultrafast decoupling of polarization and strain in ferroelectric BaTiO3", Nature Communications 16 (2025), article 7966, doi:10.1038/s41467-025-63045-6, published 26 August 2025, open access (CC BY 4.0). Volume, journal, year and article number agree with reference 8 in the paper.
Notices on the source: a Change history entry dated 25 September 2025 (a Data availability link to Figshare was added). It does not touch results. No correction, expression of concern or retraction found.

## 2. Access

Level reached: full text. Read at: https://www.nature.com/articles/s41467-025-63045-6 (HTML of the open-access article, including Methods and Discussion; the Supplementary Information was not opened, so statements that the source defers to SI figures/notes are recorded as the source's claims, not checked). Crossref record also opened.

## 3. What the source reports

- System, material or population: a coherently strained, monodomain BaTiO3 thin film (34.5 nm) on GdScO3 with a SrRuO3 bottom electrode; out-of-plane polarization Ps; compressive strain of -0.55% from the substrate.
- Method: 266 nm (4.66 eV, above the 3.4 eV gap) pump, 70 fs; time-resolved X-ray diffraction of the (001) Bragg reflection at EuXFEL SCS (strain and Ti-O displacement); time-resolved SHG (800 nm probe, SHG at 400 nm, p-out/s-out polarimetry, 4mm tensor elements chi_zxx, chi_xxz, chi_zzz); simultaneous time-resolved reflectivity (carrier density). Time resolution about 90 fs. Probe polarization fixed at the SHG maximum (phi = 0, p) for the delay scans.
- Conditions or regime: pump fluence 2.7 mJ cm-2 for the main data (peak intensity 39 GW cm-2); 1.4 mJ cm-2 also used; SHG and reflectivity at 1.4 to 12.3 mJ cm-2 in SI Figs. 10-11 (not opened). About 0.2 photoexcited electrons per formula unit.
- Main results:
  - SHG: "The initial drop in SHG intensity by 10% within 350 fs", then recovery times tau1 = 7.2 +/- 0.5 ps and tau2 = 200 +/- 140 ps, "resulting in a 2.3% drop at 40 ps". Reflectivity rises by 7% within 350 fs. For the tensor elements the text says the "maximum drop after ≈ 500 fs" (so 350 fs and 500 fs both appear in the source for the maximum).
  - Lattice: strain maximum compression of -0.024% at 2.6 ps; strain then rises at 0.04 %/ps (4 to 10 ps) and settles at 0.34% near 20 ps. Bragg intensity drops by about 4% at 3.5 ps (recovering 99% by about 7 ps), assigned to a reduction of the Ti-O displacement from 14 pm to 6 pm (inset Fig. 1c).
  - Interpretation: "after 350 fs, before any significant atomic movement can occur, the increase in carrier density ne is responsible for the measured decrease in Ps". The polarization is written as Ps = (1/V) sum q_i(t) Delta z_i(t); charge transfer O to Ti reduces q_i at fixed displacement. The maximum SHG change grows with fluence (SI).
  - The authors conclude that Ps out of equilibrium is "mainly determined by photoexcited electrons, instead of the strain", and that the decoupling begins within 350 fs and lasts several tens of ps.
- Limitations its authors state: SHG error bars about 8% on the delay scans (about 13% on the polar plots); SHG is sensitive to 2% probe fluctuations; the Methods say chi(2) is determined "mostly" by the electric susceptibility chi_e and "to a smaller extent" by the structural parameter A, i.e. the SHG drop is not a pure measure of the displacement-based order parameter; the thermalisation time of about 350 fs is described as something that "might be due to" electron-electron scattering. The statement that the lattice is unperturbed before 350 fs rests on the XRD time bins (300 fs bins in Fig. 1c) and on interpretation, not on a separate sub-300-fs lattice measurement that I could see.

Supporting quotation: "after 350 fs, before any significant atomic movement can occur, the increase in carrier density ne is responsible for the measured decrease in Ps and increase in R" (Results, Photoinduced ferroelectric polarization and electron dynamics).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Introduction p. 4: "Above-bandgap photoexcitation can reduce the polarization magnitude faster than the ions can move by transferring charge between the displaced ions8; however, the polar distortion that defines the ordered state itself evolves only on lattice timescales." | In a conventional ferroelectric, charge transfer by above-gap light reduces the polarization magnitude faster than ionic motion. | F-04 (context), A-08 neighbourhood |
| Discussion p. 23: "...cannot evolve faster than the lattice dynamics that define it, even when photoexcited carriers transiently reduce its magnitude8-15." | Photoexcited carriers can transiently reduce the polarization of a conventional ferroelectric, but the polarization itself still follows the lattice. [8] is one of eight references. | F-04 |

## 5. Alignment

- Same system, material or population? No. [8] is a displacive oxide ferroelectric (BaTiO3 thin film); the paper's material is the charge-ordered electronic ferroelectric YbFe2O4. That is the point of using it as the contrast case.
- Same regime (temperature, scale, geometry, dose, population)? Not applicable to the sentence it supports; it is background. Its pump (266 nm, 2.7 mJ cm-2, 39 GW cm-2, 70 fs, 34.5 nm film) is far from the paper's regime and is a very strong UV excitation.
- Same quantity? Partly. [8] measures the SHG intensity ratio (about 10% drop, so roughly 5% in the amplitude if I ~ Ps squared) and a Bragg intensity change, and attributes the fast part to charge transfer. The paper's sentence is about "polarization magnitude" and is consistent with that. [8] does not claim that the polar order parameter itself is switched or driven faster than the lattice; its fast change is small and is recovered over ps to tens of ps.
- Experiment or theory, and does the paper treat it as the right one? Experiment (XRD, SHG, reflectivity) plus a model. The paper uses it correctly as an experiment showing a fast electronic reduction of Ps. Note that [8] does not itself make a "speed limit" statement; the paper's general statement about displacive ferroelectrics is the paper's own framing.
- Does the source report the opposite, or a null result? No. One nuance bearing on F-04: [8] writes Ps as a sum of charge times displacement, so in its picture the polarization is not purely "an ionic phonon coordinate"; an electronic channel changes Ps at fixed displacements, and this is the channel [8] says dominates the early response. The paper's text already concedes this ("even when photoexcited carriers transiently reduce its magnitude"), so the paper's sentence stays consistent with [8], but "polarization is itself an ionic phonon coordinate" is a simplification relative to [8]. Also [8] uses the same observable class as the paper (SHG), and states that the SHG signal mixes electronic and structural parts, which is relevant to C-05.

## 6. Citation verdict

Supports. The sentence in the Introduction (charge transfer reduces the polarization magnitude faster than ions can move) matches what [8] reports: SHG drop within 350 fs, with the Ti-O displacement change appearing only on the ps scale (Bragg drop maximum at 3.5 ps). For the group citation [8-15] in the Discussion, [8] is consistent with the clause "transiently reduce its magnitude"; refs [9]-[15] were not read in this deep-dive.

## 7. Consequence

F-04: none from [8]. The contrast case is represented fairly. The review may add, as context, that in [8] the fast electronic channel in a conventional ferroelectric gives only a modest reduction (SHG intensity down 10% at 350 fs; 2.3% at 40 ps), and that [8] itself interprets its SHG signal as a combination of electronic susceptibility and structural contributions. C-05 and C-04: [8] states (Methods, symbols transcribed) that chi(2) is mostly determined by the changes in the electric susceptibility chi_e(omega) and to a smaller extent by the structural changes in A, an independent example from the same laboratory type of SHG intensity changes that are not a pure order-parameter readout. This supports keeping the lead reviewer's caution on C-05 ("directly probes the in-plane polarization"), but it does not by itself change a verdict. Time-axis note: the first-350-fs and 500-fs maxima differ inside [8]; not relevant to a verdict here.

Citation id in the citations table: C-050


## Phase 7 note

Re-read in Phase 7. The source writes that I_SHG proportional to |chi(2)|^2 proportional to |Ps|^2 'gives direct access to the magnitude of the spontaneous polarization' and also that chi(2) is 'mostly determined by the changes in electric susceptibility chi_e'. It reports a 7% reflectivity rise within 350 fs at the probe wavelength alongside the 10% SHG drop. The lead's first pass cited it as treating the proportionality only as an inference; that was corrected (C-04, C-05, M-1). Citation status: corrected.
