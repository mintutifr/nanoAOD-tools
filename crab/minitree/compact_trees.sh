#!/bin/bash
# Compact NanoAOD trees written by run_jvm_preprocess.py (old version, before the in-worker fix).
# The PostProcessor writes the Events baskets twice, so files are ~2x too big.
# 'hadd -ff' copies only the live baskets (keeps LZMA:9): same events/branches, ~half the size.
# Each file is replaced in place only if hadd succeeds.
#
# Usage: ./compact_trees.sh <input_dir> [n_parallel]
#   e.g. ./compact_trees.sh /feynman/work/dphp/mk277705/top/Tree_crab_jvm/SEVENTEEN/Data_el 10

set -u
DIR=${1:?"usage: $0 <input_dir> [n_parallel]"}
NPAR=${2:-10}
[ -d "$DIR" ] || { echo "ERROR: $DIR is not a directory"; exit 1; }

# set up CMSSW (for hadd) if not already done
if ! command -v hadd >/dev/null 2>&1; then
    source /cvmfs/cms.cern.ch/cmsset_default.sh
    cd "$(dirname "$(readlink -f "$0")")" && eval "$(scramv1 runtime -sh)" && cd - >/dev/null
fi
command -v hadd >/dev/null 2>&1 || { echo "ERROR: hadd not found, run cmsenv first"; exit 1; }

FAILLOG=$(mktemp)
NFILES=$(find "$DIR" -name 'tree_*.root' -not -path '*/_tmp/*' -not -name '*_c.root' | wc -l)
echo "dir      : $DIR"
echo "files    : $NFILES   (parallel: $NPAR)"
echo "size     : $(du -sh "$DIR" | cut -f1)  (before)"

compact_one() {
    f=$1; c="${f%.root}_c.root"
    if hadd -ff "$c" "$f" >/dev/null 2>&1; then
        mv "$c" "$f"
    else
        rm -f "$c"; echo "FAILED $f" | tee -a "$FAILLOG"
    fi
}
export -f compact_one; export FAILLOG

find "$DIR" -name 'tree_*.root' -not -path '*/_tmp/*' -not -name '*_c.root' -print0 | \
    xargs -0 -P "$NPAR" -I{} bash -c 'compact_one "$1"' _ {}

NFAIL=$(wc -l < "$FAILLOG")
echo "size     : $(du -sh "$DIR" | cut -f1)  (after)"
echo "failed   : $NFAIL / $NFILES"
[ "$NFAIL" -gt 0 ] && echo "failed list:" && cat "$FAILLOG"
rm -f "$FAILLOG"
