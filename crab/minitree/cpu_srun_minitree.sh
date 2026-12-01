#!/bin/bash
#SBATCH --job-name=file_processing_mini
#SBATCH --output=processing_mini_had.log
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=120
#SBATCH --time=0 #1:10:00

#SBATCH --partition=htc_interactive
##SBATCH --partition=htc

source /cvmfs/cms.cern.ch/cmsset_default.sh
eval `scramv1 runtime -sh`

./run_local_Minitree_UL_job_submission.sh