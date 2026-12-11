set -e
D=73
ffmpeg -y -hide_banner -loglevel error -i voix.mp3 -i music.wav -i sfx.wav -filter_complex "\
[0:a]aformat=sample_rates=44100:channel_layouts=stereo,apad=whole_dur=$D,asplit=2[v][vsc];\
[1:a]volume=0.40[m];[m][vsc]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=350:makeup=1[md];\
[2:a]volume=0.36[s];\
[v][md][s]amix=inputs=3:normalize=0:duration=longest,atrim=0:$D,loudnorm=I=-14:TP=-1.5:LRA=11[out]" -map "[out]" -c:a pcm_s16le mix.wav
ffmpeg -y -hide_banner -loglevel error -i video_muette.mp4 -i mix.wav -c:v libx264 -preset medium -crf 23 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart V3-le-premier-mois-final.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 V3-le-premier-mois-final.mp4
