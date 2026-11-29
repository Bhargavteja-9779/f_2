#!/usr/bin/env python3
"""Check that every step marked complete in STATE/state.json has its expected outputs."""
import json, sys, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED = {
    "C.1": ["MASTER_PROMPT.md", "CLAUDE.md", "STATE/state.json", "STATE/project.json", "STATE/HANDOFF.md"],
    "D.1-D.5": ["journal_selection/journal_comparison.md", "journal_selection/journal_verification.md",
                "journal_selection/selected_journal.md", "journal_selection/timeline_samples/*.csv"],
    "D.6": ["journal_selection/author_guidelines.md"],
    "E.1": ["literature/search_log.csv"],
    "E.2-E.3": ["literature/candidates.md", "STATE/siblings.md"],
    "E.4": ["literature/matrix.csv"],
    "E.5": ["literature/novelty_map.md"],
    "E.6.1-2": ["benchmark/reference_set.csv", "benchmark/rubric_scores.csv"],
    "E.6.3-4": ["benchmark/our_scores.csv", "benchmark/benchmark_report_v*.md"],
    "F.2": ["experiments/PREREGISTRATION.md"],
    "F.3": ["data/DATASETS.md"],
    "F.4": ["data/LEAKAGE_AUDIT.md"],
    "G.impl": ["run_all.py", "requirements.txt", "tests"],
    "G.exp": ["results/raw_results.csv", "results/statistics.json"],
    "H": ["figures", "tables"],
    "manuscript": ["manuscript/Final_Manuscript.docx"],
}
def main():
    st = json.load(open(os.path.join(ROOT, "STATE/state.json")))
    bad = 0
    for step in st.get("completed_steps", []):
        for pat in EXPECTED.get(step, []):
            if not glob.glob(os.path.join(ROOT, pat)):
                print(f"MISSING for step {step}: {pat}"); bad += 1
    print("verify_state: OK" if bad == 0 else f"verify_state: {bad} problems")
    return 1 if bad else 0
if __name__ == "__main__":
    sys.exit(main())
