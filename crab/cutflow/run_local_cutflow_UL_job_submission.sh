# python3 local_cutflow_UL_job_submission.py -l mu -r 2J1T1 -y UL2017 -j 60 -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/cutflow_raw/ &> log/log_mu_2J1T1_UL2017.txt 
# python3 local_cutflow_UL_job_submission.py -l el -r 2J1T1 -y UL2017 -j 60 -i /drf/projets/cms/Mintu/top/Tree_crab_jvm/ -o /drf/projets/cms/Mintu/top/cutflow_raw/ &> log/log_el_2J1T1_UL2017.txt 

python3 -u local_cutflow_UL_job_submission.py -l mu -r 2J1T1 -y UL2018 -j 20 -i /nfs/disk4/Tree_crab_lok_jvm/ -o /nfs/home/common/RUN2_UL/cutflow_raw/ &> log/log_mu_2J1T1_UL2018.txt
python3 -u local_cutflow_UL_job_submission.py -l el -r 2J1T1 -y UL2018 -j 20 -i /nfs/disk4/Tree_crab_lok_jvm/ -o /nfs/home/common/RUN2_UL/cutflow_raw/ &> log/log_el_2J1T1_UL2018.txt

# python3 -u local_cutflow_UL_job_submission.py -l mu -r 2J1T1 -y UL2016postVFP -j 15 -i /nfs/home/common/RUN2_UL/Tree_crab_jvm/ -o /nfs/home/common/RUN2_UL/cutflow_raw/ &> log/log_mu_2J1T1_UL2016postVFP.txt
# python3 -u local_cutflow_UL_job_submission.py -l el -r 2J1T1 -y UL2016postVFP -j 20 -i /nfs/home/common/RUN2_UL/Tree_crab_jvm/ -o /nfs/home/common/RUN2_UL/cutflow_raw/ &> log/log_el_2J1T1_UL2016postVFP.txt

# python3 -u local_cutflow_UL_job_submission.py -l mu -r 2J1T1 -y UL2016preVFP -j 16 -i /mnt/disk3/nfs/lokesh/Tree_crab_lok_jvm/ -o /nfs/home/common/RUN2_UL/cutflow_raw/ &> log/log_mu_2J1T1_UL2016preVFP.txt
# python3 -u local_cutflow_UL_job_submission.py -l el -r 2J1T1 -y UL2016preVFP -j 16 -i /mnt/disk3/nfs/lokesh/Tree_crab_lok_jvm/ -o /nfs/home/common/RUN2_UL/cutflow_raw/ &> log/log_el_2J1T1_UL2016preVFP.txt


