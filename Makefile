.PHONY: artifacts blocks boundary check certificates decompositions lean marked matsumoto matsumoto-boundary-kernel matsumoto-capping-stabilizer matsumoto-cocore matsumoto-core matsumoto-equal-profile matsumoto-extension matsumoto-followup matsumoto-full matsumoto-gpt6 matsumoto-graph matsumoto-infinite matsumoto-kernel matsumoto-nilpotent matsumoto-three matsumoto-total matsumoto-words neighbors python search section5 substitutions wblocks

python:
	uv run pytest

artifacts:
	uv run python -m huang_hurwitz.package_verify

.PHONY: matsumoto-peripheral
.PHONY: matsumoto-two-boundary
.PHONY: matsumoto-zero-sector
.PHONY: matsumoto-section-power
.PHONY: matsumoto-commutator-section
.PHONY: matsumoto-mixed-sections
.PHONY: matsumoto-integral-transport
.PHONY: matsumoto-class-two-collision
.PHONY: matsumoto-framed-collision
.PHONY: matsumoto-degree-three
.PHONY: matsumoto-finite-three
.PHONY: matsumoto-source-presentation
.PHONY: matsumoto-integral-three
.PHONY: matsumoto-marked-abelianization
.PHONY: matsumoto-internal-profile
.PHONY: matsumoto-cyclic-parity
.PHONY: matsumoto-push-kernel matsumoto-push-transport
.PHONY: matsumoto-push-sym2
.PHONY: matsumoto-push-contraction
.PHONY: matsumoto-two-boundary-stabilizer
.PHONY: matsumoto-weighted-push
.PHONY: matsumoto-absorbed-push
.PHONY: matsumoto-brunnian
.PHONY: matsumoto-elliptic-centralizer
.PHONY: matsumoto-centralizer-intersections
.PHONY: matsumoto-marked-normal-form
.PHONY: matsumoto-finiteness
.PHONY: matsumoto-paired-twist
.PHONY: matsumoto-filling
.PHONY: matsumoto-full-monodromy
.PHONY: matsumoto-middle-absorber

matsumoto-middle-absorber:
	uv run python scripts/generate_matsumoto_middle_absorber.py --check
	uv run python -I -S scripts/verify_matsumoto_middle_absorber.py --check

matsumoto-full-monodromy:
	uv run python scripts/generate_matsumoto_full_monodromy.py --check
	uv run python -I -S scripts/verify_matsumoto_full_monodromy.py --check --probe

matsumoto-filling:
	uv run python -I -S scripts/verify_matsumoto_filling.py --check
	uv run python scripts/verify_matsumoto_filling_source.py --check

matsumoto-paired-twist:
	uv run python -I -S scripts/verify_matsumoto_paired_twist.py --check

matsumoto-finiteness:
	uv run python -I -S scripts/verify_matsumoto_finiteness.py --check

matsumoto-marked-normal-form:
	uv run python scripts/verify_matsumoto_marked_normal_form.py --check

matsumoto-centralizer-intersections:
	uv run python scripts/verify_matsumoto_centralizer_intersections.py --check

matsumoto-elliptic-centralizer:
	uv run python -I -S scripts/verify_matsumoto_elliptic_factor_centralizer.py --check

matsumoto-brunnian:
	uv run python scripts/generate_matsumoto_brunnian.py --check
	uv run python scripts/verify_matsumoto_brunnian.py

matsumoto-absorbed-push:
	uv run python scripts/generate_matsumoto_absorbed_push.py --check
	uv run python scripts/verify_matsumoto_absorbed_push.py

matsumoto-weighted-push:
	uv run python scripts/generate_matsumoto_weighted_push.py --check
	uv run python scripts/verify_matsumoto_weighted_push.py

matsumoto-two-boundary-stabilizer:
	uv run python scripts/generate_matsumoto_two_boundary_stabilizer.py --check
	uv run python scripts/verify_matsumoto_two_boundary_stabilizer.py

