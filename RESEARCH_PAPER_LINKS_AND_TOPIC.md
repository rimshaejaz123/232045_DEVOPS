# Research Paper Links & Topic — Capstone Project

**Student:** Rimsha Ejaz (Roll No. 232045, BSSE-VII-A)
**Status:** Final topic + verified source list, used in `README.md` and `paper/`.

---

## 1. Suggested Paper / Capstone Title

> **SMOTE-Balanced MLP Intrusion Detection and Prevention System Integrated into a Multi-Service DevOps Pipeline on AWS EC2**

Short title: `SMOTE-MLP IDPS on a Multi-Service DevOps Pipeline`

Alternative journal-style title:
> **Reproducible SMOTE-Balanced Multilayer Perceptron Intrusion Detection and Prevention with Containerized CI/CD, AWS EC2 Hosting, and Ansible Configuration Management**

---

## 2. Baseline Paper (mandatory citation)

**N. Moustafa and J. Slay, "UNSW-NB15: A Comprehensive Data Set for Network Intrusion Detection Systems (UNSW-NB15 Network Data Set)," in *2015 Military Communications and Information Systems Conference (MilCIS)*, Canberra, ACT, Australia, 2015, pp. 1–6. DOI: `10.1109/MilCIS.2015.7348942`.**

| Resource | Verified link |
|---|---|
| DOI (canonical) | https://doi.org/10.1109/MilCIS.2015.7348942 |
| IEEE Xplore record | https://ieeexplore.ieee.org/document/7348942 |
| ResearchGate publication page | https://www.researchgate.net/publication/287330529_UNSW-NB15_a_comprehensive_data_set_for_network_intrusion_detection_systems_UNSW-NB15_network_data_set |
| ResearchGate full-text PDF | https://www.researchgate.net/profile/Nour-Moustafa/publication/287330529_UNSW-NB15_a_comprehensive_data_set_for_network_intrusion_detection_systems_UNSW-NB15_network_data_set/links/567bf71708ae051f9ae029b6/UNSW-NB15-a-comprehensive-data-set-for-network-intrusion-detection-systems-UNSW-NB15-network-data-set.pdf |
| SciRP citation record | https://www.scirp.org/reference/referencespapers?referenceid=3784320 |
| Semantic Scholar record | https://www.semanticscholar.org/paper/UNSW-NB15:-a-comprehensive-data-set-for-network-Moustafa-Slay/0e7af8e91b8cb2cea1164be5ac5d280b0d12c153 |

```bibtex
@inproceedings{moustafa2015unswnb15,
  title     = {UNSW-NB15: A Comprehensive Data Set for Network Intrusion Detection Systems
               (UNSW-NB15 Network Data Set)},
  author    = {Moustafa, Nour and Slay, Jill},
  booktitle = {2015 Military Communications and Information Systems Conference (MilCIS)},
  year      = {2015},
  pages     = {1--6},
  address   = {Canberra, ACT, Australia},
  publisher = {IEEE},
  doi       = {10.1109/MilCIS.2015.7348942}
}
```

---

## 3. Official UNSW-NB15 Dataset & Required Dataset Citations

### 3.1 Official dataset page (primary source — link this in the README)

| Resource | Verified link |
|---|---|
| **Official UNSW research project page** | https://research.unsw.edu.au/projects/unsw-nb15-dataset |
| Direct source-file download (UNSW SharePoint) | https://unsw-my.sharepoint.com/:f:/g/personal/z5025758_ad_unsw_edu_au/EnuQZZn3XuNBjgfcUu4DIVMBLCHyoLHqOswirpOQifr1ag?e=gKWkLS |
| UNSWorks dataset record + DOI | https://unsworks.unsw.edu.au/entities/dataset/4dc0e35c-6196-4c9d-945a-c50b981e5955 · https://doi.org/10.26190/5d7ac5b1e8485 |
| IEEE DataPort copy | https://doi.org/10.21227/8vf7-s525 |
| Zenodo mirror (four CSVs, 586.4 MB) | https://doi.org/10.5281/zenodo.10140548 |
| Legacy ADFA dataset page | https://unsw.adfa.edu.au/australian-centre-for-cyber-security/cybersecurity/ADFA-NB15-Datasets/ |
| **Hugging Face loader used in code** | https://huggingface.co/datasets/lacg030175/UNSW-NB15 (configuration `temporal`) |

**Dataset facts:** 2,540,044 total records in four CSVs; standard partition
175,341 train / 82,332 test; 49 features plus label; nine attack families in
the original data; IXIA PerfectStorm generation, 100 GB pcaps, Argus + Bro-IDS
feature extraction. Licence: free for academic research in perpetuity;
commercial use requires author agreement.

