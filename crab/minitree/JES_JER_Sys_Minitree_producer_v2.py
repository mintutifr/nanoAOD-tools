import os
import math
import ROOT
import uproot
import yaml
import numpy as np
from foxwol_n_fourmomentumSolver import solveNu4Momentum
import multiprocessing as mp

# Per-channel bWeight normalization ratio: new bWeight = ratio * bWeight.
_bweight_ratio_cache = {}

def get_bweight_ratio(channel, year, lep, region):
    if "Data" in channel:
        return 1.0
    key = (year, lep, region)
    if key not in _bweight_ratio_cache:
        ratio_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cutflow')
        fpath = os.path.join(ratio_dir, f"bweight_ratio_{region}_{lep}_{year}.yaml")
        with open(fpath) as f:
            content = yaml.safe_load(f)
        _bweight_ratio_cache[key] = {ch: float(r) for ch, r in content["ratio"].items() if ch != "Total"}
    ratios = _bweight_ratio_cache[key]
    if channel in ratios:
        return ratios[channel]
    # longest nominal channel name that prefixes this one (sys / Alt samples)
    base = max((ch for ch in ratios if channel.startswith(ch + "_")), key=len, default=None)
    if base is not None:
        return ratios[base]
    print(f"[bweight_ratio] WARNING: no ratio for {channel} ({year}, {lep}); using 1.0")
    return 1.0

def calculate_top_quark_momentum(MuonPt, MuonEta, MuonPhi, MuonM, met, metphi, bJetMass, bJetPt, bJetEta, bJetPhi):
    # Step 1: Create Muon 4-momentum (muon4V)
    muon4V = ROOT.TLorentzVector()
    muon4V.SetPtEtaPhiM(MuonPt, MuonEta, MuonPhi, MuonM)

    # Step 2: Calculate Px and Py for neutrino from met and metphi
    Px_nu = met * math.cos(metphi)
    Py_nu = met * math.sin(metphi)

    # Step 3: Solve for the neutrino 4-momentum (neutrino4V) using the provided solver
    neutrino4V = solveNu4Momentum(muon4V, Px_nu, Py_nu)

    # Step 4: Calculate the W boson 4-momentum (w4V) by adding muon and neutrino 4-momenta
    w4V = muon4V + neutrino4V

    # Step 5: Create b-quark 4-momentum (bquark4V)
    bquark4V = ROOT.TLorentzVector()
    bquark4V.SetPtEtaPhiM(bJetPt, bJetEta, bJetPhi, bJetMass)

    # Step 6: Calculate the top quark 4-momentum (top4V) by adding W boson and b-quark 4-momenta
    top4V = w4V + bquark4V

    return top4V

