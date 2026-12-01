#!/bin/bash
#SBATCH --job-name=prepareoutput
#SBATCH --output=gpu.log
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --time=0 #1:10:00

##SBATCH --partition=gpu_interactive

#SBATCH --partition=gpu
#SBATCH --gres=gpu:A100
##SBATCH --gres=gpu:4g.20gb



source /cvmfs/cms.cern.ch/cmsset_default.sh
eval `scramv1 runtime -sh`

python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 2J1T1 --hadd -c ttbar_SemiLeptonic -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/MinitreeTree_crab_raw/ &> Mintree_processing_el_2J1T1_UL2017_MC_hadd_ttbar_semi.out
python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 2J1T1 --hadd -c ttbar_FullyLeptonic -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/MinitreeTree_crab_raw/ &> Mintree_processing_el_2J1T1_UL2017_MC_hadd_ttbar_fully.out

python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 2J1T1 --hadd -c ttbar_SemiLeptonic -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/MinitreeTree_crab_raw/ &> Mintree_processing_mu_2J1T1_UL2017_MC_hadd_ttbar_semi.out
python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 2J1T1 --hadd -c ttbar_FullyLeptonic -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/MinitreeTree_crab_raw/ &> Mintree_processing_mu_2J1T1_UL2017_MC_hadd_ttbar_fully.out

python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 2J1T0 --hadd -c ttbar_SemiLeptonic -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/MinitreeTree_crab_raw/ &> Mintree_processing_el_2J1T0_UL2017_MC_hadd_ttbar_semi.out
python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l el -r 2J1T0 --hadd -c ttbar_FullyLeptonic -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/MinitreeTree_crab_raw/ &> Mintree_processing_el_2J1T0_UL2017_MC_hadd_ttbar_fully.out

python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 2J1T0 --hadd -c ttbar_SemiLeptonic -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/MinitreeTree_crab_raw/ &> Mintree_processing_mu_2J1T0_UL2017_MC_hadd_ttbar_semi.out
python3 -u local_Minitree_UL_job_submission.py -y UL2017 -l mu -r 2J1T0 --hadd -c ttbar_FullyLeptonic -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/MinitreeTree_crab_raw/ &> Mintree_processing_mu_2J1T0_UL2017_MC_hadd_ttbar_fully.out

