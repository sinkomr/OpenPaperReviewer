# Review of "Interfacial Effects of Thermal Reorganization on Charge and Spin Transport in Organic Spin Valves"

| | |
|---|---|
| Paper | arXiv:2611.16852, v1 (with ancillary Supporting Information) |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper anneals organic spin valves based on an NDI–bithiophene oligomer, with evaporated or transferred top electrodes, and compares them with films and electron-only devices. The large changes hold as observations: annealed films order and roughen, electron-only devices conduct better, and both junctions become far more resistive. The spin-transport reading does not hold as shown: the magnetoresistance peaks sit at fields several times the coercive fields measured for the electrode films, where a spin valve should already be back in its parallel state (D-02). The explanation offered for the annealing response, changes in contact and current distribution, is plausible in part but those properties were not measured (F-03). Two further points need attention: two supplementary panels labelled as different currents share data (D-08), and the noise after annealing is too high to show that the magnetoresistance is gone (E-02).

**In plain language.** The authors heated small magnetic sandwich devices and found that they stopped showing a magnetic signal. The signal seen before heating does not line up with how the magnets in such devices were measured to flip, so it may not be the effect claimed. After heating, the measurement was also so noisy that a signal of the earlier size could hide in it.

## 2. What the paper establishes

- Annealing companion films increases roughness and produces layering with a spacing near 16 Å (A-02, A-03).
- Electron-only devices carry more current after annealing at three thicknesses (B-01, B-02).
- One evaporated and one transferred junction rise in resistance by factors of about 29 to 290 and depend more strongly on temperature; transfer is not needed for the rise (C-02, C-04, C-05, C-06, C-08).
- Before annealing, field-dependent, sweep-direction-dependent resistance maxima appear in both junctions, about three times larger in ohms in the transferred one (D-01, D-04); one device of each type is shown.
- The Co/Au film keeps ferromagnetic hysteresis after transfer and after annealing on EH (E-05, E-06).

Sound practices the paper shows: the same device is measured before and after annealing (E-03); electrode magnetometry and raw R(H) are provided; the electron-only conductivity is labelled as device-level with thickness not remeasured.

## 3. Main problems

### 3.1 Critical

#### I-1: The peaks are not shown to be a spin-valve effect (D-02, D-06)

A spin valve is antiparallel only for fields between the two electrode coercive fields. The SI gives about 94 Oe for NiFe at 5 K (Fig. S4) and 170 Oe for Co/Au on the oligomer at 3 K (Fig. S5), with loops largely closed by about 500 Oe and fully by about 800 Oe. The MR maxima are at about −900/+1700 Oe (evaporated) and −600/+900 Oe (transferred) (Fig. 4). On warming to 10–20 K the peak fields move by hundreds of oersted while neither coercive field changes by more than about 70 Oe, so the stated link to narrowing coercivity is contradicted (D-06). The paper's own ref. [36], read as an abstract only, attributes an MR-peak shift to the spinterface, with anisotropic MR of NiFe [C-005]. No junction with one or no ferromagnet was measured, and tunneling anisotropic MR can also imitate a spin valve [C-001]. The reference magnetometry was on separate samples, and none covers the graphene/Co/Au electrode at low temperature; switching fields measured in the junctions would decide this.

### 3.2 Major

#### I-2: Two panels labelled as different currents share data (D-08)

In Fig. S9, panels (a) (5 K, 0.015 µA) and (b) (5 K, 0.020 µA) have long runs of identical points, noise included, in both sweeps; elsewhere they differ by offsets. Independent measurements do not share their noise. The figure cannot show how this arose; the raw files would.

![Fig. S9a, S9b and an overlay of their points](figures/fig_s9ab.png)

*Top: the two panels. Middle and bottom: their points overlaid after aligning the axes (up sweep, down sweep); black means both panels, magenta or green one only. The single high magenta mark near zero field is a legend symbol. From Fig. S9 of the Supporting Information of Liu et al., arXiv:2611.16852v1; panels taken from the embedded images, guide lines not included, overlay added.*

#### I-3: Non-detection after annealing is read as loss (E-01, E-02, E-07)

If the MR ratio were unchanged, the signal at 1040 kΩ would be about 1.5 kΩ. The scatter in Fig. 4c is about 1.2 ± 0.3 kΩ rms (estimated from the plot) and drifts over hundreds of oersted. "Not resolved" is fair for the transferred device; "absent" and an inferred change in spin processes are not. The evaporated device's annealed data are not shown at all.

#### I-4: Contact and current distribution are not measured (F-03, F-04)

