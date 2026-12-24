# filmi verilen kalitelerde sıkıştırır: bash kodla60.sh 24 27
S=/tmp/claude-0/s/974029130000/scratchpad; cd $S/akici
K(){ ffmpeg -y -v error -r 60 -f concat -safe 0 -i l60.txt -r 60 -vf 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p' -c:v libx264 -profile:v high -level 4.0 -preset slower -tune film -crf $1 -g 60 -bf 2 -threads 2 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart -an k$1.mp4
echo "crf $1: $(($(stat -c %s k$1.mp4)/1024)) KB, $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames,r_frame_rate,level,width -of csv=p=0 k$1.mp4) netlik $(ffmpeg -v info -i k$1.mp4 -framerate 60 -i $S/gecis2/f60/%04d.png -lavfi '[0:v]setpts=N[a];[1:v]format=yuv420p,setpts=N[b];[a][b]ssim' -f null - 2>&1 | grep -o 'All:[0-9.]*')"; }
for c in $*;do K $c & done;wait;echo bitti
