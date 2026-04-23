"""Regenerate every artifact cited in the paper / presentation from the merged JSONL.

Run after `data/reddit_sample/reddit_sample_comments.jsonl` exists:

    python scripts/refresh_paper_artifacts.py

Pipeline order (each step is independent; re-run individually if desired):
  1. report_corpus_coverage.py      -> results/corpus_coverage.json
  2. reddit_roberta_apd.py          -> results/reddit_roberta_apd.{json,md}
  3. reddit_tfidf_apd.py            -> results/reddit_tfidf_apd.json
  4. reddit_fasttext_apd.py         -> results/reddit_fasttext_apd.json
  5. reddit_drift_diagnostic.py     -> results/reddit_drift_diagnostic.{json,md}
                                      + drift_diagnostic_scatter.png (paper Figure 2)
  6. reddit_umap_all.py             -> results/figures/umap_all_words/*.png
                                      (one per-word UMAP for every lemma clearing the inclusion rule;
                                       presentation slide 8 draws from this folder)
  7. reddit_results_figures.py      -> paper Figure 1 (apd_group_means_by_encoder.png)
                                      plus coverage / frequency / per-word APD plots for the slide deck
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable


def run(args: list[str]) -> None:
    print(">>", " ".join(args))
    subprocess.run(args, check=True, cwd=str(ROOT))


def main() -> None:
    scripts = ROOT / "scripts"
    run([PY, str(scripts / "report_corpus_coverage.py")])
    run([PY, str(scripts / "reddit_roberta_apd.py"), "--min-bin", "20"])
    run([PY, str(scripts / "reddit_tfidf_apd.py")])
    run([PY, str(scripts / "reddit_fasttext_apd.py")])
    run([PY, str(scripts / "reddit_drift_diagnostic.py")])
    run([PY, str(scripts / "reddit_umap_all.py")])
    run([PY, str(scripts / "reddit_results_figures.py")])
    print("Done. Outputs in results/ and results/figures/.")


if __name__ == "__main__":
    main()
