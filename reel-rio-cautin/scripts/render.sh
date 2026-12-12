#!/usr/bin/env bash
# Render del reel "Río Cautín" — 1080x1920 (9:16), 30 fps, ~71 s.
# Uso: render.sh <carpeta_clips> <carpeta_fuentes> <carpeta_trabajo> <salida.mp4>
set -euo pipefail
CLIPS=$1; FONTS=$2; WORK=$3; OUT=$4
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$WORK"

python3 "$HERE/overlays.py" "$FONTS" "$WORK/ov"
DUR=71.3
python3 "$HERE/music.py" "$WORK/music.wav" "$DUR"

clip() { ls "$CLIPS"/$1-*.mp4; }

# Gradación "semi atardecer": contraste suave, verdes ricos, altas luces cálidas,
# sombras levemente frías (teal & orange), nitidez y viñeta.
GRADE="scale=1080:1920:flags=lanczos,eq=contrast=1.05:brightness=0.02:gamma=1.04:saturation=1.18,\
colorbalance=rs=-0.02:bs=0.04:rm=0.05:gm=0.01:bm=-0.04:rh=0.09:gh=0.03:bh=-0.07,\
curves=r='0/0.02 0.5/0.53 1/1':b='0/0.04 0.5/0.48 1/0.93',unsharp=5:5:0.5,vignette=angle=PI/6"

# id | inicio fuente | dur fuente | factor cámara lenta | dirección paneo
CLIPDEF=(
  "dae4adcc 0 10.17 1.57 1"
  "044c16c2 0 8.33 1.57 -1"
  "33f0c8e9 0 3.20 1.57 1"
  "fc3d8497 0 4.64 1.57 -1"
  "d731fd50 0 9.58 1.57 1"
  "f40c9efd 0 5.93 1.57 -1"
  "27356a06 0 4.58 2.00 1"
)
XF=0.6
inputs=(); fc=""; i=0; offs=(); acc=0
for def in "${CLIPDEF[@]}"; do
  read -r id ss sd sl dir <<<"$def"
  D=$(python3 -c "print(round($sd*$sl,3))")
  inputs+=(-ss "$ss" -t "$sd" -i "$(clip "$id")")
  fc+="[$i:v]setpts=$sl*(PTS-STARTPTS),fps=30,crop=608:1080:'(iw-608)/2+$dir*180*(t/$D-0.5)':0,$GRADE,trim=duration=$D,setpts=PTS-STARTPTS,format=yuv420p[v$i];"
  if [ $i -gt 0 ]; then offs+=("$(python3 -c "print(round($acc-$XF,3))")"); acc=$(python3 -c "print($acc-$XF+$D)"); else acc=$D; fi
  i=$((i+1))
done
NCLIP=$i
prev="v0"
for ((j=1;j<NCLIP;j++)); do
  fc+="[$prev][v$j]xfade=transition=fade:duration=$XF:offset=${offs[$((j-1))]}[x$j];"; prev="x$j"
done
echo "duración base: $acc s"

# Luz cálida de atardecer + grano de película
n=$NCLIP
inputs+=(-loop 1 -framerate 30 -t "$acc" -i "$WORK/ov/sunset_light.png")
fc+="[$n:v]format=rgba,colorchannelmixer=aa=0.24[sun];[$prev][sun]overlay=format=auto,noise=alls=5:allf=t+u[base0];"
n=$((n+1))

# Rótulos y esquemas: archivo | inicio | fin
OVS=(
  "o1_titulo.png 0.4 6.6"
  "o2_nacimiento.png 7.0 15.2"
  "o3_ficha.png 15.8 27.6"
  "o4_desarrollo.png 28.2 38.8"
  "o5_vida.png 39.4 51.9"
  "o6_amenazas.png 52.4 59.2"
  "o7_soluciones.png 59.6 66.0"
  "o8_cierre.png 66.4 71.25"
)
last="base0"; k=1
for o in "${OVS[@]}"; do
  read -r f s e <<<"$o"
  d=$(python3 -c "print(round($e-$s,3))"); fo=$(python3 -c "print(round($e-$s-0.5,3))")
  inputs+=(-loop 1 -framerate 30 -t "$d" -i "$WORK/ov/$f")
  fc+="[$n:v]format=rgba,fade=in:st=0:d=0.6:alpha=1,fade=out:st=$fo:d=0.5:alpha=1,setpts=PTS-STARTPTS+$s/TB[o$k];"
  fc+="[$last][o$k]overlay=x=0:y='if(lt(t-$s,0.7),36*(1-(t-$s)/0.7),0)':eval=frame:eof_action=pass[b$k];"
  last="b$k"; n=$((n+1)); k=$((k+1))
done
fc+="[$last]fade=in:st=0:d=0.8,fade=out:st=$(python3 -c "print(round($acc-1.3,2))"):d=1.3,format=yuv420p[vout];"

# Audio: música original normalizada a -14 LUFS (estándar redes sociales)
inputs+=(-i "$WORK/music.wav")
fc+="[$n:a]atrim=duration=$acc,afade=t=out:st=$(python3 -c "print(round($acc-2.5,2))"):d=2.5,loudnorm=I=-14:TP=-1.5:LRA=9[aout]"

ffmpeg -hide_banner -v warning -stats -y "${inputs[@]}" -filter_complex "$fc" \
  -map "[vout]" -map "[aout]" -c:v libx264 -preset slow -crf 20 -maxrate 9M -bufsize 18M -profile:v high \
  -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"
echo "listo: $OUT"