### 3.2 The five citations the official page requires

1. **Moustafa, N. and Slay, J. (2015)**, "UNSW-NB15: A Comprehensive Data Set for Network Intrusion Detection Systems," *MilCIS 2015*, pp. 1–6. DOI 10.1109/MilCIS.2015.7348942.
2. **Moustafa, N. and Slay, J. (2016)**, "The Evaluation of Network Anomaly Detection Systems: Statistical Analysis of the UNSW-NB15 Data Set and the Comparison with the KDD99 Data Set," *Information Security Journal: A Global Perspective*, 25(1), pp. 18–31. https://doi.org/10.1080/19393555.2015.1125974
3. **Moustafa, N., Creech, G. and Slay, J. (2017)**, "Novel Geometric Area Analysis Technique for Anomaly Detection Using Trapezoidal Area Estimation on Large-Scale Networks," *IEEE Transactions on Big Data*. https://doi.org/10.1109/TBDATA.2017.2715166
4. **Moustafa, N. et al. (2017)**, "Big Data Analytics for Intrusion Detection System: Statistical Decision-Making Using Finite Dirichlet Mixture Models," in *Data Analytics and Decision Support for Cybersecurity*, Springer, Cham, pp. 127–156. https://doi.org/10.1007/978-3-319-59439-2_5
5. **Moustafa, N. (2017)**, *Designing an Online and Reliable Statistical Anomaly Detection Framework for Dealing with Large High-Speed Network Traffic*, PhD thesis, UNSW Canberra. http://unsworks.unsw.edu.au/fapi/datastream/unsworks:47438/SOURCE02?view=true

**Exam tip:** Cite at least #1 in the paper and README, and list #1–#5 in the
`References` section. The official page states users "have to cite the above
five papers."

---

## 4. Supporting Context Papers

### 4.1 Dataset analysis — class imbalance and overlap

**Z. Zoghi and G. Serpen, "UNSW-NB15 Computer Security Dataset: Analysis through Visualization," *arXiv:2101.05067*, 2021.**

- Abstract: https://arxiv.org/abs/2101.05067
- **PDF:** https://arxiv.org/pdf/2101.05067
- DOI: https://doi.org/10.48550/arXiv.2101.05067

Direct justification for **SMOTE**: reports class imbalance (~87% Normal,
Worms ≈ 0.007%) and class overlap as the two major defects of UNSW-NB15.

```bibtex
@misc{zoghi2021unsw,
  title         = {UNSW-NB15 Computer Security Dataset: Analysis through Visualization},
  author        = {Zoghi, Zeinab and Serpen, Gursel},
  year          = {2021}, eprint = {2101.05067},
  archivePrefix = {arXiv}, primaryClass = {cs.CR},
  doi           = {10.48550/arXiv.2101.05067}
}
```

### 4.2 Open-access ML benchmark

**S. More, M. Idrissi, H. Mahmoud and A. T. Asyhari, "Enhanced Intrusion Detection Systems Performance with UNSW-NB15 Data Analysis," *Algorithms*, 17(2), 64, 2024.**

- Article: https://www.mdpi.com/1999-4893/17/2/64
- **PDF:** https://www.mdpi.com/1999-4893/17/2/64/pdf
- DOI: https://doi.org/10.3390/a17020064

Best random-forest F1 = 97.80%, accuracy = 98.63%, false-alarm rate = 1.36%.

```bibtex
@article{more2024enhanced,
  title   = {Enhanced Intrusion Detection Systems Performance with UNSW-NB15 Data Analysis},
  author  = {More, Shweta and Idrissi, Moad and Mahmoud, Haitham and Asyhari, A. Taufiq},
  journal = {Algorithms}, year = {2024}, volume = {17}, number = {2}, pages = {64},
  doi     = {10.3390/a17020064}
}
```

### 4.3 Optional extra supporting references

- **SMOTE on UNSW-NB15 / KDD-99 alternative:** https://arxiv.org/abs/1811.05372
- **SMOTE + MLP comparator (accuracy ≈ 79.59%, F1 ≈ 80.10%):** https://peerj.com/articles/cs-1580
- **Feature analysis for ML-based IDS:** https://arxiv.org/html/2108.12722v2

---

## 5. Full Details of the Topic

### 5.1 Problem statement
UNSW-NB15 is heavily imbalanced across attack categories. A classifier trained
without balancing biases toward majority traffic and under-detects minority
attacks. Meanwhile, research models remain isolated notebooks, rarely shipped
as reproducible, automated, cloud-hosted prevention systems. This project turns
a SMOTE-balanced MLP into a containerized, CI-gated, publicly deployed IDPS with
a PHP API tier, Angular UI, AWS EC2 hosting and Ansible automation.

