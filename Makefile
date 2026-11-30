setup: ; bash scripts/setup_env.sh
test: ; python3 -m pytest -q tests
quick: ; python3 run_all.py --mode quick
verify: ; python3 scripts/verify_state.py
