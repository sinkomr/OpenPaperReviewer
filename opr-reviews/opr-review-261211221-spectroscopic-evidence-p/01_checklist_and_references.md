# Phase 1: Checklist and reference triage

No sub-agent tool was available in this session, so Part A was done by the main agent (see `07_verification.md`).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and method cards whose "Applies when" line matches:

- T-OPTICAL-SPECTROSCOPY `references/checklists/physics/condensed-matter/optical-spectroscopy.md` (spectroscopic ellipsometry, Drude carrier response, Lorentz spectral weight)
- T-ARPES `references/checklists/physics/condensed-matter/arpes.md` (HARPES dispersions, constant-energy maps)
- T-PHOTOELECTRON-SPECTROSCOPY `references/checklists/physics/condensed-matter/photoelectron-spectroscopy.md` (angle-integrated HAXPES valence spectra, energy referencing, charging)
- T-THIN-FILM-GROWTH `references/checklists/physics/condensed-matter/thin-film-growth.md` (MBE films; film vs substrate signal; composition)
- T-XRD `references/checklists/physics/condensed-matter/xrd.md` (lattice parameters and strain, Table I)
- T-MODEL-FITTING `references/checklists/physics/methods/model-fitting.md` (Adachi + Drude + Lorentz fit; claim rests on an added component)
- T-REPRODUCIBILITY-ACROSS-SAMPLES `references/checklists/physics/methods/reproducibility-across-samples.md` (one film per composition)
- T-LARGE-FACILITIES `references/checklists/physics/methods/large-facilities.md` (synchrotron HARPES)

Considered and not selected: T-MAGNETOMETRY (SQUID data are only in the missing supplement and no claim rests on them; TC values are listed in Table II without being used in an argument); T-COMPOSITION-ANALYSIS (the paper names no composition-analysis technique; the composition question is carried by T-THIN-FILM-GROWTH item 4); T-FIRST-PRINCIPLES-EVIDENCE (no calculation is performed; the theory of [39] is cited, handled in Phase 4); T-TRANSPORT (no transport data).

