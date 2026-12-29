#!/usr/bin/env bash
# suportes e parede minima, peca por peca, em paralelo
d=__PASTA__; cd $d/cond; mkdir -p chk_final
ls $d/cad3/project/cond_*.part.txt | xargs -n1 basename | sed 's/.part.txt//' | grep -v "grama$\|areia\|sebe\|arvore\|agua\|vidro\|letras\|marca$" > chk_final/lista
lado(){ case $1 in *_terreo|cond_marquise|cond_miolo*) echo top;; cond_pergolado) echo top;; cond_casa2_telhado) echo front;; cond_trave|cond_portao|cond_colunata|cond_cancela) echo back;; cond_balanco) echo right;; cond_guarda_sol|cond_salao_laje|cond_solar) echo top;; *) echo bottom;; esac; }
export -f lado; export d
um(){ k=$1; timeout 120 $d/cad3/cad.sh buildIt.check $d/cad3/project "{\"only\":\"$k.part\",\"supports\":[{\"onBed\":\"$(lado $k)\"}]}" > $d/cond/chk_final/$k.sup 2>&1; timeout 120 $d/cad3/cad.sh model.check $d/cad3/project "{\"only\":\"$k.part\",\"rules\":[\"min_wall >= 1.1 mm\"]}" > $d/cond/chk_final/$k.wal 2>&1; }
export -f um; xargs -P4 -I{} bash -c 'um {}' < chk_final/lista
