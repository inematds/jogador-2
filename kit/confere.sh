#!/usr/bin/env bash
# Portão técnico de cada arquivo final: duração, tamanho, qps, volume, pico e tela preta.   uso: confere.sh arq.mp4 ...
for f in "$@"; do
  v=$(ffprobe -v error -select_streams v -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$f"); d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  r=$(ffmpeg -hide_banner -i "$f" -af ebur128=peak=true -vf "scale=320:-2,blackdetect=d=0.8:pix_th=0.04" -f null - 2>&1)
  i=$(grep -E "^\s+I:" <<<"$r" | tail -1 | tr -s ' '); p=$(grep -E "^\s+Peak:" <<<"$r" | tail -1 | tr -s ' '); b=$(grep -oE "black_start:[0-9.]+ black_end:[0-9.]+" <<<"$r" | tr '\n' ';')
  echo "$(basename $f) | $v | ${d%.*}s |$i |$p | $(du -m "$f" | cut -f1) MB | preto: ${b:-nenhum}"
done
