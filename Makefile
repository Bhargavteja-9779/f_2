setup: ; bash scripts/setup_env.sh
test: ; python3 -m pytest -q tests
quick: ; python3 run_all.py --mode quick
verify: ; python3 scripts/verify_state.py
# regenerate every table, figure and manuscript number from the committed per-seed results (no re-training, no test access)
analysis:
	python3 scripts/summarise_runs.py results/runs_v2 results/raw_results_v2.csv
	python3 scripts/statistics_v2.py
	python3 scripts/posthoc_v2.py
	python3 scripts/audit_rq1.py
	python3 scripts/mechanism_censoring.py
	for p in ci cost subgroups; do python3 scripts/extra_analyses.py --part $$p; done
	for m in aft_xgb aft_hier; do python3 scripts/extra_analyses.py --part errors --method $$m; python3 scripts/extra_analyses.py --part shap --method $$m; done
	python3 scripts/extra_analyses.py --part predcost
	python3 scripts/a7_main_tables.py
paper:
	python3 scripts/make_tables.py
	python3 scripts/make_figures.py
	python3 scripts/collect_values.py
	python3 scripts/render_manuscript.py
	python3 scripts/check_numbers.py
	python3 scripts/check_numbers.py manuscript/rendered/supplementary_marked.md manuscript/rendered/supplementary.md
	python3 scripts/style_lint.py manuscript/rendered/manuscript.md
	-python3 scripts/similarity_check.py manuscript/rendered/manuscript.md > REVIEW/similarity_report.md
	node manuscript/build/build_docx.js
	cd manuscript && soffice --headless --convert-to pdf Final_Manuscript.docx && soffice --headless --convert-to pdf Supplementary_Material.docx