The abstract says annealing-induced changes in contact, homogeneity and current distribution "can become dominant". The resistance rise, against the rise in electron-only current, supports that something in the complete devices other than the film's conductivity took over, possibly the contacts. Homogeneity and current paths were not measured. Other causes fit: damage from the polystyrene cap (transferred device), oxidation or interdiffusion of electrodes, dewetting, or removal of shunts. Junction cross-sections, area scaling and control junctions would separate them.

#### I-5: The 36-fold figure and "improved bulk transport" (B-03, B-04)

The factor is a zero-bias slope of strongly curved J–V traces; at ±1 V the rise is about 5–7 fold (read from Fig. 2b). The authors' cited preprint reports 13.5 fold for the same stack after a 30 min anneal [C-002]. The complete stack was annealed, so contact and interlayer changes are not separated from the film.

#### I-6: Ferromagnetic switching after annealing (E-04)

NiFe was not measured after annealing.

#### I-7: The mechanism proposal and design lesson (F-01, F-02)

The data show that this anneal did not improve the complete junctions although companion films ordered. They do not locate the cause in the spinterfaces or establish a statement about spin-valve performance while I-1 is open.

## 4. Minor and cosmetic points

- The two architectures differ in more than the deposition route; SI S3 omits where graphene enters (C-01).
- The larger ΔR of the transferred device goes with a larger resistance and a smaller ratio; it also differs by graphene, a polystyrene cap and a 140 °C step, so it does not show a better-defined contact (D-05).
- "Resolvable up to 70 K" applies only to broad, overlapping features in the transferred device; the evaporated device shows none from 20 K, as SI S7 and S8 say (D-07).
- MR amplitudes come from guide lines; the same data give guides of 35/33 Ω (S6b) and 41/38 Ω (Fig. 4b) (D-03).
- "Consistent with increased contact resistance" does not distinguish electrode or cap damage (C-07).
- Degradation of the transferred device is not shown to come from morphology (F-05).
- SI S2 gives 48 nm at 1000 rpm on ZnO; the OSV spacer at 1000 rpm is quoted as 20–30 nm, without a stated method.
- As-cast junctions are about 18–37 times less resistive than an ohmic film of the electron-only conductivity would be (order of magnitude), so shunts deserve a test (C-03).
- Ref. [33] is cited without an identifier (it is arXiv:2610.32456).

## 6. References

Ref. [33] supports its use and also reports a smaller conductivity rise [C-002]. Refs. [16] and [17] support the general benefit of transfer, in part (abstracts) [C-003, C-004]. Ref. [36] reports an MR-peak shift with temperature but, in its abstract, gives the spinterface and anisotropic MR as the cause, not coercivity [C-005]. Ref. [43] is a general review (abstract) [C-006]. Ref. [44], cited for loss of contact area and redistributed current paths, concerns monolayers on silver and its abstract mentions neither [C-007]. Grünewald et al. is not cited and bears on the controls [C-001]. The other references were not read; their entries in the citations table are marked unverified, and no verdict rests on them.

## 7. Methods

Magnetotransport: raw R(H) shown once, but guide lines, no averaging or noise statement. Electrode magnetometry: done, but not compared with the MR switching fields. Controls: within-device annealing comparison is sound; no artefact controls. Preparation: films, electron-only devices and junctions are not matched. Electron-only analysis: disclosed limits, no contact separation. Structure: AFM and XRR adequate for the qualitative claim. No data availability statement.

## 8. What would settle the open questions

