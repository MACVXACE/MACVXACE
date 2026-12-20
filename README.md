<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/masthead-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/masthead-light.svg">
  <img alt="MACVXACE: an alpha-band EEG trace whose four marked troughs carry the four flagship results below" src="assets/masthead-light.svg" width="100%">
</picture>

Independent researcher, India. Open tools and pre-registered audits for EEG and biosignal research.

## Verified work

| Project | Question | Verified result | Proof |
| :--- | :--- | :--- | :--- |
| [edf-privacy-audit](https://github.com/MACVXACE/edf-privacy-audit) | Do common EDF/BDF anonymizers remove identifying text from every place the format can hold it? | Planted annotation text survived in 24 of 26 executed runs across 8 tool configurations (synthetic files, re-checked in CI) | [PyPI](https://pypi.org/project/edf-privacy-audit/) |
| [phaselock](https://github.com/MACVXACE/phaselock) | Can a fixed-point predictor time a stimulus to the trough of the alpha rhythm better than existing methods? | No. Pre-registered loss: ranked 5th of 7, 4.2° worse than calibrated ecHT on 40 held-out subjects | [OSF pre-registration](https://osf.io/4r79m) · [demo](https://macvxace.github.io/phaselock/) |
| [ubm-stroke-audit](https://github.com/MACVXACE/ubm-stroke-audit) | Does Meta's frozen Universal Brain Model carry hand motor-imagery information for unseen acute-stroke patients? | A small signal: 3 of 8 pre-registered conditions, best 54.41% balanced accuracy (47 patients, leave-one-subject-out) | [Zenodo DOI](https://doi.org/10.5281/zenodo.25125074) |
| [roshni](https://github.com/MACVXACE/roshni) | Can an open, offline tool triage diabetic eye disease in clinics without an eye specialist? | AUC 0.911 at unseen hospitals, but sensitivity fell to 56.1% at the frozen cut-off, so each clinic must reset it (team of three) | [demo](https://macvxace.github.io/roshni/web/) |

## Upstream contributions

- Merged: [mne-python#14673](https://github.com/mne-tools/mne-python/pull/14673) (anonymize docs: annotations are not changed) · [edfio#121](https://github.com/the-siesta-group/edfio/pull/121) (anonymize docs: fields left unchanged) · [mne-bids#1749](https://github.com/mne-tools/mne-bids/pull/1749) (`.fif` symlink fix in `read_raw_bids`)
- Open: [mne-bids#1745](https://github.com/mne-tools/mne-bids/issues/1745) (`anonymize` keeps annotation text; a maintainer agreed to a docstring note and a warning) · PR [mne-bids#1766](https://github.com/mne-tools/mne-bids/pull/1766) (warning + docstring, in review)

## Current research: Human Body Communication (EQS-HBC)

- Adaptive cancellation of muscle (sEMG) interference in electro-quasistatic body-channel links.
- IEEE MIT URTC, Sept 2026: accepted Lightning Talk on adaptive filtering of muscle noise in Human Body Communication networks.
- [dcd-rls-eeg](https://github.com/MACVXACE/dcd-rls-eeg): integer ridge DCD-RLS beat unregularised DCD-RLS (18/18 cells), QR-RLS (18/18) and NLMS (17/18) on semi-synthetic EEG; on 23 real PhysioNet recordings the pre-registered P1 test failed (−2.116 dB vs NLMS).

ORCID [0009-0008-3604-7579](https://orcid.org/0009-0008-3604-7579)
