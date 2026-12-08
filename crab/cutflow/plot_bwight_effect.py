#!/usr/bin/env python3
"""
Plot the effect of the b-tag weight per MC channel:
    ratio = wightSum_WO_bWeight / wightSum_W_bWeight  in the N_jets bin of the region
    (2J1T*, 2J0T* -> N_jets = 2 ; 3J1T*, 3J2T* -> N_jets = 3)

Input files: <dir>/Cutflow_<Channel>_<region>_<lep>.root  (histograms/ directory)
Channel list follows local_Minitree_UL_job_submission.py (MC, nominal);
QCD is taken from the merged file Cutflow_QCD_<region>_<lep>.root.

Example:
    python3 plot_bwight_effect.py -d /drf/projets/cms/Mintu/top/cutflow/SEVENTEEN/2J1T1/ -l mu -y UL2017
"""
import os
import argparse
import ROOT as rt

rt.gROOT.SetBatch(True)
rt.gStyle.SetOptStat(0)

# ---------------------------------------------------------------- arguments
parser = argparse.ArgumentParser(description="Plot wightSum_WO_bWeight / wightSum_W_bWeight per channel")
parser.add_argument('-d', '--dir', dest='indir', type=str, required=True,
                    help="directory with Cutflow_*.root files, e.g. /drf/projets/cms/Mintu/top/cutflow/SEVENTEEN/2J1T1/")
parser.add_argument('-l', '--lepton', dest='lepton', type=str, default='mu', choices=['el', 'mu'], help="lepton flavour [ el , mu ]")
parser.add_argument('-y', '--year', dest='year', type=str, default='UL2017',
                    help="UL2016preVFP UL2016postVFP UL2017 UL2018")
parser.add_argument('-r', '--region', dest='region', type=str, default='2J1T1',
                    help="region (default: basename of --dir, e.g. 2J1T1)")
parser.add_argument('-o', '--out_dir', dest='out_dir', type=str, default='Plots_bweight_effect',
                    help="output directory for the plots")
parser.add_argument('-hist_wo', dest='hist_wo', type=str, default='histograms/wightSum_WO_bWeight')
parser.add_argument('-hist_w', dest='hist_w', type=str, default='histograms/wightSum_W_bWeight')
args = parser.parse_args()

indir = args.indir.rstrip('/')
lep = args.lepton
year = args.year
region = args.region if args.region else os.path.basename(indir)

# wightSum_* histograms are filled vs N_jets (cutflowModule.py: TH1F(...,25,0,25), Fill(len(jets), w))
# -> use only the bin of the region's jet multiplicity: 2J1T/2J0T -> 2 jets, 3J1T/3J2T -> 3 jets
if region[:1].isdigit() and region[1:2] == 'J':
    njets = int(region[0])   # e.g. 2J1T1 -> 2, 3J2T1 -> 3
else:
    raise SystemExit(f"Cannot get jet multiplicity from region '{region}' (expected e.g. 2J1T1, 3J2T1)")
print(f"Region {region}: using N_jets = {njets} bin")

# ------------------------------------------- channels (as in local_Minitree_UL_job_submission.py)
Channels = ['Tchannel', 'Tbarchannel', 'tw_antitop', 'tw_top', 'Schannel',
            'WJetsToLNu_0J', 'WJetsToLNu_1J', 'WJetsToLNu_2J',
            'WWTo2L2Nu', 'WZTo2Q2L', 'ZZTo2Q2L', 'DYJetsToLL',
            'ttbar_SemiLeptonic', 'ttbar_FullyLeptonic']
# if year == 'UL2017':
#     Channels = Channels + ['WJetsToLNu_0J_v2']
#     Channels.remove('WJetsToLNu_0J')
Channels = Channels + ['QCD']  # merged QCD file (all pT bins)


# ---------------------------------------------- style helpers (from Run2UL_Analysis/stack_plots_before_ML/Hist_style.py)
def _pave(x1, y1, x2, y2, size):
    p = rt.TPaveText(x1, y1, x2, y2, "brNDC")
    p.SetFillStyle(0); p.SetBorderSize(0); p.SetMargin(0)
    p.SetTextFont(42); p.SetTextSize(size); p.SetTextAlign(33)
    return p

def getCMSPre_tag(x1, y1, x2, y2):
    p = _pave(x1, y1, x2, y2, 0.06)
    p.AddText("#bf{CMS} #it{Preliminary}")
    return p

def leptonjet_tag(lep, x1, y1, x2, y2, region):
    p = _pave(x1, y1, x2, y2, 0.05)
    p.AddText(("#it{#mu+jets}, " if lep == "mu" else "#it{e+jets}, ") + region)
    return p

def year_tag(dataYear, x1, y1, x2, y2):
    p = _pave(x1, y1, x2, y2, 0.05)
    lumi = {"UL2016preVFP": "19.5 fb^{-1} (13 TeV, 2016preVFP)",
            "UL2016postVFP": "16.8 fb^{-1} (13 TeV, 2016postVFP)",
            "UL2017": "41.5 fb^{-1} (13 TeV, 2017)",
            "UL2018": "59.2 fb^{-1} (13 TeV, 2018)"}
    p.AddText(lumi.get(dataYear, dataYear))
    return p


