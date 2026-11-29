CXX      := g++
CXXFLAGS := -O3 -std=c++17 -Wall -Wextra -Wno-unused-variable -Wno-unused-but-set-variable -Wno-unused-parameter

SRCS := \
	sim/e7_radial.cpp \
	sim/e7_two_body.cpp \
	sim/c1_light_metric.cpp \
	sim/c2_rotation_fd.cpp \
	sim/c3_emergent_spin2.cpp \
	sim/d1_entanglement_geometry.cpp \
	sim/d2_phase_d_e_benchmark.cpp \
	sim/e1_bmv_entanglement.cpp \
	sim/e2_poisson_causal_network.cpp \
	sim/f1_sorkin_entanglement.cpp \
	sim/f2_everpresent_lambda.cpp \
	sim/g1_everpresent_rev.cpp \
	sim/g2_bmv_feasibility.cpp \
	sim/h1_curved_sj_bd.cpp \
	sim/h2_gquest_interferometer.cpp \
	sim/i0_medium_challenge.cpp \
	sim/i1_curved_mutual_info_and_defects.cpp \
	sim/i2_bmv_stern_gerlach.cpp

BINS := $(SRCS:.cpp=)

# Fast subset (~14 seconds total) for quick smoke verification
FAST_BINS := \
	sim/c3_emergent_spin2 \
	sim/d2_phase_d_e_benchmark \
	sim/e1_bmv_entanglement \
	sim/g2_bmv_feasibility \
	sim/h2_gquest_interferometer \
	sim/i0_medium_challenge \
	sim/i2_bmv_stern_gerlach

.PHONY: all fast test verify n3-sweep replay-f1-h1-i1 replay-check stage0-verify figures clean help

help:
	@echo "Hipoteza dinamickog prostora — Reproducible C++17 Research Suite (Phases A-I2) & Stage 0"
	@echo "  make all             Compile all 18 diagnostic simulations + verify_regressions + n3_mutual_info_sweep + replay"
	@echo "  make verify          Compile & run fast standalone cross-check assertions (exits nonzero on failure)"
	@echo "  make n3-sweep        Run full 114-realization N3 sweep (N=140..560) and regenerate CSV/JSON data"
	@echo "  make replay-f1-h1-i1 Regenerate Issue #7 F1/H1/I1 replay data (primary observables at setprecision(17))"
	@echo "  make replay-check    Run fail-closed Issue #7 replay regression suite (--check + --self-test-boundaries + --self-test-fail)"
	@echo "  make stage0-verify   Verify FROZEN v0.2 J2 fixture manifest & 1-byte corruption negative test (python3 & -O)"
	@echo "  make fast            Compile & run fast diagnostic subset (~14 s)"
	@echo "  make test            Compile & run ALL 18 diagnostic simulations end-to-end (~3-4 min)"
	@echo "  make figures         Regenerate all 8 publication-grade SVG figures in figures/"
	@echo "  make clean           Remove compiled binaries"

all: $(BINS) sim/verify_regressions sim/n3_mutual_info_sweep sim/replay_f1_h1_i1_fixed_tqli
	@echo "Successfully compiled all 18 diagnostic simulations, verify_regressions, n3_mutual_info_sweep, and replay_f1_h1_i1_fixed_tqli."

sim/%: sim/%.cpp
	$(CXX) $(CXXFLAGS) $< -o $@

verify: sim/verify_regressions
	./sim/verify_regressions

n3-sweep: sim/n3_mutual_info_sweep
	./sim/n3_mutual_info_sweep

replay-f1-h1-i1: sim/replay_f1_h1_i1_fixed_tqli
	./sim/replay_f1_h1_i1_fixed_tqli

replay-check: sim/replay_f1_h1_i1_fixed_tqli
	./sim/replay_f1_h1_i1_fixed_tqli --check --no-write
	./sim/replay_f1_h1_i1_fixed_tqli --self-test-boundaries
	@./sim/replay_f1_h1_i1_fixed_tqli --self-test-fail; rc=$$?; \
	if [ $$rc -eq 1 ]; then \
		echo "[PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required."; \
	else \
		echo "[ERROR] --self-test-fail exited with unexpected status $$rc (expected 1)!"; exit 1; \
	fi

stage0-verify:
	python3 benchmarks/j2/generate_fixtures.py --verify
	python3 -O benchmarks/j2/generate_fixtures.py --verify
	python3 benchmarks/j2/generate_fixtures.py --self-test-corrupt
	python3 -O benchmarks/j2/generate_fixtures.py --self-test-corrupt

fast: $(FAST_BINS)
	@for b in $(FAST_BINS); do \
		echo "================================================================"; \
		echo "RUNNING $$b"; \
		echo "================================================================"; \
		./$$b || exit 1; \
	done

test: $(BINS)
	@for b in $(BINS); do \
		echo "================================================================"; \
		echo "RUNNING $$b"; \
		echo "================================================================"; \
		./$$b || exit 1; \
	done

figures:
	python3 scripts/generate_figures.py

clean:
	rm -f $(BINS) sim/verify_regressions sim/n3_mutual_info_sweep sim/replay_f1_h1_i1_fixed_tqli
