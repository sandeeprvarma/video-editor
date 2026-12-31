import subprocess,sys
# v2: opens on the challenge line; sound comes from the cleaned voice (tools/clean_voice.py)
src,voice,out=sys.argv[1:]
S=[(8.70,10.88),(11.40,13.64),(1.42,3.86),(4.20,8.12),(14.02,15.78),(16.62,17.36),(17.69,19.52),(21.24,21.45),(21.66,22.03),(24.63,28.03)]
f="";n=len(S);t=0
for i,(a,b) in enumerate(S):
    # snap to 30 fps so sound and picture stay the same length
    d=round((b-a)*30)/30;b=a+d;print(f"{i} src {a:.2f}-{b:.2f} -> {t:.3f}-{t+d:.3f}");t+=d
    f+=f"[0:v]fps=30,trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-.018}:d=0.018[a{i}];"
f+="".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][a];"
f+="[v]deblock=filter=weak:block=8,hqdn3d=1:0.8:3:3,scale=1080:1920:flags=lanczos,eq=gamma=1.22:contrast=1.06:saturation=1.02,colorbalance=rm=0.02:gm=-0.035:bm=0.06:rh=0.01:gh=-0.03:bh=0.05,cas=0.5,unsharp=7:7:0.6:3:3:0[vo];"
f+="[a]volume=-2.6dB[ao]"
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-i",voice,"-filter_complex",f,"-map","[vo]","-map","[ao]","-r","30","-c:v","libx264","-crf","10","-preset","fast","-g","30","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k",out],check=True)
print("total",t)