# ---------------------------------------------------------------- read ratios
ratios = []  # (channel, ratio, sum_wo, sum_w)
for ch in Channels:
    fname = f"{indir}/Cutflow_{ch}_{region}_{lep}.root"
    if not os.path.exists(fname):
        print(f"[WARNING] missing file, skipped: {fname}")
        continue
    f = rt.TFile.Open(fname)
    if not f or f.IsZombie():
        print(f"[WARNING] cannot open, skipped: {fname}")
        continue
    h_wo, h_w = f.Get(args.hist_wo), f.Get(args.hist_w)
    if not h_wo or not h_w:
        print(f"[WARNING] histograms not found in {fname}, skipped")
        f.Close(); continue
    # only the N_jets bin of the region
    s_wo = h_wo.GetBinContent(h_wo.FindBin(njets))
    s_w = h_w.GetBinContent(h_w.FindBin(njets))
    f.Close()
    if s_w == 0:
        print(f"[WARNING] {ch}: wightSum_W_bWeight = 0, skipped")
        continue
    ratios.append((ch, s_wo / s_w, s_wo, s_w))

if not ratios:
    raise SystemExit("No input files found, nothing to plot.")

# overall ratio: sum over all channels of WO / sum over all channels of W
tot_wo = sum(s_wo for _, _, s_wo, _ in ratios)
tot_w = sum(s_w for _, _, _, s_w in ratios)
ratios.append(('Total', tot_wo / tot_w, tot_wo, tot_w))

print(f"\n{'Channel':25s} {'sum WO bWeight':>16s} {'sum W bWeight':>16s} {'ratio WO/W':>12s}")
for ch, r, s_wo, s_w in ratios:
    print(f"{ch:25s} {s_wo:16.4g} {s_w:16.4g} {r:12.4f}")

# ---------------------------------------------------------------- yaml with the ratio per channel
# Usage later:  scale = yaml.safe_load(open(f))['ratio'][channel]   (multiply b-weighted MC by it)
# written next to this script (to be committed to git); plots go to --out_dir
script_dir = os.path.dirname(os.path.abspath(__file__))
yaml_out = f"{script_dir}/bweight_ratio_{region}_{lep}_{year}.yaml"
with open(yaml_out, 'w') as fy:
    fy.write("# ratio = sum(w without bWeight) / sum(w with bWeight), in the N_jets bin of the region\n")
    fy.write(f"# input: {indir}\n")
    fy.write(f"year: {year}\n")
    fy.write(f"lepton: {lep}\n")
    fy.write(f"region: {region}\n")
    fy.write(f"njets: {njets}\n")
    fy.write("ratio:\n")
    for ch, r, _, _ in ratios:
        fy.write(f"  {ch}: {r:.6f}\n")
    fy.write("sumw_WO_bWeight:\n")
    for ch, _, s_wo, _ in ratios:
        fy.write(f"  {ch}: {s_wo:.6g}\n")
    fy.write("sumw_W_bWeight:\n")
    for ch, _, _, s_w in ratios:
        fy.write(f"  {ch}: {s_w:.6g}\n")
print(f"\nSaved {yaml_out}")

# ---------------------------------------------------------------- plot
n = len(ratios)
h = rt.TH1F("h_ratio", "", n, 0, n)
for i, (ch, r, _, _) in enumerate(ratios, start=1):
    h.SetBinContent(i, r)
    h.SetBinError(i, 0)
    h.GetXaxis().SetBinLabel(i, ch)

c = rt.TCanvas("c", "c", 1200, 800)
c.SetLeftMargin(0.10); c.SetRightMargin(0.04)
c.SetBottomMargin(0.25); c.SetTopMargin(0.10)
c.SetGridy()

vals = [r for _, r, _, _ in ratios]
lo, hi = min(vals), max(vals)
pad = max(0.05, 0.6 * (hi - lo))
h.SetMinimum(min(lo, 1.0) - pad)
h.SetMaximum(max(hi, 1.0) + 1.6 * pad)  # room for the labels at the top

h.SetMarkerStyle(20); h.SetMarkerSize(1.4); h.SetMarkerColor(rt.kBlue + 1)
h.SetLineColor(rt.kBlue + 1)
h.GetYaxis().SetTitle("#Sigma w (w/o b-weight) / #Sigma w (with b-weight)")
h.GetYaxis().SetTitleSize(0.04); h.GetYaxis().SetTitleOffset(1.15)
h.GetXaxis().SetLabelSize(0.04)
h.LabelsOption("v", "X")
h.Draw("P")

line = rt.TLine(0, 1.0, n, 1.0)
line.SetLineColor(rt.kRed); line.SetLineStyle(2); line.SetLineWidth(2)
line.Draw("same")

# highlight the Total (last bin) and separate it from the channels
h_tot = rt.TH1F("h_total", "", n, 0, n)
h_tot.SetBinContent(n, vals[-1])
h_tot.SetMarkerStyle(21); h_tot.SetMarkerSize(1.6); h_tot.SetMarkerColor(rt.kRed + 1)
h_tot.Draw("P same")
sep = rt.TLine(n - 1, h.GetMinimum(), n - 1, h.GetMaximum())
sep.SetLineColor(rt.kGray + 2); sep.SetLineStyle(7); sep.SetLineWidth(2)
sep.Draw("same")

# value of each point above the marker
txt = rt.TLatex(); txt.SetTextSize(0.025); txt.SetTextAlign(21); txt.SetTextFont(42)
for i, r in enumerate(vals, start=1):
    txt.DrawLatex(i - 0.5, r + 0.06 * pad, f"{r:.3f}")

cms = getCMSPre_tag(0.11, 0.82, 0.38, 0.89); cms.Draw("same")
lj = leptonjet_tag(lep, 0.11, 0.76, 0.33, 0.82, str(njets)+'Jets'); lj.Draw("same")
yl = year_tag(year, 0.55, 0.92, 0.955, 1.0); yl.Draw("same")

os.makedirs(args.out_dir, exist_ok=True)
out = f"{args.out_dir}/bweight_effect_{region}_{lep}_{year}"
for ext in ("png", "pdf"):
    c.SaveAs(f"{out}.{ext}")
print(f"\nSaved {out}.png/.pdf")
