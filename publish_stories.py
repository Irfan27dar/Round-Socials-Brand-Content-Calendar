"""Copy finished story artwork into the calendar: stories/<handle>/NN.jpg -> grids/<folder>-stories/NN.jpg, then run build_grid.py."""
import json, os, re, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
for p in sorted(f for f in os.listdir(f"{H}/stories") if f.endswith(".plan.json")):
    plan = json.load(open(f"{H}/stories/{p}")); src = f"{H}/stories/{plan['handle']}"; dst = f"{H}/grids/{plan['folder']}-stories"
    if not os.path.isdir(src): continue
    fs = sorted(f for f in os.listdir(src) if re.fullmatch(r"\d\d\.jpg", f))
    if not fs: continue
    os.makedirs(dst, exist_ok=True)
    for f in fs: shutil.copy2(f"{src}/{f}", f"{dst}/{f}")
    print(plan["handle"], len(fs))
subprocess.run([sys.executable, f"{H}/build_grid.py"], cwd=H, check=True)