matsumoto-push-contraction:
	uv run python scripts/generate_matsumoto_push_contraction.py --check
	uv run python scripts/verify_matsumoto_push_contraction.py

matsumoto-push-sym2:
	uv run python scripts/generate_matsumoto_push_sym2.py --check
	uv run python scripts/verify_matsumoto_push_sym2.py

matsumoto-push-kernel:
	uv run python scripts/generate_matsumoto_push_kernel.py --check
	uv run python scripts/verify_matsumoto_push_kernel.py

matsumoto-push-transport:
	uv run python scripts/generate_matsumoto_push_transport.py --check
	uv run python scripts/verify_matsumoto_push_transport.py

matsumoto-cyclic-parity:
	uv run python scripts/generate_matsumoto_cyclic_parity.py --check
	uv run python scripts/verify_matsumoto_cyclic_parity.py

matsumoto-internal-profile:
	uv run python scripts/generate_matsumoto_internal_profile.py --check
	uv run python scripts/verify_matsumoto_internal_profile.py

matsumoto-marked-abelianization:
	uv run python scripts/generate_matsumoto_marked_abelianization.py --check
	uv run python scripts/verify_matsumoto_marked_abelianization.py

matsumoto-integral-three:
	uv run python scripts/generate_matsumoto_integral_three.py --check
	uv run python scripts/verify_matsumoto_integral_three.py

matsumoto-source-presentation:
	uv run python scripts/generate_matsumoto_source_presentation.py --check
	uv run python scripts/verify_matsumoto_source_presentation.py

matsumoto-finite-three:
	uv run python scripts/generate_matsumoto_finite_three.py --check
	uv run python scripts/verify_matsumoto_finite_three.py

matsumoto-degree-three:
	uv run python scripts/generate_matsumoto_degree_three.py --check
	uv run python scripts/verify_matsumoto_degree_three.py

matsumoto-framed-collision:
	uv run python scripts/generate_matsumoto_framed_collision.py --check
	uv run python scripts/verify_matsumoto_framed_collision.py

matsumoto-class-two-collision:
	uv run python scripts/generate_matsumoto_class_two_collision.py --check
	uv run python scripts/verify_matsumoto_class_two_collision.py

matsumoto-integral-transport:
	uv run python scripts/generate_matsumoto_integral_transport.py --check
	uv run python scripts/verify_matsumoto_integral_transport.py

matsumoto-mixed-sections:
	uv run python scripts/generate_matsumoto_mixed_sections.py --check
	uv run python scripts/verify_matsumoto_mixed_sections.py

matsumoto-commutator-section:
	uv run python scripts/generate_matsumoto_commutator_section.py --check
	uv run python scripts/verify_matsumoto_commutator_section.py

matsumoto-section-power:
	uv run python scripts/generate_matsumoto_section_power.py --check
	uv run python scripts/verify_matsumoto_section_power.py

matsumoto-zero-sector:
	uv run python scripts/generate_matsumoto_zero_sector.py --check
	uv run python scripts/verify_matsumoto_zero_sector.py

matsumoto-two-boundary:
	uv run python scripts/generate_matsumoto_two_boundary_homology.py --check
	uv run python scripts/verify_matsumoto_two_boundary_homology.py

section5:
	uv run python scripts/verify_section5.py --check

certificates:
	uv run python scripts/generate_huang_certificates.py --check

search:
	uv run python scripts/run_searches.py --check

neighbors:
	uv run python scripts/run_neighbor_searches.py --check

boundary:
	uv run python scripts/generate_boundary_lift_audit.py --check

marked:
	uv run python scripts/generate_marked_lift_equivalence.py --check

matsumoto:
	uv run python scripts/generate_matsumoto_gluing.py --check

matsumoto-infinite:
	uv run python scripts/generate_matsumoto_infinite.py --check

matsumoto-followup:
	uv run python scripts/generate_matsumoto_followup.py --check
	uv run python scripts/replay_matsumoto_absorption.py

matsumoto-nilpotent:
	uv run python scripts/generate_matsumoto_nilpotent.py --check
	uv run python scripts/verify_matsumoto_nilpotent.py

