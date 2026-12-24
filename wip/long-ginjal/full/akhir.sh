python3 - <<'P'
import os
for a,b in [(295.55,297.2),(421.5,425.55),(483.45,498.8)]:
    for i in range(round(a*30)-1,round(b*30)+1):
        p=f'frames/{i:05d}.jpg'
        if os.path.exists(p):os.remove(p)
P
python3 r2.py rng 295.4 297.4; python3 r2.py rng 421.3 425.7; python3 r2.py rng 483.3 499
python3 -c "
import os;print('hilang',[i for i in range(15782) if not os.path.exists(f'frames/{i:05d}.jpg')])"
ffmpeg -v error -y -framerate 30 -i frames/%05d.jpg -i mix.wav -frames:v 15782 -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 25 -maxrate 3500k -bufsize 7000k -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 60 -movflags +faststart -c:a aac -b:a 160k -ar 48000 -shortest tmp.mp4 && mv tmp.mp4 long-ginjal.mp4 && echo JADI
