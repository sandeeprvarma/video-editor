import subprocess,sys
src,out=sys.argv[1:]
S=[(1.42,3.86),(4.20,8.12),(8.37,10.88),(11.38,13.64),(14.02,15.78),(16.62,17.36),(17.69,19.52),(21.24,21.45),(21.66,22.03),(24.63,28.03)]
f="";n=len(S);t=0
for i,(a,b) in enumerate(S):
    # snap to 30 fps so sound and picture stay the same length
    d=round((b-a)*30)/30;b=a+d;print(f"{i} src {a:.2f}-{b:.2f} -> {t:.3f}-{t+d:.3f}");t+=d
    f+=f"[0:v]fps=30,trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-.018}:d=0.018[a{i}];"
f+="".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][a];"
f+="[v]hqdn3d=1.5:1.5:4:4,scale=1080:1920:flags=lanczos,eq=gamma=1.22:contrast=1.06:saturation=1.02,colorbalance=rm=0.02:gm=-0.035:bm=0.06:rh=0.01:gh=-0.03:bh=0.05,unsharp=5:5:0.5[vo];"
f+="[a]highpass=f=80,afftdn=nr=10:nf=-45,acompressor=threshold=-28dB:ratio=2.5:attack=8:release=120:makeup=4,loudnorm=I=-13.6:TP=-1.6:LRA=7,aresample=48000[ao]"
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-filter_complex",f,"-map","[vo]","-map","[ao]","-r","30","-c:v","libx264","-crf","15","-preset","fast","-g","30","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k",out],check=True)
print("total",t)
