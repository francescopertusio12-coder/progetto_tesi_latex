#!/bin/bash
# Raccoglie i dati delle griglie prod2, prod3 e prod4 per la sezione 5.3 della tesi.
# Riconosce da solo la macchina. Legge soltanto: non modifica e non cancella nessun dato delle run.
#   daitarn:       bash raccogli_griglie.sh          -> griglie_daitarn.txt e griglie_daitarn.tar in questa cartella
#   altre macchine: ssh NOME 'bash -s' < raccogli_griglie.sh > griglie_NOME.txt
D=/home/melissa/PERTUSIO; N=/home/cfd/PERTUSIO; S=/lustre/scratch/1042/PERTUSIO_MBERNARD/MESH_WMLES
[ -n "$PROVA" ] && { D=$PROVA/d; N=$PROVA/n; S=$PROVA/s; }
if [ -d "$S" ]; then M=space; R="$S/prod2 $S/run_prod2"; elif [ -d "$N" ]; then M=ninja01; R=$N; elif [ -d "$D" ]; then M=daitarn; R=$D
else echo "macchina non riconosciuta: $(hostname)"; exit 1; fi

cerca() { find $R -name 'processor*' -prune -o -name 'WALLBIN*' -prune -o -name 'SLICE*' -prune -o -name 'f2s_*' -prune -o -type f "$@" -print 2>/dev/null | sort; }

testi() {
  echo "### MACCHINA $M ($(hostname)) $(date '+%F %T')"
  cerca -name 'log.snappy*' | while read -r f; do
    echo; echo "### SNAPPY $f"; grep -E '^Snapped mesh|Finished meshing' "$f" | tail -2
    awk '/Cells per refinement level/{b="";k=1} k{b=b"\n"$0} /^$/{if(k)u=b;k=0} END{print u}' "$f"; done
  cerca -name 'log.checkMesh*' | while read -r f; do
    echo; echo "### CHECKMESH $f"
    grep -E '^ *(points|faces|cells|hexahedra|prisms|polyhedra|tet wedges|tetrahedra):|domain bounding box|aspect ratio|non-orthogonality|skew|Min volume|Mesh OK|Failed' "$f"; done
  cerca -name 'log.blockMesh*' | while read -r f; do echo; echo "### BLOCKMESH $f"; grep -E 'nCells|ounding' "$f"; done
  cerca \( -name 'bande*.txt' -o -name 'make_case*.log' \) | while read -r f; do echo; echo "### BANDE $f"; head -70 "$f"; done
  cerca -name 'snappyHexMeshDict*' | while read -r f; do
    echo; echo "### DICT $f"; grep -E 'nCellsBetweenLevels|addLayers ' "$f"; sed -n '/refinementRegions/,/^    }/p' "$f"; done
  echo; echo "### COMANDI"; grep -h -a -E 'make_case' ~/.bash_history 2>/dev/null | sort -u | tail -20
  echo; echo "### FILE NPZ (cartella, numero, MB)"
  cerca -name '*.npz' -size +0 | while read -r f; do echo "$(dirname "$f") $(stat -c %s "$f")"; done |
    awk '{n[$1]++; s[$1]+=$2} END{for(d in n) printf "%s %d %.0f\n", d, n[d], s[d]/1e6}' | sort
  [ $M = space ] && ls -la $S/run_prod2/post/*.npz 2>/dev/null
  echo "### FINE"
}
if [ $M != daitarn ]; then testi; exit 0; fi

OUT=$PWD; testi > "$OUT/griglie_daitarn.txt"; L=$(mktemp)
{ # file piccoli: mesh, tabelle di strato limite e transizione, script che disegnano le griglie
  cerca -size -3000k \( -path '*/01_mesh/*' -o -name 'make_case*' -o -name 'bande*.txt' -o -name 'snappyHexMeshDict*' -o -name '*mesh_reale*' \
    -o -iname '*livelli*' -o -iname 'plot*mesh*.py' -o -name 'mappa_daitarn*' -o -name 'bl_*tabella*.txt' -o -name 'transizione_*.txt' \
    -o -name 'cp_*tabella*.txt' -o -name 'cut_slices.py' \)
  # file grandi: tagli a eta 0.50 (due istanti per griglia), dati di parete di prod2 e prod3, superficie dell'ala
  cerca -name 'cut_s2_R65.npz' -path '*prod2*'; cerca -name 'cut_s2_R80.npz' -path '*prod2*'
  cerca \( -name 'cut_s2_R36.npz' -o -name 'cut_s2_R46.npz' \) -path '*prod3_jupiter*'
  cerca \( -name 'cut_s2_R130.npz' -o -name 'cut_s2_R144.npz' \) -path '*prod4*'
  cerca -name 'wall*prod2*.npz'; cerca -name 'wall_les78.npz'; cerca -name 'walls_jaxa484.npz'
} | sort -u | while read -r f; do k="$(basename "$f")_$(stat -c %s "$f")"; echo "$k|$f"; done | sort -t'|' -k1,1 -u | cut -d'|' -f2- > "$L"
MB=$(( $(tr '\n' '\0' < "$L" | xargs -0 -r du -ck | tail -1 | cut -f1) / 1000 ))
{ echo; echo "### ARCHIVIO: $(wc -l < "$L") file, $MB MB"; tr '\n' '\0' < "$L" | xargs -0 -r ls -la; } >> "$OUT/griglie_daitarn.txt"
if [ "$MB" -gt 800 ]; then echo "Troppo grande ($MB MB): archivio non creato, mandare solo griglie_daitarn.txt"
else tar -cf "$OUT/griglie_daitarn.tar" -T "$L" 2>/dev/null; echo "Fatto: griglie_daitarn.txt e griglie_daitarn.tar ($MB MB)"; fi
rm -f "$L"
