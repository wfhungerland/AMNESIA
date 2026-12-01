#!/usr/bin/env bash
# Runs all analyses after `bash data/fetch.sh`. Call from the package root: bash data/run_all.sh
# The Hansard scripts download the Historic Hansard pages on first run and take several hours.
set -euo pipefail
cd "$(dirname "$0")/.."
run() { echo ">> $1"; python3 "data/$1" "${@:2}"; }
# Core datasets (DS1 events from milestones and responses; DS2-DS5 from raw files)
run build.py
# British parliamentary attention (Appendix E, F; Table 4 panel A)
run hansard_salience.py; run hansard_competition.py; run hansard_sectors.py; run hansard_usa.py; run hansard_phrases.py
run hansard_japan.py 1920 1939
# Trade: third markets, export milestones, registers (Appendices B, D, G)
run third_markets.py; run third_markets_1930s.py; run comtrade_milestones.py
run registers_ttbd.py; run registers_product_displacement.py
# Population of manufacturing groups, panel, weights (Table 3, Appendix D)
run population_test.py; run population_panel.py; run population_employment.py
# Congressional Record (Table 4 panel B, Appendix I)
run crec_salience.py; run crec_sectors.py; run crec_controls.py
run crecb_salience.py; run crecb_korea.py; run crecb_share.py; run crecb_controls.py; run sector_prior.py; run coder2_models.py
run crecb_days_boot.py; run crecb_petitioners.py
# Further cases, alignment, conditionality (Appendices G, H)
run cases_test.py; run geopolitics.py; run conditionality.py
run register_recode.py
run robust_broad.py; run robust_measure.py; run robust_form.py; run robust_disadvantage.py
run robust_wild.py; run robust_homemarket.py; run robust_adjustment.py; run cases_breadth_overlap.py
python3 data/register_sweep_textiles_check.py data/population_panel.csv > data/register_sweep_textiles_check.txt
python3 data/register_sweep_selection.py data/population_panel.csv > data/register_sweep_selection.txt
# Sequence and business-cycle tests (Section 4, Appendix C)
run tests_sequence.py; run tests_cycle.py
run tests_initiation.py; run tests_robust_timing.py
run tests_timing_sample.py; run tests_hansard_breaks.py; run hansard_motives.py; run crec_strategic.py
# European register (Section 6, Appendix M); raw data: eu_cellar_fetch.py, eu_comtrade_fetch.py, eu_comtrade_imports_fetch.py
run eu_population.py; run eu_tests.py
run eu_intra.py; run eu_membership.py; run eu_rule1993.py; run pooled_tests.py
# Figures
python3 manuscript/figures/fig_story.py; python3 manuscript/figures/fig_e1.py; python3 manuscript/figures/fig_e2_crec.py
