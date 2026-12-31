import subprocess,numpy as np,sys
from scipy.ndimage import minimum_filter,gaussian_filter
src,out=sys.argv[1:];W,H=1080,1920
r=subprocess.Popen(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",src,"-f","rawvideo","-pix_fmt","rgba","-"],stdout=subprocess.PIPE)
w=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgba","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libvpx-vp9","-pix_fmt","yuva420p","-crf","16","-b:v","0","-row-mt","1","-cpu-used","4",out],stdin=subprocess.PIPE)
y=np.arange(H)[:,None]; top=np.clip((680-y)/40,0,1)   # hair zone only: skin is never keyed
while len(b:=r.stdout.read(W*H*4))==W*H*4:
    f=np.frombuffer(b,np.uint8).reshape(H,W,4).copy()
    l=gaussian_filter(f[...,:3].astype(np.float32)@np.array([.3,.59,.11],np.float32),1.2)
    a=gaussian_filter(minimum_filter(f[...,3],7).astype(np.float32),1.2)
    a*=1-top*np.clip((l-75)/40,0,1)
    f[...,3]=a.clip(0,255); w.stdin.write(f.tobytes())
w.stdin.close();w.wait()
