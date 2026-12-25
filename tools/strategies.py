"""The 165 training strategies of spectraMR 1.4.1 by short name, grouped for the animation. The first five are shown.

The groups are ours, not the package's. To compare the names with an installed spectramr:  python tools/strategies.py
"""

FAMILIES = [
    ("Reconstruction", "Turn k-space into images", """reconstruction physics_driven pma_varnet pnp low_rank_sparse
        pinn volumetric multi guided_sr geomamba_ulf hssc slice_to_volume phase_contrast_recon noncartesian_recon
        classical_kspace_recon concomitant_aware_recon girf_aware sparse_frame adaptive_sfc_hssc cortical_conformal_recon
        cortical_conformal_fmri_recon spatiotemporal_adaptive_sfc_recon universal_reconstruction multi_acquisition
        trajectory_recon field_probe_coupled synthetic_pathology_aug vf_admm virtual_fiducial"""),
    ("Adversarial", "A second network judges the first", """gan cyclegan stargan_v2 cut cycle_bloch progressive_gan
        heteroscedastic_gan beta_vae_gan cycle_bloch_digital_twin field_cocycle"""),
    ("Diffusion", "Learn to undo a corruption", """diffusion edm graph_cold_diffusion ambient_diffusion bloch_manifold_dps
        disentangled_diffusion field_cold_diffusion field_guided_diffusion ulf_dps generative_refiner x_diffusion
        levy_diffusion cascaded_diffusion noise_adaptive_score spin_sde cross_contrast_kspace_diffusion
        complex_kspace_diffusion score_field_tomography riemannian_bloch_diffusion conformal_diffusion_recon
        teichmuller_cold_diffusion riemannian_dfc_diffusion hrf_manifold_diffusion riemannian_mrf_diffusion twin_dps
        vf_consistency_distillation"""),
    ("Flows and bridges", "Move one distribution onto another", """flow_matching rectified_flow i2sb stochastic_interpolants
        bloch_schrodinger_bridge field_flow field_bridge doob_bridge brenier_synthesis mccann_field_path
        fisher_rao_geodesic generative"""),
    ("Latent and implicit", "Compress the image into a code", """vae vqvae disentangled_vae kspace_inr recoverability_vib
        disentangled dispersion_bloch_ae bloch_bottleneck coord_kspace_gen field_conditioned_inr diff_siren"""),
    ("Self-supervised", "Train without a full scan", """ssdu n2n equivariant_imaging mae jepa contrastive dino masked dtn2s
        multi_contrast_contrastive physics_equivariant_ssl bloch_consistent_denoising ib_vf"""),
    ("Adapt and protect", "Adapt to new sites, resist attacks", """federated ttt meta_learning domain_adaptation
        certified_robustness motion_meta test_time_optimization spectra_tta ulf_redegrad_tta federated_dp_conformal
        adversarial_robustness distillation privileged_learning"""),
    ("Field strength", "Translate between scanner fields", """cross_field_translation field_fno koopman_field lora_modulation
        ulf_map heteroscedastic_ulf monotone_field quality_matching steerable_synthesis confluence scattering_besov
        cartoon_texture_safe field_wiener xfield_fm bloch_field bloch_synth bloch_equivariant_translation operator_id_bch
        paired_synthesis corruption_calibration data_efficiency_harness"""),
    ("Quantitative maps", "Fit the physics of the signal", """multi_param_mapping qsm_pipeline perfusion_kinetic
        mrs_quantification phase_contrast_flow calibrated_qmap padnet multi_echo_b0_fit inverse_bloch_phase
        qspace_diffusion spatiotemporal_mrf_recon conformal_mrf_dictless_recon cross_scanner_mrf_harmonisation"""),
    ("Acquisition and motion", "Learn how to scan, too", """loupe pilot bald mri_slam beltrami_motion_correction
        acq_hypernetwork scas ib_active_acquisition hamiltonian_acquisition crlb_mrf_pulse_design diffeomorphic_recon
        beltrami_epi_distortion b0_mapping se3_equivariant_navigator hardware_warp_calibration calibration
        validation_badge"""),
]
FAMILIES = [(name, says, names.split()) for name, says, names in FAMILIES]
TOTAL = sum(len(names) for _, _, names in FAMILIES)

if __name__ == "__main__":
    from spectramr.infrastructure.training.strategy_factory import TrainingStrategyFactory

    paths = TrainingStrategyFactory.STRATEGY_CLASS_PATHS
    names = [n for _, _, group in FAMILIES for n in group]
    unknown = [n for n in names if n not in paths]
    shown = {paths[n] for n in names if n in paths}
    missing = [n for n, p in paths.items() if p not in shown]
    print(f"{len(names)} names, {len(set(names))} different, {len(set(paths.values()))} strategies in the package")
    print("unknown:", unknown, "missing:", missing)