1. Raw files for the 5 K runs at 0.015 and 0.020 µA. (smallest set)
2. Switching fields of the electrodes in the junctions (AMR or MOKE), and control junctions with one ferromagnet replaced. (smallest set)
3. Cross-sections, area and thickness scaling before and after annealing. (smallest set)
4. Averaged annealed R(H) for both junctions with a stated upper limit on MR.
5. Several junctions per type, without guide lines.
6. NiFe magnetometry after annealing; a PS-free transferred device.
7. Electron-only thickness series with contact resistance separated.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: enhanced structural order in films | established |
| B-03: about 36-fold conductivity increase | established in part |
| C-05: resistance of both devices increases | established |
| D-01: clear MR in both as-cast devices | established |
| D-02: hysteretic spin-valve response | not established |
| D-04: larger absolute response in transferred device | established |
| E-01: no reproducible MR after annealing | established in part |
| E-02: MR features rendered absent | established in part |
| F-02: bulk order alone insufficient for spin-valve performance | established in part |
| F-03: contact and current distribution can dominate | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystallization temperature | 1 | Supported | none | High |
| A-02 | AFM roughness and domains | 1 | Supported | none | High |
| A-03 | Enhanced structural order | 1 | Supported | none | High |
| A-04 | Step heights | 1 | Supported | none | Medium |
| B-01 | Current increases in electron-only devices | 1 | Supported | none | High |
| B-02 | Symmetric J-V | 1 | Supported | none | High |
| B-03 | 36-fold conductivity | 2 | Partially Supported | Major | High |
| B-04 | Increase tied to molecular order | 2 | Partially Supported | Major | Medium |
| C-01 | Matched architectures | 1 | Partially Supported | Minor | High |
| C-02 | Evaporated device as-cast resistance | 1 | Supported | none | High |
| C-03 | Low resistance may reflect pathways | 1 | Supported | none | Medium |
| C-04 | Transferred device as-cast resistance | 1 | Supported | none | High |
| C-05 | Resistance rises on annealing | 1 | Supported | none | High |
| C-06 | Stronger temperature dependence | 1 | Supported | none | High |
| C-07 | Opposite trends point to interfacial resistance | 2 | Partially Supported | Minor | Medium |
| C-08 | Not specific to transfer | 1 | Supported | none | High |
| D-01 | Clear MR in both as-cast devices | 1 | Supported | none | Medium |
| D-02 | Spin-valve origin of the peaks | 2 | Unsupported | Critical | Medium |
| D-03 | MR magnitudes | 1 | Partially Supported | Minor | High |
| D-04 | Larger absolute response in transferred device | 1 | Supported | none | High |
| D-05 | Better-defined top contact | 2 | Unsupported | Minor | High |
| D-06 | Peak shift follows coercivity | 2 | Contradicted | Major | Medium |
| D-07 | Resolvable up to 70 K | 2 | Partially Supported | Minor | High |
| D-08 | Peaks at all three currents at 5 K | 1 | Partially Supported | Major | High |
| E-01 | No reproducible MR after annealing | 2 | Partially Supported | Major | High |
| E-02 | MR features rendered absent | 2 | Partially Supported | Major | High |
| E-03 | Same device before and after | 1 | Supported | none | Medium |
| E-04 | Not loss of ferromagnetic switching | 2 | Partially Supported | Major | High |
| E-05 | Transfer keeps Co/Au hysteresis | 1 | Supported | none | High |
| E-06 | Annealing lowers coercivity of the stack | 1 | Supported | none | High |
| E-07 | Consistent with changes in spin injection or detection | 2 | Unsupported | Major | High |
| F-01 | Proposed origin in spinterfaces | 2 | Unsupported | Major | High |
| F-02 | Bulk order alone insufficient | 2 | Partially Supported | Major | Medium |
| F-03 | Contact and current distribution dominate | 2 | Partially Supported | Major | Medium |
| F-04 | Critical role of spinterface stability | 2 | Partially Supported | Major | High |
| F-05 | Transfer does not remove susceptibility | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Grünewald et al., arXiv:0905.4573 | full_text | confirmed |
| C-002 | Liu et al., arXiv:2610.32456 (ref. [33]) | full_text | confirmed |
| C-003 | Guo et al., Nat. Commun. 15, 865 (ref. [16]) | abstract | confirmed |
| C-004 | Ding et al., ACS Nano 12, 12657 (ref. [17]) | abstract | confirmed |
| C-005 | Ke et al., Small 22, e74195 (ref. [36]) | abstract | confirmed |
| C-006 | Wagemans and Koopmans, pss(b) 248, 1029 (ref. [43]) | abstract | confirmed |
| C-007 | Willenbockel et al., PCCP 17, 1530 (ref. [44]) | abstract | confirmed |
| C-008 to C-021 | background references of the paper (refs. 1, 2, 4, 8, 13–15, 21, 32, 39, 40, 42, 47, and an erratum to ref. 2) | metadata or abstract | unverified |

## Appendix C: Limits of this review

- Refs. [16], [17], [36], [43], [44] were read only as abstracts. An open copy of [36] exists (PMC13450288) but could not be fetched. Other references were checked at most as records. Ref. [33] and Grünewald et al. were read as preprints.
- The polystyrene glass transition (about 100 °C) used as an alternative explanation is recalled, not verified from an opened source.
- Values read from plots carry the uncertainties stated; the Fig. 4c noise is an estimate by eye from a 600 dpi crop.
- The Fig. S9 comparison used the images embedded in the SI PDF; no raw data are available.
- Coercive fields come from separate samples, not from the junctions; none covers the graphene/Co/Au electrode at low temperature.
- The SI was read; no annealed MR data for the evaporated device exist in it.
