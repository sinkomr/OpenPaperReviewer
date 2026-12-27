# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: static synchrotron ARPES (CASSIOPEE, ANTARES µ-ARPES), resonant photoemission at the Mn L3 edge, time-resolved ARPES (FemtoARPES, 6.2 eV probe), µ-XPS of core levels, and chemical hydrogenation in aqueous HCl. Ad hoc items were written for ARPES spectral-weight comparison, trARPES, XPS and hydrogenation, the four on which the headline rests. No ad hoc items were written for resPES separately; P-12 covers its use.

No core-card items were dropped: every card applies to an experimental paper of this kind.

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the photoemission data behind Figs. 1–5 available, with an identifier, or is a reason given? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (EDC integration, normalization, subtraction, exponential fits, Shirley background, peak decomposition) described in enough detail to repeat? | C-AVAILABILITY 2 | Figs. 1g, 3, 4, 5 |
| P-3 | Do the quantities the conclusions rest on (spectral-weight changes, gaps, decay times, core-level shifts, compositions) carry uncertainties, with their origin? | C-UNCERTAINTY 1 | pp. 2–6 |
| P-4 | Are uncertainties carried into derived quantities: gap differences, decay-time differences, intensity ratios? | C-UNCERTAINTY 2 | p. 4, Figs. 3, 4 |
| P-5 | Is the energy scale of each measurement calibrated and referenced (Fermi edge for ARPES and trARPES; XPS binding-energy reference)? | C-UNCERTAINTY 3 | pp. 2, 5–6 |
| P-6 | Is there a control in which a hydrogen effect should be absent: an untreated piece of the same crystal measured in the same session, a crystal exposed to the solution without hydrogen uptake, or a dehydrogenated sample? | C-CONTROLS 1 | whole paper |
| P-7 | Were the as-grown and hydrogenated samples measured under the same conditions (fluence, temperature, photon energy, spot) and in the same session? | C-CONTROLS 1 | pp. 2, 4, Figs. 3, 4 |
| P-8 | Were alternatives to "hydrogen binds at defect sites" tested by measurement: sample-to-sample variation, cleave quality, surface photovoltage, charging, acid etching, different dosing times? | C-CONTROLS 3 | pp. 2–6 |
| P-9 | Were steps taken against expectation bias (e.g. a fixed analysis window chosen before comparing)? | C-CONTROLS 2 | Figs. 1g, 4 |
| P-10 | Is every processing step stated: k-integration ranges, normalization of each pair of spectra, I0 in ΔI/I0, fit model and windows, background subtraction? | C-PROCESSING 1 | Figs. 1g, 3, 4, 5 |
| P-11 | Are unprocessed spectra shown alongside the differences and fits? | C-PROCESSING 2 | Figs. 1g, 4, 5 |
| P-12 | Do the spectral-weight differences survive reasonable changes of normalization and integration window? | C-PROCESSING 3 | Figs. 1g, 4 |
| P-13 | For the headline interpretation (hydrogen at specific defect sites), is the evidence proportionate, with more than one independent line? | C-EVIDENCE 1, 2 | abstract, conclusions |
| P-14 | Does each concluding statement trace to a specific result, at the same strength? | C-EVIDENCE 3 | abstract, pp. 2, 6 |
| P-15 | Does any value lie beyond established limits or prior values without comment (e.g. gaps, decay times, antisite concentrations)? | C-EVIDENCE 4 | p. 4 |
| P-16 | Are the samples, compositions and values the same wherever they appear (text, captions, figure labels)? | C-CONSISTENCY 1 | pp. 2–6 |
| P-17 | Can the quoted derived numbers (gap difference, change in decay time, ratios of spectral weight) be recomputed from the values given? | C-CONSISTENCY 2 | p. 4 |
| P-18 | Does each figure show what the text says, with legends and captions that identify every element? | C-CONSISTENCY 3 | Figs. 1–5 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3, 4 |
| P-20 | How many independent crystals, cleaves and spots stand behind each comparison, and is that stated? | C-STATISTICS 1 | whole paper |
| P-21 | Are effects stated as sizes with uncertainties, not only as "striking" or "subtle"? | C-STATISTICS 2 | pp. 2, 4 |
| P-22 | Is it stated how the spectra and cuts shown were chosen, and whether other measurements were made but not shown? | C-STATISTICS 3 | Figs. 1, 3, 4 |
| P-23 | Is the scatter in the traces and spectra consistent with the quoted fit uncertainties? | C-STATISTICS 4 | Figs. 3, 5a |
| P-24 | ARPES: when absolute or relative spectral weight is compared between two samples, are photoemission matrix elements, photon flux, surface quality and normalization controlled, so that intensity differences reflect the spectral function? Benchmark: Damascelli, Hussain and Shen, Rev. Mod. Phys. 75, 473 (2003). | ad hoc | Figs. 1g, 4a, b |
| P-25 | trARPES: are pump fluence and absorbed excitation density matched between the samples compared, and are surface-photovoltage shifts quantified, since both change transient amplitudes, decay times and apparent band positions? Benchmark: Boschini, Zonno and Damascelli, Rev. Mod. Phys. 96, 015003 (2024). | ad hoc | Figs. 3, 4c, d |
| P-26 | XPS: is the binding-energy scale referenced (Fermi edge of a metal in contact) and charging excluded before core-level shifts are interpreted chemically? Benchmark: Greczynski and Hultman, Prog. Mater. Sci. 107, 100591 (2020). | ad hoc | Fig. 5 |
| P-27 | XPS: when peaks are decomposed into components, are the fits shown with their constraints (widths, spin-orbit ratio, background)? Benchmark: Shirley, Phys. Rev. B 5, 4709 (1972) for the background; Greczynski and Hultman (2020) for fitting practice. | ad hoc | Fig. 5 |
| P-28 | Surface versus bulk sensitivity: are inelastic mean free paths at the kinetic energies used large enough apart to support a surface/bulk distinction? Benchmark: Seah and Dench, Surf. Interface Anal. 1, 2 (1979). | ad hoc | p. 6, Fig. 5d |
| P-29 | Hydrogenation: is hydrogen uptake in the measured samples confirmed by a hydrogen-specific or independent probe (transport, magnetization, hydrogen quantification), and is its location in the lattice determined, not inferred? Benchmark: Myers et al., Rev. Mod. Phys. 64, 559 (1992), the paper's ref. [20]. | ad hoc | pp. 2–6 |

