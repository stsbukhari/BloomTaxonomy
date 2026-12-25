# HRI-BloomBench-24, May 2026 version

This folder holds the May 2026 version of the dataset, first uploaded to this
repository on 20 May 2026 (commit `ca329d0`) and later replaced at the root by the
June 2026 version (commit `768b2d2`). Nothing at the root has changed.

## Which version is which

| | May 2026 version (this folder) | June 2026 version (repository root) |
|---|---|---|
| File | `HRI_BloomBench24_Dataset_May2026.zip` | `HRI_BloomBench24_Dataset.zip` |
| Rows | 204,000 | 204,000 |
| Unique sentences | 204,000 | 192,949 |
| Columns | 5 (`id`, `sentence`, `label`, `knowledge_dimension`, `cognitive_process`) | 15 (see the main README) |
| First word x KD groups | 205 | 284 |
| Group split (notebook procedure) | 162,340 train / 41,660 test | 156,229 train / 36,720 test |
| Sentences shared with the other version | none | none |

The accompanying paper's **description of the dataset and its split** (204,000
unique sentences, 205 verb x knowledge-dimension groups, 162,340 / 41,660 split)
matches **this May version**.

The paper's **reported model results** (for example DistilBERT at 73.97% accuracy and
71.15% macro-F1) come from the **June version** at the repository root, run with
`HRI_BloomBench24_Benchmark.ipynb` on its 156,229 / 36,720 split.

On this May version every model scores about 100%. The authors' original May runs
of the classical baselines and all seven transformer models scored about 1.00 in
accuracy and macro F1. A check on 25 December 2026 with TF-IDF features and
LinearSVC / Ridge classifiers on the split below gave 0.999 to 1.000 accuracy.
The May version is therefore **not** the source of the reported results.

## Files

- `HRI_BloomBench24_Dataset_May2026.zip`: byte-identical to the zip in commit
  `ca329d0` (SHA-256 `a57ce72b3850f00bc22caf52769fc16060e96da7fd77483dd44c174b4b806abc`).
  It contains `HRI_BloomBench24_Dataset.csv` (SHA-256
  `a27cfecb8fbcf8b2c69ab68cdf972344e7d8a671f7f55f959486e4dc168aadc0`).
- `may2026_split.csv`: `id`, `group` (first word + knowledge dimension) and
  `split` (`train` / `test`) for every row.
- `make_split_may2026.py`: rebuilds `may2026_split.csv` from the CSV.

## The split

The split uses the group-split procedure of cell 14 in
`HRI_BloomBench24_Benchmark.ipynb`: deduplicate, group sentences by first word +
knowledge dimension, and hold out 20% of the groups with numpy seed 42 + attempt,
for up to 40 attempts, stopping at the first draw that puts all 24 labels in the
test set. On the May data no draw does, so the procedure ends at its last attempt
(seed 81): 41 of 205 groups held out, 162,340 train / 41,660 test, and **16 of the
24 labels** in the test set.

```bash
python make_split_may2026.py HRI_BloomBench24_Dataset.csv may2026_split.csv
```