### 5.2 Dataset context
- Official UNSW-NB15: 2,540,044 records / four CSVs; 175,341 train + 82,332 test.
- Local loader: `load_dataset("lacg030175/UNSW-NB15", "temporal")`.
- Features: 23 numeric + 3 categorical (`proto`, `service`, `state`).
- Target: 6 classes — Normal, Generic, Exploits, Fuzzers, DoS, Reconnaissance;
  rare classes Analysis, Backdoor, Shellcode, Worms excluded.
- Only a documented sample subset is committed (`dataset/sample_inputs.csv`);
  full data is downloaded from the official source.

### 5.3 Novel / engineering contribution
1. **ML + prevention:** imputation + scaling + one-hot → SMOTE inside
   `imblearn.Pipeline` (fit only) → `MLPClassifier(128,128, relu, adam)` exported
   as `model_bundle.joblib`. Flask returns `prediction`, `confidence`,
   probabilities, `blocked`, and `action` (Traffic Allowed / Traffic Blocked).
2. **Multi-tier architecture:** PHP/Composer API tier calling the Python ML
   service over a custom Docker bridge network; Angular consuming PHP REST.
3. **DevOps & reproducibility:** independent backend/frontend CI, combined
   `integration-e2e.yml` gate, single-command Compose, AWS EC2 deployment with
   least-privilege Security Group, idempotent Ansible playbook, LaTeX
   manuscript with a reproducibility section.

**Academic wording note:** Present the SMOTE-balanced MLP + prevention layer as
the *research* contribution and the DevOps pipeline as the *systems*
contribution — do not claim the pipeline is a novel ML algorithm.

### 5.4 Current empirical results — report honestly
Saved bundle is from an **interrupted training run**. Label these as
**current / interrupted-run metrics**, not final:

| Metric | Current (interrupted run) |
|---|---|
| Accuracy | 0.6990 |
| Weighted F1 | 0.7326 |
| Macro F1 | 0.6307 |

Rerun `python ml-service/train_model.py` to completion before publication.
Note: the HF `temporal` config exposes train/validation/test (≈175k/41k/41k)
while the official test set is 82,332 — confirm which split `ds["test"]`
resolves to before stating the evaluation size.

---

## 6. End-to-End Scope (module status)

| Module (20% each) | Deliverable | Status in this Desktop project |
|---|---|---|
| 1 — Git & separate CI | PHP tier, Angular, branching, backend-ci.yml, frontend-ci.yml | ✅ implemented |
| 2 — Docker & Compose | Separate Dockerfiles + .dockerignore, semantic tags, .env.example, custom bridge network | ✅ implemented |
| 3 — Integration & E2E | PHP↔ML REST over Docker network, CORS, user/result flows, integration-e2e.yml | ✅ implemented |
| 4 — AWS EC2 | Ubuntu EC2, SSH keypair, Docker+Compose, Security Group, public URL/IP | 📄 documented in `docs/`; fill in your live instance details |
| 5 — Ansible & paper | inventory.ini, install_monitoring.yml, LaTeX source + compiled PDF | ✅ implemented |

---

## 7. Ready-to-paste README section

```markdown
## 1. Research Contribution & Dataset
**Title:** SMOTE-Balanced MLP Intrusion Detection and Prevention System Integrated into a
Multi-Service DevOps Pipeline on AWS EC2
**Problem:** UNSW-NB15 is heavily imbalanced across attack categories, and standalone ML
notebooks rarely ship as reproducible, automated, cloud-hosted prevention systems.
**Baseline:** N. Moustafa and J. Slay, "UNSW-NB15: A Comprehensive Data Set for Network
Intrusion Detection Systems," MilCIS 2015, doi:10.1109/MilCIS.2015.7348942.
**Dataset:** Official UNSW-NB15 page (2,540,044 records; 175,341 train / 82,332 test;
49 features). Locally loaded via lacg030175/UNSW-NB15 (temporal) using 23 numeric + 3
categorical features and 6 classes (Normal, Generic, Exploits, Fuzzers, DoS,
Reconnaissance).
**Method:** median imputation + standard scaling + one-hot encoding → SMOTE (training only)
→ MLPClassifier(128,128, relu, adam), exported as model_bundle.joblib. The inference API
adds a prevention gate returning prediction, blocked, and action.
**Why SMOTE:** Zoghi & Serpen (arXiv:2101.05067) identify class imbalance and overlap as the
two main defects of UNSW-NB15. ML context: More et al., Algorithms 2024, 17(2), 64.
**Current metrics (interrupted run — not final):** accuracy 0.6990, weighted F1 0.7326,
macro F1 0.6307. Retrain cleanly before publication.
```