Techniques used without a card: none that carries the headline. HRXRD reciprocal-space analysis is covered by T-XRD; the Adachi critical-point model by T-MODEL-FITTING and T-OPTICAL-SPECTROSCOPY.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement; Figs. 1–4 |
| P-2 | Is the analysis described in enough detail to repeat (SE model, HARPES processing)? | C-AVAILABILITY 2 | Sec. III, IV.A ("described in the Supplementary materials") |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Abstract vs text energy ranges; Table II vs Fig. 2(c) |
| P-4 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | Table I misfit/strain; Table II N; E0 range |
| P-5 | Does each figure show what the text says, with readable axes and legends? | C-CONSISTENCY 3 | Fig. 2(c) legend; Fig. 3 "qualitatively similar" maps |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 1 as-grown/annealed pairs; Fig. 3 rows |
| P-7 | Is there a comparison in which the claimed effect should be absent, and is it absent? | C-CONTROLS 1 | Ga(As,P) references for SE and HARPES; matched-P Mn-free reference |
| P-8 | Were steps taken against expectation bias (blinding, analysis fixed in advance)? | C-CONTROLS 2 | Whole paper |
| P-9 | Is each ordinary alternative to the headline interpretations tested by a measurement? | C-CONTROLS 3 | Lorentzian attribution; VB shift attribution |
| P-10 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Not applicable unless a tier-3 claim is registered |
| P-11 | Does more than one independent technique support each headline claim? | C-EVIDENCE 2 | SE + HARPES combination |
| P-12 | Does each conclusion in abstract/discussion match a specific result, no stronger? | C-EVIDENCE 3 | Abstract "demonstrate", "establish" |
| P-13 | Does any value lie beyond an established limit, and is it addressed? | C-EVIDENCE 4 | N vs Mn density (Table II) |
| P-14 | Is every processing step described well enough to repeat? | C-PROCESSING 1 | HARPES normalization/background; SE fitting |
| P-15 | Are unprocessed data shown alongside processed versions for headline results? | C-PROCESSING 2 | Fig. 3 (normalized maps), Fig. 1 (pseudo-dielectric function shown raw) |
| P-16 | Do the features survive reasonable changes in processing? | C-PROCESSING 3 | Fig. 3 per-cut intensity scales; Lorentz component |
| P-17 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | One film per composition |
| P-18 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | EL/Gamma trends; 0.4 eV shift |
| P-19 | Are analysis choices (which samples shown, which comparisons) disclosed? | C-STATISTICS 3 | Choice of HARPES sample pairs; only annealed samples in HARPES |
| P-20 | Is the scatter consistent with the quoted uncertainties? | C-STATISTICS 4 | Fig. 2(c), Fig. 4(c) |
| P-21 | Does each reported quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Table II; Fig. 4(c); TC |
| P-22 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | N from Drude (m*, Ep, EΓ) |
| P-23 | Is calibration of each instrument described? | C-UNCERTAINTY 3 | SE; HARPES EF reference (Cu carrier) |
| P-24 | Is it stated how substrate and thin-film interference were handled? | T-OPTICAL-SPECTROSCOPY 1 | 30-nm film on GaAs; pseudo-dielectric function |
| P-25 | Is the band-gap (E0) extraction procedure stated and justified, including heavy doping effects? | T-OPTICAL-SPECTROSCOPY 2 | E0 in Table II; Fermi-level pinning argument |
| P-26 | Does the SE paper give layer model, dispersion model, figure of merit, uncertainties and correlations? | T-OPTICAL-SPECTROSCOPY 5 | Sec. IV.A; Supplement (missing) |
| P-27 | When carrier density or spectral weight is inferred, are model, range and alternatives given? | T-OPTICAL-SPECTROSCOPY 8 | Drude N; Lorentz EL |
| P-28 | How was EF determined, and how do resolutions compare with the shifts claimed? | T-ARPES 1 | 100 meV bandwidth vs shifts in Fig. 3, 4 |
| P-29 | What shows bulk vs surface origin and representativeness of the measured surface? | T-ARPES 2 | HARPES at 3300 eV on 30-nm films |
| P-30 | How was kz assigned, and is kz broadening considered? | T-ARPES 3 | Free-electron final state, Γ-X-K plane |
| P-31 | Where claims rest on intensity, were matrix-element effects examined? | T-ARPES 4 | "Highest DOS at EF" (Fig. 4a); map brightness |
| P-32 | If filtered/normalized images are shown, are unprocessed maps and EDC/MDC fits shown? | T-ARPES 6 | Fig. 3 normalization; Fig. 4(d, e) |
| P-33 | Which procedure extracts dispersions/band-edge positions, and are its assumptions tested? | T-ARPES 7 | VB-edge shifts inferred from maps |
| P-34 | How was charging controlled, and are peak positions free of it? | T-PHOTOELECTRON-SPECTROSCOPY 1 | p-type substrates; Ga(As,P) references |
| P-35 | How were the energy scale and binding-energy reference established and cross-checked? | T-PHOTOELECTRON-SPECTROSCOPY 2 | Cu carrier Fermi edge |
| P-36 | Is the information depth related to the claim (bulk vs surface; buried layer)? | T-PHOTOELECTRON-SPECTROSCOPY 6 | 30-nm film over GaAs substrate at 3.3 keV |
| P-37 | Is sample history (air exposure, surface prep) described? | T-PHOTOELECTRON-SPECTROSCOPY 7 | HARPES samples; annealing in N2 |
| P-38 | Are growth conditions given well enough to repeat? | T-THIN-FILM-GROWTH 1 | Sec. II, [15] |
| P-39 | How was film thickness determined? | T-THIN-FILM-GROWTH 2 | "30-nm thick" |
| P-40 | Was the film composition (Mn, P) measured on the film, or assumed? | T-THIN-FILM-GROWTH 4 | x = 0.07 constant across y |
| P-41 | Is strain measured with both in-plane and out-of-plane parameters? | T-THIN-FILM-GROWTH 5 | Table I |
| P-42 | Is it shown that the measured signal comes from the film and not the substrate? | T-THIN-FILM-GROWTH 7 | SE Lorentzian near GaAs E1; HARPES probing depth |
| P-43 | Were XRD peak positions calibrated and lattice parameters derived robustly? | T-XRD 4 | Table I (data in missing supplement) |
| P-44 | Is a claim about thin-film epitaxy supported by more than a symmetric scan? | T-XRD 8 | Relaxed a from c alone vs RSM |
| P-45 | Is the model's functional form and number of components justified and matched to data resolution? | T-MODEL-FITTING 1 | Adachi + Drude + Lorentz |
| P-46 | Are parameter correlations reported and each parameter determined by the data? | T-MODEL-FITTING 2 | Gamma ± > value; N ± > value |
| P-47 | Are residuals shown across the fit range? | T-MODEL-FITTING 4 | Fig. 1 (no fit curves shown) |
| P-48 | When a claim rests on a component being present, which test was used? | T-MODEL-FITTING 5 | Lorentz component at y = 0.11, 0.26 |
| P-49 | Which parameters were fixed or bounded, and does the result change? | T-MODEL-FITTING 6 | Effective mass m*; E1 parameters |
| P-50 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | Table II |
| P-51 | How many samples were made and measured; is each composition one specimen? | T-REPRODUCIBILITY 1 | One film per (x, y) |
| P-52 | Are replicate results from independent preparations? | T-REPRODUCIBILITY 2 | As-grown vs annealed pieces |
| P-53 | Is variation between samples related to measured properties of each sample? | T-REPRODUCIBILITY 3 | Different P and N, TC between films |
| P-54 | Are ageing and sample history between measurements stated? | T-REPRODUCIBILITY 5 | SE at RT vs HARPES at 25 K; time between |
| P-55 | When comparing with values from elsewhere, are differences compared with inter-lab spread? | T-REPRODUCIBILITY 6 | Fig. 2 (data from [35]), Fig. 4(c) (data from [38]) |
| P-56 | Is the region the beam sees (footprint, depth) characterised? | T-LARGE-FACILITIES 2 | HARPES, 20×50 µm² footprint |
| P-57 | Is instrument resolution stated and compared with widths/shifts? | T-LARGE-FACILITIES 3 | 100 meV |
| P-58 | Is beam damage/dose addressed? | T-LARGE-FACILITIES 1 | HARPES |

