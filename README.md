<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Plate I: three animated scientific studies. A noisy signal behind a smooth wave with its minimum tracked; an octahedral complex turning inside an icosahedral shell with one ligand position marked missing; a finite-state machine whose accepted path is traced by a moving packet.">
</picture>

# Varun Bajpai

Independent researcher in India. I write tools that test whether software and datasets do what their documentation says: EEG and EDF/BDF files, EEG decoding evaluations, protein-structure readers and JSON Schema compilers. Results come from committed data and scripts, and several of them are negative.

[ORCID 0009-0008-3604-7579](https://orcid.org/0009-0008-3604-7579) · [Zenodo: BDN-04 Alpha](https://doi.org/10.5281/zenodo.19699441)

## Tools

| Project | What it checks | Release | Try it |
| :-- | :-- | :-- | :-- |
| [edf-privacy-audit](https://github.com/MACVXACE/edf-privacy-audit) | Whether EDF/BDF anonymizers remove identifying text from every field the format can hold. Planted annotation text survived in 24 of 26 executed runs (8 configurations of 7 tools, synthetic files, re-checked in CI). | [PyPI 2.1.0](https://pypi.org/project/edf-privacy-audit/) · Action `@v2.1.0` | [Browser workbench](https://macvxace.github.io/edf-privacy-audit/) |
| [eeg-nullcheck](https://github.com/MACVXACE/eeg-nullcheck) | Shortcut and leakage probes for finished EEG/BCI evaluations. v3.0.0: 4 of 5 pre-registered predictions held; label 4 of the `faced` dataset is absent from all 19,217 hosted windows. | [PyPI 3.0.0](https://pypi.org/project/eeg-nullcheck/) | [Pre-registration](https://github.com/MACVXACE/eeg-nullcheck/blob/v3.0.0/docs/V3_PREREG.md) |
| [atomparity](https://github.com/MACVXACE/atomparity) | Whether six PDB/mmCIF readers return every atom in the file. ProDy 2.6.1's default lost a residue in 35 of 1,000 random entries and returned none of the studied ligand in 925 of 2,899 PanDDA entries. | [PyPI 0.2.0](https://pypi.org/project/atomparity/) | [Lookup page](https://macvxace.github.io/atomparity/) |
| [grammardiff](https://github.com/MACVXACE/grammardiff) | Whether llguidance, xgrammar and outlines-core enforce the JSON Schema they compile. 1,222 public schemas; 8,372 bug claims re-confirmed by a standalone script, 1,667 of them shrunk versions of others. | [Release v1.0.0](https://github.com/MACVXACE/grammardiff/releases/tag/v1.0.0) · Action `@v1` (not on PyPI) | [Workbench](https://macvxace.github.io/grammardiff/) |
| [verdictlint](https://github.com/MACVXACE/verdictlint) | Whether a GitHub Actions check can stay green when its command fails. On 549 repositories not used for tuning, 40 of 53 error-level findings were worth fixing; the labels come from the AI assistant used to build it, and no maintainer has confirmed one. | [npm 1.0.0](https://www.npmjs.com/package/verdictlint) · Action `@v1` | [Workbench](https://macvxace.github.io/verdictlint/) |
| [bdn04-digital-twin](https://github.com/MACVXACE/bdn04-digital-twin) | Simulation, not hardware: when an adaptive canceller beats a matched filter on an electro-quasistatic body-channel link. With an in-band 490 kHz tone, the matched filter made 7,520 bit errors in 19,990 bits; RLS and DCD-RLS made 0. | [Release v1.0.0](https://github.com/MACVXACE/bdn04-digital-twin/releases/tag/v1.0.0) | [Browser simulator](https://macvxace.github.io/bdn04-digital-twin/) |

## Studies

- [phaselock](https://github.com/MACVXACE/phaselock), pre-registered: on 40 held-out subjects ([OSF 4r79m](https://osf.io/4r79m)), my fixed-point alpha-trough trigger ranked 5th of 7 and was 4.2° worse than calibrated ecHT. [Demo](https://macvxace.github.io/phaselock/)
- [ubm-stroke-audit](https://github.com/MACVXACE/ubm-stroke-audit), pre-registered: Meta's frozen Universal Brain Model on 47 acute-stroke patients. 3 of 8 conditions showed a small signal, best 54.41% balanced accuracy (leave-one-subject-out). [DOI 10.5281/zenodo.25125074](https://doi.org/10.5281/zenodo.25125074)
- [dcd-rls-eeg](https://github.com/MACVXACE/dcd-rls-eeg), not publicly registered: integer ridge DCD-RLS beat NLMS in 17 of 18 semi-synthetic cells; on 23 real PhysioNet recordings the pre-specified test failed (−2.116 dB vs NLMS).
- [roshni](https://github.com/MACVXACE/roshni), team of three: offline diabetic-eye triage reached AUC 0.911 at unseen hospitals, but sensitivity fell to 56.1% at the frozen cut-off, so each clinic must re-set it. [Demo](https://macvxace.github.io/roshni/web/)

## Upstream contributions

| Project | Item | Status (2026-12-31) |
| :-- | :-- | :-- |
| mne-python | [PR #14673](https://github.com/mne-tools/mne-python/pull/14673): `anonymize` does not check annotations (docs) | Merged |
| edfio | [PR #121](https://github.com/the-siesta-group/edfio/pull/121): fields `Edf.anonymize` leaves unchanged (docs) | Merged |
| mne-bids | [PR #1749](https://github.com/mne-tools/mne-bids/pull/1749): `.fif` symlink fix in `read_raw_bids` | Merged |
| moabb | [Issue #1424](https://github.com/NeuroTechX/moabb/issues/1424): Liu2024 label shift on two subjects | Closed; fixed in #1428 by another contributor |
| mne-bids | [PR #1766](https://github.com/mne-tools/mne-bids/pull/1766) for [issue #1745](https://github.com/mne-tools/mne-bids/issues/1745): warn that `anonymize` keeps annotation text | Open |
| ProDy | [PR #2304](https://github.com/prody/ProDy/pull/2304), [PR #2305](https://github.com/prody/ProDy/pull/2305): `parseMMCIF` with alternate locations | Open, awaiting review |
| Biopython | [Issue #5497](https://github.com/biopython/biopython/issues/5497): `MMCIFParser(PERMISSIVE=True)` raises on blank altlocs | Open (issue only) |
| outlines-core | [Issue #316](https://github.com/dottxt-ai/outlines-core/issues/316): `prefixItems` rejects shorter arrays | Open (issue only) |
| OpenEEGBench | [Issue #52](https://github.com/braindecode/OpenEEGBench/issues/52): `faced` declares 9 classes, 8 present | Open |

## Research

- Dataset: [dobara](https://github.com/MACVXACE/dobara), 164 findings from 28 CAG audits of 13 State and Union Territory fire services in India, with 260 quotes tied to pages of the source reports. [Site](https://macvxace.github.io/dobara/)
- Preprint source: [OpenNeuro EEG/iEEG header census](https://github.com/MACVXACE/edf-privacy-audit/blob/main/paper/main.pdf) (560 datasets listed, 150 with EDF/BDF). Its earlier `*_scans.tsv` result is withdrawn in the current version.
