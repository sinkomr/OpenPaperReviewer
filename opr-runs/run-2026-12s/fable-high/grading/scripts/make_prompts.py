"""Fill grader_brief.md for each bundle and copy the checker in. Usage: make_prompts.py <scratch_dir>.
Reads bundle.json only (never key.json), so a prompt cannot carry arm names."""
import glob, json, os, shutil, sys

G = sys.argv[1]
H = os.path.dirname(os.path.abspath(__file__))
T = open(f"{H}/../grader_brief.md").read()
for d in sorted(glob.glob(f"{G}/2*")):
    L = sorted(json.load(open(f"{d}/bundle.json"))["reviews"])
    names = ", ".join(L[:-1]) + " and " + L[-1]
    words = {2: "Two", 3: "Three", 4: "Four"}[len(L)]
    p = (T.replace("{N}", words).replace("{LABELS}", names).replace("{DIR}", d)
         .replace("{ISSUE_LABEL_KEYS}", ", ".join(f'"{l}": {{"claims": [], "severity": "...", "status": "...", "note": null}}' for l in L))
         .replace("{COMPARE_LABEL_KEYS}", ", ".join(f'"{l}": "..."' for l in L))
         .replace("{BEST_ENUM}", "|".join(L + ["tie"])))
    assert "{" + "DIR" not in p and "{LABELS}" not in p
    open(f"{d}/prompt.txt", "w").write(p)
    shutil.copy(f"{H}/check_grade.py", f"{d}/check_grade.py")
    print(os.path.basename(d), L)
