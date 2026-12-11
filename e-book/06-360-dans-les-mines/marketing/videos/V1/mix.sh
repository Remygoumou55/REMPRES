set -e
ffmpeg -y -hide_banner -loglevel error -i voix.mp3 -i music.wav -i sfx.wav -filter_complex "\
[0:a]aformat=sample_rates=44100:channel_layouts=stereo,apad=whole_dur=48.5,asplit=2[v][vsc];\
[1:a]volume=0.42[m];[m][vsc]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=350:makeup=1[md];\
[2:a]volume=0.38[s];\
[v][md][s]amix=inputs=3:normalize=0:duration=longest,atrim=0:48.5,loudnorm=I=-14:TP=-1.5:LRA=11[out]" -map "[out]" -c:a pcm_s16le mix.wav
ffmpeg -y -hide_banner -loglevel error -i video_muette.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart V1-le-reve-de-Moussa.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 V1-le-reve-de-Moussa.mp4
