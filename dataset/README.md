# dataset/

This folder holds the documented, reproducible data contract for the project.

| File | Purpose |
|---|---|
| `sample_inputs.csv` | One real UNSW-NB15 row (26 features) used by the PHP catalog API and E2E checks |
| `data_dictionary.md` | Feature descriptions, target classes and preprocessing contract |
| `preprocessing.py` | Reference implementation of the cleaning + SMOTE + MLP pipeline |

## Full dataset

The full UNSW-NB15 release is ~1 GB, so it is **not committed**. Download it from the official page and cite the required papers:

- Official page: https://research.unsw.edu.au/projects/unsw-nb15-dataset
- Dataset DOI: https://doi.org/10.26190/5d7ac5b1e8485
- Zenodo mirror: https://doi.org/10.5281/zenodo.10140548

Licence: free for academic research in perpetuity; commercial use requires the authors' agreement (N. Moustafa and J. Slay).

## Loading in training

`ml-service/train_model.py` uses the reformatted Hugging Face mirror:

```python
from datasets import load_dataset
ds = load_dataset("lacg030175/UNSW-NB15", "temporal")
train, test = ds["train"], ds["test"]
```

See `RESEARCH_PAPER_LINKS_AND_TOPIC.md` in the repository root for the complete verified citation list.