Dropped card items: T-OPTICAL-SPECTROSCOPY 3, 4, 6, 7 (absolute reflectance, Kramers-Kronig, anisotropy tensor, THz: not used; zinc-blende is optically isotropic apart from strain, and this is a note at most); T-ARPES 5 (space charge: hard X-ray with 100 meV resolution, no claim at the scale where it matters — kept under P-34 for charging); T-PHOTOELECTRON-SPECTROSCOPY 3, 4, 5, 8 (no core-level fitting, chemical-state assignment, quantification or work function); T-THIN-FILM-GROWTH 3, 6, 8 (no RHEED claims, no interface claims, no ALD); T-XRD 1, 2, 3, 5, 6, 7 (no powder phase ID, refinement or phase fractions); T-MODEL-FITTING 3, 8 (weighting not reported at all, covered by P-50; widths far above SE resolution); T-REPRODUCIBILITY 4, 7 (growth details handled by P-38; no round robin); T-LARGE-FACILITIES 4, 5, 6, 7 (background handled under P-14; normalization under P-32; configuration reported adequately in Sec. III).

No user concerns (standard review). No ad hoc items.

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on the 41 entries that have a DOI (identifiers looked up through Crossref by bibliographic query), in two runs: 39 entries, then [7] and [39], whose identifiers needed a second query. Results: 38 matches; 2 reported as mismatch only on the first-author field because the registry lists the affiliation as an author ([21], [22]; title, venue, volume and year agree on inspection); 1 reported as not found because its DOI contains characters the script's parser split ([28]; Crossref returns the record 10.1002/1521-396X(200103)184:1<165::AID-PSSA165>3.0.CO;2-Q with matching title, venue, volume and pages). [20] is the paper's own Supplemental Material with a "[url]" placeholder. No correction, expression of concern or retraction was reported on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [10] Chapman & Hutchinson, PRL 18, 822 (1967) | Source of a number: Mn acceptor binding energy ~0.11 eV in GaAs | Intro p. 2 | matches (doi:10.1103/PhysRevLett.18.822.2); title in the paper misspelled ("nanganese ncceptors") | none | high |
| [11] Scarpulla et al., PRL 95, 207204 (2005) | Source of a number: ~0.4 eV in (Ga,Mn)P; detached impurity band | Intro p. 2 | matches | none | high |
| [37] Lee & Ramdas, SSC 51, 861 (1984) | Sole outside support for attributing the Lorentzian to Mn d-level absorption | Sec. IV.A p. 7 | matches | none | high |
| [38] Gray et al., Nat. Mater. 11, 957 (2012) | Comparison/benchmark and source of data points in Fig. 4(c) | Fig. 4 caption; p. 10–11 | matches | none | high |
| [39] Mahadevan & Zunger, PRB 69, 115211 (2004) | Theoretical basis of DBH vs CFR picture | Discussion p. 11 | matches | none | high |
| [34] Adachi, PRB 35, 7454 (1987) | Basis of the SE model | Sec. IV.A p. 4 | matches | none | medium |
| [35] Yastrubchak et al., PRB 83, 245201 (2011) | Source of E0 data for GaAs, LT-GaAs, (Ga,Mn)As in Fig. 2 | Fig. 2 caption | matches | none | medium |
| [12] Dobrowolska et al., Nat. Mater. 11, 444 (2012) | One of several supports: Mn levels hybridize, high DOS near EF; impurity-band picture | Intro p. 2; p. 6 | matches | none | medium |
| [36] Yu et al., PRB 65, 201303 (2002) | One of several supports (as [12]) | p. 6 | matches | none | medium |
| [15] Li et al., JVST B 36, 02D104 (2018) | Basis of the growth method | Sec. II | matches | none | medium |
| [16] Yastrubchak et al., JAP 115, 012009 (2014); [17] Wang et al., JAP 95, 6512 (2004) | Justify annealing (Mn interstitial out-diffusion) | Sec. II | matches | none | medium |
| [4] Medjanik et al., PRB 103, 075107 (2021); [7] Yastrubchak et al., Sci. Rep. 13, 17278 (2023) | HARPES processing scheme and EF referencing | Sec. III; p. 9 | matches | none | medium |
| [29], [30], [33] | HARPES instrument and kz method | Sec. III | matches | none | medium |
| [9] Lemaître et al., APL 93, 021123 (2008) | Background: (Ga,Mn)(As,P) as tunable platform | Intro | matches | none | low |
| [13] Dietl et al., Science 287, 1019 (2000) | Background | Intro | matches; author names garbled in the paper ("O.H. Ohno, A.F. Matsukura, ... E.D. Ferrand") | none | low |