## Part B: Reference triage

The reference list gives no DOIs. Candidate DOIs were found by bibliographic search on Crossref and every candidate was checked with `verify_citations.py` (34 records; 34 match on first author and year, one of them after a retry). No notices (correction, expression of concern, retraction) were reported on any record. Reference [17] could not be matched to a DOI and is marked not checked.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Tamanna et al., Nat. Commun. 15 (2024), doi:10.1038/s41467-024-53319-w (article 9830) | Basis of the hydrogenation protocol; sole source for "H+ incorporation decreases the majority p-type carrier density and switches … FM to AFM"; source of H donating electrons (p. 2); dangling Mn–Te bonds at MnSb (p. 5); Te favouring H+ (p. 5) | pp. 1, 2, 5 | matches (article number not given in the paper) | none | high |
| [26] Deng et al., Nat. Commun. 13, 1 (2022), doi:10.1038/s41467-022-29957-3 (article 2308) | Basis of the hydrogenation protocol; Te favouring H+ coordination (p. 5) | pp. 2, 5 | matches; the "1" in the paper is not the article number (2308) | none | high |
| [9] Xiong et al., Materials 16 (2023), doi:10.3390/ma16155496 (article 5496) | Theoretical basis: acceptor-like defects VMn, VSb, MnSb; MnSb negatively charged; formation energies differ between Mn-rich and Mn-poor; Mn and Sb similar size and electronegativity; orbital character of bands | pp. 1, 2, 4, 5 | matches | none | high |
| [10] Liu et al., Phys. Rev. X 11, 21033 (2021), doi:10.1103/PhysRevX.11.021033 | Source of antisite concentrations (with [11]); FM favoured in Mn-rich samples (with [8]); gap difference attributed to antisite concentration (p. 4) | pp. 1, 4 | matches; article number is 021033 | none | medium |
| [35] Xi et al., J. Phys. Chem. Lett. 13 (2022), doi:10.1021/acs.jpclett.2c02775 (pp. 10897–10904) | Benchmark for the gap values (p. 4) | p. 4 | matches (pages not given in the paper) | none | medium |
| [32] Zhao et al., Nat. Commun. 7, 10957 (2016), doi:10.1038/ncomms10957 | Support for "effective electron doping would shift the chemical potential away from the valence band" | p. 2 | matches | none | medium |
| [33] Pinto and Markevich, Beilstein J. Nanotechnol. 5, 1842 (2014), doi:10.3762/bjnano.5.195 | Surface alkali/adsorbate doping and band bending | p. 2 | matches | none | medium |
| [34] Zhang et al., Nano Lett. 23, 1830 (2023), doi:10.1021/acs.nanolett.2c04701 | Surface charge doping creates rigid band shift | p. 2 | matches | none | medium |
| [36] Iwanowski et al., J. Alloys Compd. 491, 13 (2010), doi:10.1016/j.jallcom.2009.10.223 | Assignment of Mn 2p components (with [8]) | p. 5 | matches | none | medium |
| [8] Li et al., Sci. China Mater. 65, 477 (2022), doi:10.1007/s40843-021-1738-9 | Mn-rich favours FM; reduced-valence Mn component in Mn 2p | pp. 1, 5 | matches (online 2021) | none | medium |
| [30] Yan et al., Phys. Rev. B 100 (2019), doi:10.1103/PhysRevB.100.104409; [31] Eremeev et al., J. Alloys Compd. 709, 172 (2017), doi:10.1016/j.jallcom.2017.03.121 | With [9]: Mn 3d contribution via Te–Mn–Te hybridization; orbital make-up of VBM and CB | pp. 2, 4 | matches | none | medium |
| [19] Kiyoi et al., Commun. Mater. 7 (2026), doi:10.1038/s43246-025-00955-4; [20] Myers et al., Rev. Mod. Phys. 64, 559 (1992); [21] Pearton et al., Appl. Phys. A 43, 153 (1987) | Hydrogen's amphoteric behaviour and defect passivation in semiconductors | pp. 1, 4 | matches | none | medium |
| [11] Hu et al., ACS Nano 18, 738 (2024), doi:10.1021/acsnano.3c09064 | Antisite concentrations "15% and 40%" (with [10]); FM/AFM by stoichiometry | p. 1 | matches (online 2023) | none | medium |
| [27] Avila et al., J. Electron Spectrosc. Relat. Phenom. 266 (2023), doi:10.1016/j.elspec.2023.147362; [28] Faure et al., Rev. Sci. Instrum. 83 (2012), doi:10.1063/1.3700190 | Basis of the methods (ANTARES; FemtoARPES resolution) | p. 2 | matches | none | low |

### Background, low priority

[1], [2], [3], [4], [5], [6], [7], [12], [13], [14], [15], [16], [22], [23], [24], [25], [29]: records match where checked, no notices. Record mismatches in the paper's own reference list: [2] and [4] give volume "91" for Phys. Rev. X 9 (articles 041040 and 041039); [22] gives the venue as "New Series 323" for Science 323; [10] and [15] drop the leading zero of the article number (021033, 085114); [1] and [26] give "1" as page. [17] (Chen et al., J. Mater. Sci. 55, 14292, 2020) not checked: no DOI found. [29] not checked by DOI: the bibliographic search did not return a Phys. Rev. Lett. 126 record for Huan et al.

### Incomplete or placeholder citations

- No placeholders such as "[ref]". Several entries lack page or article numbers ([3], [5], [6], [12], [18], [19], [23], [24], [25], [27], [28], [29], [30], [35]).
- Citation order: the methods' "protocol established in [18] and [26]" is fine; no citation without an entry was found.

### Relevant work not cited

None named. One web search for ARPES on hydrogenated MnBi2Te4-family materials found no prior work on hydrogenation in this family (search noted in the scrutiny of C-02); this is not proof that none exists.