def process_channel(args):
    year, channel, out_dir, lep = args

    year_folder = {'UL2016preVFP': 'SIXTEEN_preVFP', 'UL2016postVFP': 'SIXTEEN_postVFP', 'UL2017': 'SEVENTEEN', 'UL2018': 'EIGHTEEN'}
    #file_path = f"/feynman/home/dphp/mk277705/work/RUN2_UL/Minitree_corr_bweight/{year_folder[year]}/2J1T1/Minitree_{channel}_2J1T1_{lep}.root"
    file_path = f"/nfs/home/common/RUN2_UL/Minitree_corr_bweight/{year_folder[year]}/2J1T1/Minitree_{channel}_2J1T1_{lep}.root"

    jes_names = ["jesAbsoluteStat",'jesAbsoluteMPFBias','jesFragmentation','jesSinglePionECAL','jesSinglePionHCAL',
                'jesTimePtEta','jesRelativeJEREC1','jesRelativeJEREC2','jesRelativeJERHF','jesRelativePtBB','jesRelativePtEC1',
                'jesRelativePtEC2','jesRelativePtHF','jesRelativeBal','jesRelativeSample','jesRelativeFSR','jesRelativeStatEC',
                'jesRelativeStatHF','jesPileUpDataMC','jesPileUpPtRef','jesPileUpPtBB','jesPileUpPtEC1','jesPileUpPtEC2',
                'jesPileUpPtHF',"jesAbsoluteScale", "jesFlavorQCD", "jesRelativeStatFSR"]
    jer_names = ['jer0', 'jer1', 'jer2', 'jer3',
                'jer4', 'jer5']
    unclustered_energy_names = ['unclustEn']
    sys_names = jes_names+jer_names+unclustered_energy_names

    # Enable only the branches you need
    required_branches_el = ["ElectronPt", "ElectronEta", "ElectronPhi", "ElectronMass"]
    required_branches_mu = ["MuonPt", "MuonEta", "MuonPhi", "MuonMass"]
    required_branches_jet_nomi = [ "nbjet_sel", "Jet_eta", "Jet_phi","Jet_pt", "Jet_mass"]
    required_branches= required_branches_jet_nomi + required_branches_el if "el" in lep else required_branches_jet_nomi + required_branches_mu
    #print(required_branches)

    # Add systematic-specific branches
    for sys in sys_names:
        for direction in ['Up', 'Down']:
            if sys not in unclustered_energy_names:
                required_branches.append(f"Jet_pt_{sys}{direction}")
                required_branches.append(f"Jet_mass_{sys}{direction}")
            required_branches.append(f"MET_T1_pt_{sys}{direction}")
            required_branches.append(f"MET_T1_phi_{sys}{direction}")

    required_branches.append("bWeight_jes_variation_up")
    required_branches.append("bWeight_jes_variation_down")

    # Read all required branches once (vectorized), instead of per-event PyROOT access
    with uproot.open(file_path)["Events"] as tree_up:
        arrays = tree_up.arrays(required_branches, library="np")

    nentries = len(arrays["nbjet_sel"])

    # Scale bWeight and its per-jes variations by the per-channel normalization ratio
    bweight_ratio_channel = get_bweight_ratio(channel, year, lep, "2J1T1")
    print(f"Scaling bWeight_jes variations for {channel} ({year}, {lep}) by {bweight_ratio_channel}")
    arrays["bWeight_jes_variation_up"] = arrays["bWeight_jes_variation_up"] * bweight_ratio_channel
    arrays["bWeight_jes_variation_down"] = arrays["bWeight_jes_variation_down"] * bweight_ratio_channel

    os.makedirs(out_dir, exist_ok=True)
    output_file_name = f"{out_dir}/JERtree_{year}_{channel}_2J1T1_{lep}.root"
    output_file = ROOT.TFile(output_file_name, "RECREATE")
    output_tree = ROOT.TTree("Events", "JER systematics")

    # Dynamically create branches for each systematic
    branches = {}
    for sys in sys_names:
        for direction in ['Up', 'Down']:
            suffix = f"_{sys}{direction}"
            branches[f"topPt{suffix}"] = np.zeros(1, dtype=float)
            branches[f"topPhi{suffix}"] = np.zeros(1, dtype=float)
            branches[f"topEta{suffix}"] = np.zeros(1, dtype=float)
            branches[f"topMass{suffix}"] = np.zeros(1, dtype=float)
            branches[f"topEnergy{suffix}"] = np.zeros(1, dtype=float)

            output_tree.Branch(f"topPt{suffix}", branches[f"topPt{suffix}"], f"topPt{suffix}/D")
            output_tree.Branch(f"topPhi{suffix}", branches[f"topPhi{suffix}"], f"topPhi{suffix}/D")
            output_tree.Branch(f"topEta{suffix}", branches[f"topEta{suffix}"], f"topEta{suffix}/D")
            output_tree.Branch(f"topMass{suffix}", branches[f"topMass{suffix}"], f"topMass{suffix}/D")
            output_tree.Branch(f"topEnergy{suffix}", branches[f"topEnergy{suffix}"], f"topEnergy{suffix}/D")

    for jes in jes_names:
        branches[f"bWeight_{jes}_up"]   = np.zeros(1, dtype=float)
        branches[f"bWeight_{jes}_down"] = np.zeros(1, dtype=float)
        output_tree.Branch(f"bWeight_{jes}_up",   branches[f"bWeight_{jes}_up"],   f"bWeight_{jes}_up/D")
        output_tree.Branch(f"bWeight_{jes}_down", branches[f"bWeight_{jes}_down"], f"bWeight_{jes}_down/D")

    branches["bWeight_ratio"] = np.zeros(1, dtype=float)
    output_tree.Branch("bWeight_ratio", branches["bWeight_ratio"], "bWeight_ratio/D")

    lepton_pt_arr = arrays["ElectronPt"] if "el" in lep else arrays["MuonPt"]
    lepton_eta_arr = arrays["ElectronEta"] if "el" in lep else arrays["MuonEta"]
    lepton_phi_arr = arrays["ElectronPhi"] if "el" in lep else arrays["MuonPhi"]
    lepton_mass_arr = arrays["ElectronMass"] if "el" in lep else arrays["MuonMass"]

    for i in range(nentries):
        # if i >= 10:  # Process only the first 10 entries
        #      break
        lepton_pt = lepton_pt_arr[i]
        lepton_eta = lepton_eta_arr[i]
        lepton_phi = float(lepton_phi_arr[i])
        lepton_mass = float(lepton_mass_arr[i])
        lepton_pt = float(lepton_pt)
        lepton_eta = float(lepton_eta)

        b_jet_idx = arrays["nbjet_sel"][i]
        bJet_eta = float(arrays["Jet_eta"][i][b_jet_idx])
        bJet_phi = float(arrays["Jet_phi"][i][b_jet_idx])
        bJet_pt_nom = float(arrays["Jet_pt"][i][b_jet_idx])
        bJet_mass_nom = float(arrays["Jet_mass"][i][b_jet_idx])

        # NOTE: numpy's float32 scalars (as returned by uproot for Float_t
        # branches) stay float32 through arithmetic (NEP 50), unlike PyROOT's
        # python-float (float64) branch access. calculate_top_quark_momentum /
        # solveNu4Momentum has a near-degenerate real-vs-complex branch
        # decision that is sensitive to this precision difference for a
        # small fraction of events, so every scalar must be widened to a
        # plain python float (lossless, since float32->float64 is exact)
        # before entering the physics calculation.
        for isys,sys in enumerate(sys_names):
            for direction in ['Up', 'Down']:
                suffix = f"_{sys}{direction}"
                if sys in unclustered_energy_names:
                    bJet_pt = bJet_pt_nom
                    bJet_mass = bJet_mass_nom
                else:
                    bJet_pt = float(arrays[f"Jet_pt_{sys}{direction}"][i][b_jet_idx])
                    bJet_mass = float(arrays[f"Jet_mass_{sys}{direction}"][i][b_jet_idx])

                met = float(arrays[f"MET_T1_pt_{sys}{direction}"][i])
                metphi = float(arrays[f"MET_T1_phi_{sys}{direction}"][i])

                top4v = calculate_top_quark_momentum(lepton_pt, lepton_eta, lepton_phi, lepton_mass, met, metphi, bJet_mass, bJet_pt, bJet_eta, bJet_phi)

                branches[f"topPt{suffix}"][0] = top4v.Pt()
                branches[f"topPhi{suffix}"][0] = top4v.Phi()
                branches[f"topEta{suffix}"][0] = top4v.Eta()
                branches[f"topMass{suffix}"][0] = top4v.M()
                branches[f"topEnergy{suffix}"][0] = top4v.E()

        bwgt_up   = list(arrays["bWeight_jes_variation_up"][i])
        bwgt_down = list(arrays["bWeight_jes_variation_down"][i])
        for idx, jes in enumerate(jes_names):
            branches[f"bWeight_{jes}_up"][0]   = bwgt_up[idx]
            branches[f"bWeight_{jes}_down"][0] = bwgt_down[idx]
        branches["bWeight_ratio"][0] = bweight_ratio_channel

        output_tree.Fill()

    output_file.Write()
    output_file.Close()

    print(f"All systematics saved to the same {output_file_name}  file with separate branches.")

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description='Process systematic variations.')
    parser.add_argument('-y', '--year', dest='year', type=str, default='UL2018', help="  UL2017 UL2016preVFP UL2016postVFP UL2018 ")
    parser.add_argument('-o', '--out_dir', dest='out_dir', type=str, default='./', help="Output directory")
    parser.add_argument('-l', '--lepton', dest='lepton', type=str, default='mu', help=" el for electron and mu for muon")


    args = parser.parse_args()
    year = args.year
    out_dir = args.out_dir
    lep = args.lepton

    channels = [
                'Tchannel','Tbarchannel','ttbar_SemiLeptonic','ttbar_FullyLeptonic','tw_antitop',
                'tw_top','Schannel','WJetsToLNu_0J', 'WJetsToLNu_1J', 'WJetsToLNu_2J', 'WWTo2L2Nu', 'WZTo2Q2L',
                'ZZTo2Q2L','DYJetsToLL','QCD' # 'WWTolnulnu',
    ]

    tasks = [(year, channel, out_dir, lep) for channel in channels]
    with mp.Pool(processes=len(channels)) as pool:
        pool.map(process_channel, tasks)
