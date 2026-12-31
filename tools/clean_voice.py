"""Clean a noisy voice recording. The input is never changed.

  python3 tools/clean_voice.py <video or audio> <out.wav> [strength]

The default settings were approved by the user on 2027-01-01 for every video: do not change them without asking.

strength: how many dB of noise to remove, default 30. Lower it (15-20) if the voice sounds
watery or words go missing; 100 removes everything and can eat quiet words.
Prints voice level, noise floor and the gap between them, before and after (a bigger gap is cleaner).
"""
import array, json, math, os, re, subprocess, sys, tempfile

DF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bin", "deep-filter")
# rumble out, less boxiness, more clarity and air, tame harsh S sounds, then even out loud and quiet words
TONE = ("highpass=f=75,equalizer=f=260:t=q:w=1.0:g=-2.5,equalizer=f=3400:t=q:w=1.1:g=2.5,highshelf=f=9000:g=2.5,"
        "deesser=i=0.25,acompressor=threshold=-30dB:ratio=3:attack=6:release=140:makeup=1")
TARGET = "I=-14.5:TP=-1.8:LRA=9"

def ff(*a):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-y", *a], capture_output=True)
    if r.returncode: sys.exit(r.stderr.decode()[-1500:])
    return r

def levels(path):
    raw = ff("-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-").stdout
    a = array.array("h", raw)
    db = sorted(20 * math.log10(max(1, math.sqrt(sum(v * v for v in a[i:i + 800]) / 800)) / 32768) for i in range(0, len(a) - 800, 800))
    return db[int(.9 * (len(db) - 1))], db[int(.08 * (len(db) - 1))]

def main(src, out, strength="30"):
    with tempfile.TemporaryDirectory() as d:
        ff("-v", "error", "-i", src, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", f"{d}/in.wav")
        subprocess.run([DF, "-D", "-a", strength, "-o", f"{d}/o", f"{d}/in.wav"], check=True, capture_output=True)
        # two passes with linear gain: one-pass loudnorm turns the noise up in every pause
        log = ff("-i", f"{d}/o/in.wav", "-af", f"{TONE},loudnorm={TARGET}:print_format=json", "-f", "null", "-").stderr.decode()
        m = json.loads(re.search(r"\{[^{}]*\}\s*$", log[:log.rindex("}") + 1]).group())
        gain = -14.5 - float(m["input_i"])
        ff("-v", "error", "-i", f"{d}/o/in.wav", "-af", f"{TONE},volume={gain:.2f}dB,alimiter=limit=0.8:attack=3:release=60:level=false", "-ar", "48000", "-c:a", "pcm_s16le", out)
        for name, f in (("before", f"{d}/in.wav"), ("after", out)):
            v, n = levels(f); print(f"{name:7} voice {v:6.1f} dB   noise {n:6.1f} dB   gap {v - n:5.1f} dB")
        n0, n1 = (len(ff("-v", "error", "-i", f, "-f", "s16le", "-ac", "1", "-").stdout) for f in (f"{d}/in.wav", out))
        assert abs(n0 - n1) < 9600, "length changed: sound would drift from the picture"

if __name__ == "__main__":
    if len(sys.argv) not in (3, 4): sys.exit(__doc__)
    main(*sys.argv[1:])
