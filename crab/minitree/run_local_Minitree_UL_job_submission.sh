#Example usage:

###############################

# for proessing UL2018 only sample processing: (MC and Data)
# python3 -u local_Minitree_UL_job_submission.py -y UL2018 -l mu -r 2J1T1 --processing &> Mintree_processing_mu_2J1T1_UL2018_MC_processing.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2018 -l mu -r 2J1T1 -data --processing &> Mintree_processing_mu_2J1T1_UL2018_data_processing.out

# for particular channel processing:(MC and Data)
# python3 -u local_Minitree_UL_job_submission.py -y UL2018 -l mu -r 2J1T1 --processing --channel ttbar_SemiLeptonic ttbar_FullyLeptonic &> Mintree_processing_mu_2J1T1_UL2018_MC_processing.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2018 -l mu -r 2J1T1 -data --processing --channel Run2018A_mu &> Mintree_processing_mu_2J1T1_UL2018_data_processing.out


# for proessing UL2018 only hadd processed files: (MC and Data)
# python3 -u local_Minitree_UL_job_submission.py -y UL2018 -l mu -r 2J1T1 --hadd #&> Mintree_processing_mu_2J1T1_UL2018_MC_hadd.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2018 -l mu -r 2J1T1 -data --hadd #&> Mintree_processing_mu_2J1T1_UL2018_data_hadd.out

# for particular channel only hadd processed files:(MC and Data)
# python3 -u local_Minitree_UL_job_submission.py -y UL2018 -l mu -r 2J1T1 --hadd --channel ttbar_SemiLeptonic ttbar_FullyLeptonic &> Mintree_processing_mu_2J1T1_UL2018_MC_hadd.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2018 -l mu -r 2J1T1 -data --hadd --channel Run2018A_mu &> Mintree_processing_mu_2J1T1_UL2018_data_hadd.out

# Exclude ttbar samples from only hadd processed files:(MC only)
# python3 -u local_Minitree_UL_job_submission.py -y UL2018 -l mu -r 2J1T1 --hadd --exclude_ttbar_fromhadd &> Mintree_processing_mu_2J1T1_UL2018_MC_hadd_exclude_ttbar.out

# check file processing faild jobs (MC and Dtata)
# you can skip --run_missing flag just to print the missing files and rerun commands for failed jobs
# python3 -u check_local_pooljob_status_V2.py -d /nfs/home/common/RUN2_UL/Minitree_trial/EIGHTEEN/2J1T1/ -s Mc_Nomi -l mu --run_missing
# python3 -u check_local_pooljob_status_V2.py -d /nfs/home/common/RUN2_UL/Minitree_trial/EIGHTEEN/2J1T1/ -l mu  --data --run_missing
##############################

## UL2017

# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 2J1T1 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_el_2J1T1_UL2017_data.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 2J1T1 -data --processing --hadd-j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_mu_2J1T1_UL2017_data.out

# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 2J1T0 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_el_2J1T0_UL2017_data.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 2J1T0 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_mu_2J1T0_UL2017_data.out

# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 2J0T1 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_el_2J0T1_UL2017_data_process_hadd.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 2J0T1 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_mu_2J0T1_UL2017_data_process_hadd.out

# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 2J0T0 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_el_2J0T0_UL2017_data_process_hadd.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 2J0T0 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_mu_2J0T0_UL2017_data_process_hadd.out

# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 3J1T1 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_el_3J1T1_UL2017_data_process_hadd.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 3J1T1 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_mu_3J1T1_UL2017_data_process_hadd.out

# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 3J1T0 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_el_3J1T0_UL2017_data_process_hadd.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 3J1T0 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_mu_3J1T0_UL2017_data_process_hadd.out

# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 3J2T1 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_el_3J2T1_UL2017_data_process_hadd.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 3J2T1 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_mu_3J2T1_UL2017_data_process_hadd.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 3J2T0 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_el_3J2T0_UL2017_data_process_hadd.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 3J2T0 -data --processing --hadd -j 60 -i /feynman/home/dphp/mk277705/work/top/Tree_crab_jvm/ -o /feynman/home/dphp/mk277705/work/top/MinitreeTree_raw/ &> Mintree_processing_mu_3J2T0_UL2017_data_process_hadd.out

# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 2J1T1 --exclude_ttbar_fromhadd --hadd -j 30 -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/MinitreeTree_crab_raw/ &> Mintree_processing_el_2J1T1_UL2017_MC_hadd.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 2J1T0 --exclude_ttbar_fromhadd --hadd -j 30 -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/MinitreeTree_crab_raw/ &> Mintree_processing_el_2J1T0_UL2017_MC_hadd.out

# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 2J1T1 --exclude_ttbar_fromhadd --hadd -j 30 -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/MinitreeTree_crab_raw/ &> Mintree_processing_mu_2J1T1_UL2017_MC_hadd.out
# python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 2J1T0 --exclude_ttbar_fromhadd --processing --hadd -j 30 -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/MinitreeTree_crab_raw/ &> Mintree_processing_mu_2J1T0_UL2017_MC_processing_hadd.out


## UL2016prevfp

## ULpostVFP
python3 -u local_Minitree_UL_job_submission.py -y UL2016postVFP -l el -r 2J1T1 --processing --exclude_ttbar_fromhadd --hadd -j 15 -i /nfs/home/common/RUN2_UL/Tree_crab_jvm/ -o /nfs/home/common/RUN2_UL/MinitreeTree_raw/ &> Mintree_MC_processing_haddnonttbar_el_2J1T1_UL2016postVFP.out