matsumoto-equal-profile:
	uv run python scripts/generate_matsumoto_equal_profile.py --check
	uv run python scripts/verify_matsumoto_equal_profile.py

matsumoto-graph:
	uv run python scripts/generate_matsumoto_graph.py --check
	uv run python scripts/verify_matsumoto_graph.py

matsumoto-core:
	uv run python scripts/generate_matsumoto_core.py --check
	uv run python scripts/verify_matsumoto_core.py

matsumoto-words:
	uv run python scripts/generate_matsumoto_word_classes.py --check
	uv run python scripts/verify_matsumoto_word_classes.py
	uv run python scripts/replay_matsumoto_words.py

matsumoto-three:
	uv run python scripts/generate_matsumoto_three.py --check
	uv run python scripts/verify_matsumoto_three.py

matsumoto-full:
	uv run python scripts/generate_matsumoto_full.py --check
	uv run python scripts/verify_matsumoto_full.py

matsumoto-boundary-kernel:
	uv run python scripts/generate_matsumoto_boundary_kernel.py --check
	uv run python scripts/verify_matsumoto_boundary_kernel.py

matsumoto-capping-stabilizer:
	uv run python scripts/generate_matsumoto_capping_stabilizer.py --check
	uv run python scripts/verify_matsumoto_capping_stabilizer.py

matsumoto-peripheral:
	uv run python scripts/generate_matsumoto_peripheral.py --check
	uv run python scripts/verify_matsumoto_peripheral.py

matsumoto-total:
	uv run python scripts/generate_matsumoto_total_space.py --check

matsumoto-extension:
	uv run python scripts/generate_matsumoto_extension.py --check

matsumoto-gpt6:
	uv run python scripts/matsumoto_gpt6_independent_check.py --check

matsumoto-cocore:
	uv run python scripts/generate_matsumoto_cocore_certificate.py --check
	uv run python scripts/verify_matsumoto_cocore_certificate.py

matsumoto-kernel:
	uv run python scripts/generate_matsumoto_kernel.py --check

blocks:
	uv run python scripts/generate_published_block_survey.py --check

substitutions:
	uv run python scripts/generate_substitution_transport.py --check

wblocks:
	uv run python scripts/generate_w_block_family.py --check

decompositions:
	uv run python scripts/generate_geometric_decompositions.py --check

lean:
	uv run python scripts/generate_lean_certificate.py --check
	lake build Huang HuangTest

check: matsumoto-integral-three
check: matsumoto-marked-abelianization
check: matsumoto-internal-profile
check: matsumoto-cyclic-parity
check: matsumoto-push-kernel matsumoto-push-transport
check: matsumoto-push-sym2
check: matsumoto-push-contraction
check: matsumoto-two-boundary-stabilizer
check: matsumoto-weighted-push
check: matsumoto-absorbed-push
check: matsumoto-brunnian
check: matsumoto-elliptic-centralizer
check: matsumoto-centralizer-intersections
check: matsumoto-marked-normal-form
check: matsumoto-finiteness
check: matsumoto-paired-twist
check: matsumoto-filling
check: matsumoto-full-monodromy
check: matsumoto-middle-absorber

check: python artifacts section5 certificates search neighbors boundary marked matsumoto matsumoto-infinite matsumoto-followup matsumoto-nilpotent matsumoto-equal-profile matsumoto-graph matsumoto-core matsumoto-words matsumoto-three matsumoto-full matsumoto-boundary-kernel matsumoto-capping-stabilizer matsumoto-peripheral matsumoto-two-boundary matsumoto-zero-sector matsumoto-section-power matsumoto-commutator-section matsumoto-mixed-sections matsumoto-integral-transport matsumoto-class-two-collision matsumoto-framed-collision matsumoto-degree-three matsumoto-finite-three matsumoto-source-presentation matsumoto-total matsumoto-extension matsumoto-kernel matsumoto-gpt6 matsumoto-cocore blocks substitutions wblocks decompositions lean
