# HD 241325: research code and results

This folder is a cleaned copy of the analysis behind `findings/hd-241325.md`. It holds only the material for this finding, laid out as in DeepTrain's research repository, so the relative paths in the code still work.

## What is here

| Folder | Contents |
| --- | --- |
| `hd241325/` | `reproduce.py` rebuilds every number in the finding into `key-numbers.json` and `epoch-rvs.csv` |
| `rebuild/code/` | `eafit.py`, the blind epoch-astrometry fitter that `reproduce.py` imports |
| `hd241325/tess/` | TESS asteroseismic mass of the giant (code and results) |
| `hd241325/xp-test/` | Gaia XP blue-excess test for a hidden A/F pair (code and results) |
| `validation-bh123/` | The same code run on Gaia BH1, BH2 and BH3, with the epoch data, model curves and results |

## Rebuild

Requires Python 3.11 or later, numpy 2.0 or later, scipy, astropy and matplotlib. Inputs are downloaded from the public Gaia archive (TAP and the epoch data server) and MAST into a cache directory outside the repository.

```bash
python3 -I findings/code/hd-241325/research/hd241325/reproduce.py --cache /path/to/cache --blind --out /path/to/out
```

On 2026-12-09 this copy, run from the cached 5 December 2026 inputs, reproduced all 1,025 values in the committed `key-numbers.json` exactly.

The READMEs inside the subfolders were written in the research repository. Links from them to files outside this folder will not resolve here.

## Data credit

Gaia data: ESA/Gaia/DPAC, CC BY-NC 3.0 IGO. TESS data: NASA, via MAST.
