"""The 110 reconstruction methods of spectramr_io 0.1.0, grouped for the animation. The groups are ours.

To compare the names with an installed spectramr_io:  python tools/solver_names.py
"""

SOLVERS = [
    ("Parallel imaging", "Unfold the image with several coils", """cg_sense grappa spirit sense_unfold slice_grappa
        sms_sense homodyne zero_filled lsqr_sense pcg_sense constrained_sense grappa_gfactor grog pruno spirit_pocs vcc
        vcc_maps pocs_pf"""),
    ("Sparse", "Prefer the simplest image that fits", """l1_wavelet tv_sense_pdhg tgv_sense_pdhg condat_vu_tv
        split_bregman_tv l1_spirit irls nlcg l1_image tv_sense_admm pogm_l1_wavelet joint_l1_wavelet pc_cd_sparse iht
        complex_difference"""),
    ("Low rank", "Use what repeats in the data", """llr nuclear l_plus_s loraks sake mussels giraf mppca ac_loraks cadzow
        clear kt_slr hsvd"""),
    ("Dynamic", "Share information across time", """grasp xd_grasp kt_focuss kt_blast kt_pca subspace_cg temporal_fft storm
        storm_nufft"""),
    ("Spirals, spokes and EPI", "Handle k-space off the grid", """gridding cg_sense_nufft l1_wavelet_nufft cg_sense_b0
        conjugate_phase epi_ghost muse blip l1_image_nufft"""),
    ("Image and coils together", "No separate coil maps needed", "nlinv enlive jsense nlinv_temporal"),
    ("Fields and phase", "Map B0, B1, phase and tissue iron", """medi qsm_tv vsharp pdf unwrap_ls ideal
        b1_bloch_siegert pc_velocity qsm_tkd qsm_l2 b0_tikhonov unwrap_ls_3d pc_unwrap pc_background pc_background_3d
        b0_two_echo b0_multi_echo dixon_two_point b1_dam b1_afi r2star_b0_lm"""),
    ("Tissue maps", "Fit T1, T2, diffusion and perfusion", """t1_vfa t1_mp2rage t2_loglin mrf_match dti_wls ivim_lm
        tofts_lm amares linfit adc_loglin t1_ir r2star_varpro t1_vfa_lm ivim_segmented tofts_linear gamma_variate_fit
        dsc_svd despot2 irgnm_t1 bssfp_planet mrf_match_svd"""),
]
SOLVERS = [(name, says, names.split()) for name, says, names in SOLVERS]

if __name__ == "__main__":
    from spectramr_io import solvers

    ours, theirs = [n for _, _, group in SOLVERS for n in group], solvers.list_solvers()
    print(len(ours), "names,", len(theirs), "in the package; different:", sorted(set(ours) ^ set(theirs)))