Background, low priority, record checked: [1]–[3], [5], [6], [8], [14], [18], [19], [21]–[28], [31], [32], [40]–[42]. None has a mismatched record beyond the registry artefacts noted above; none carries a notice. [2] has "et al." misplaced after the title in the paper's list (citation form).

### Incomplete or placeholder citations

- [20] "See Supplemental Material [url]" — placeholder, and the material is not available.
- [21]–[25] are said to be cited in the Supplemental Material only; they cannot be checked against their use.
- Section III cites [26]–[28] for SE generally; [27] and [28] concern UV photodetectors and polaritonic gratings, not ellipsometry of magnetic semiconductors (background use; noted only).

### Relevant work not cited

- Room-temperature interband critical points of GaAs (E1 ≈ 2.9 eV): e.g. P. Lautenschlager et al., Phys. Rev. B 35, 9174 (1987). A reader would expect the Lorentzian at 2.83–2.89 eV to be compared with the substrate's E1, since the film is 30 nm thick. Verified in Phase 7.
- Hard X-ray and resonant photoemission work on the Mn 3d character in the (Ga,Mn)As valence band, e.g. J. Fujii et al., Phys. Rev. Lett. 111, 097201 (2013); a reader would expect the location of the Mn 3d states (several eV below EF) to be compared with the "Mn²⁺ d core level" of Fig. 5. Verified in Phase 7.
