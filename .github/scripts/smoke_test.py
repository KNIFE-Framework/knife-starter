"""Skúška príkazov knife.py. Zakladá skúšobné záznamy, spúšťaj len v CI alebo v kópii."""
import os, re, shutil, signal, subprocess, sys, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PORT = "3123"
os.environ["KNIFE_AUTHOR"] = "Skusobny Autor"  # CI nemá git user.name


def knife(*args):
    print("::group::knife.py " + " ".join(a.encode("ascii", "replace").decode() for a in args), flush=True)
    subprocess.check_call([sys.executable, "knife.py", *args], cwd=ROOT)
    print("::endgroup::", flush=True)


def wait_for(check, what, seconds=180):
    end = time.time() + seconds
    while time.time() < end:
        if check():
            return print("OK:", what, flush=True)
        time.sleep(2)
    sys.exit(f"ZLYHALO: {what}")


def responds():
    try:
        return urllib.request.urlopen(f"http://localhost:{PORT}/", timeout=5).status == 200
    except OSError:
        return False


# nenastavený klon nedovolí zakladať záznamy, po setup áno
assert subprocess.call([sys.executable, "knife.py", "new", "knife", "Skoro"], cwd=ROOT) == 1, "new prešiel bez setup"
knife("setup", "--yes", "--author", "Skusobny Autor", "--title", "Skusobny Web")
assert not (ROOT / ".github/dependabot.yml").exists(), "dependabot ostal v kópii"
assert "setup:start" not in (ROOT / "README.md").read_text(encoding="utf-8"), "oznam v README ostal"

for kind in ("knife", "sdlc", "7ds", "q12"):
    knife("new", kind, "Skúška čšž")
knife("new", "knife", "Second", "--locale", "en")
for page in (ROOT / "content/docs/sk/knifes").glob("K*/index.md"):
    assert 'author: "Skusobny Autor"' in page.read_text(encoding="utf-8"), f"nesprávny autor: {page}"

# kurzy: druhý kurz vznikne bez zásahu do skillov, neúplný kurz neprejde kontrolou
courses = ROOT / "content/docs/sk/courses"
knife("new", "course", "Skúška kurzu")
second = next(courses.glob("COUR_*_Skuska_kurzu"))
(second / "_kviz.md").write_text("## L1\n\n" + "".join(f"{n}. TAJNY-KLUC-{n}\n" for n in range(1, 6)), encoding="utf-8")
knife("check")
spec = (second / "module.yml").read_bytes()
(second / "module.yml").write_bytes(spec + b"  - L9-chyba.md\n")
assert subprocess.call([sys.executable, "knife.py", "check"], cwd=ROOT) == 1, "neúplný kurz prešiel kontrolou"
(second / "module.yml").write_bytes(spec)
for skill in (ROOT / ".claude/skills").glob("*/SKILL.md"):
    assert not re.search(r"COUR_\d{3}|KNIFES.Fundamentals", skill.read_text(encoding="utf-8")), f"skill pozná konkrétny kurz: {skill}"
assert [p.name for p in (ROOT / "content/docs/sk").iterdir() if p.name.lower() == "7ds"] == ["7Ds"], "dva priečinky 7Ds"
knife("overview")
subprocess.check_call(["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "--allow-empty",
                       "-qm", "Skuska dennika <b> {x} [y](z)", "-m", "dlhsi zapis"], cwd=ROOT)


def overviews():
    return {p: p.read_bytes() for p in (ROOT / "content/docs").glob("*/knifes/knifes_overview/*.md")}


before = overviews()
knife("overview")
assert before and overviews() == before, "prehľady sa pri druhom behu zmenili"
knife("check")
knife("build")
built = ROOT / "publishing/docusaurus/build"
assert (built / "index.html").is_file(), "chýba zostavený web"
web = b"".join(p.read_bytes() for p in built.rglob("*") if p.suffix in (".html", ".js", ".json"))
assert b"L1-uvod" in web or b"COUR_002" in web, "kurz chýba na webe"
assert b"Skuska dennika" in web, "denník chýba na webe"
assert b"Skusobny Web" in web, "názov webu sa nezmenil"
assert b"TAJNY-KLUC" not in web, "kvíz sa dostal na web"

windows = os.name == "nt"
server = subprocess.Popen([sys.executable, "knife.py", "dev", "--port", PORT, "--no-open"], cwd=ROOT)
try:
    wait_for(responds, "náhľad odpovedá")
    with (ROOT / "content/docs/sk/index.md").open("a", encoding="utf-8") as page:
        page.write("\nZMENA-TEST\n")
    copy = ROOT / "publishing/docusaurus/docs/sk/index.md"
    wait_for(lambda: "ZMENA-TEST" in copy.read_text(encoding="utf-8"), "zmena sa preniesla", 30)
    removed = next((ROOT / "content/docs/sk/q12").glob("Sku*"))
    shutil.rmtree(removed)
    wait_for(lambda: not (ROOT / "publishing/docusaurus/docs/sk/q12" / removed.name).exists(), "zmazanie sa prenieslo", 30)
finally:
    if windows:
        subprocess.call(["taskkill", "/F", "/T", "/PID", str(server.pid)])
    else:
        server.send_signal(signal.SIGTERM)
    server.wait(timeout=60)
if not windows:
    wait_for(lambda: not responds(), "server sa zastavil", 30)
