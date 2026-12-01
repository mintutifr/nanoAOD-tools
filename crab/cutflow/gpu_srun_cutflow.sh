#!/bin/bash
#SBATCH --job-name=prepareoutput
#SBATCH --output=gpu.log
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=120
#SBATCH --time=0 #1:10:00

##SBATCH --partition=gpu_interactive

#SBATCH --partition=gpu
#SBATCH --gres=gpu:A100
##SBATCH --gres=gpu:4g.20gb



source /cvmfs/cms.cern.ch/cmsset_default.sh
eval `scramv1 runtime -sh`

echo "Cores available to this job : $(nproc)"
echo "Total cores on the node     : $(nproc --all)"
echo "SLURM_CPUS_PER_TASK         : ${SLURM_CPUS_PER_TASK:-not set}"

./run_local_cutflow_UL_job_submission.sh