"""Redraws the contribution pulse from GitHub's own data.

python scripts/pulse.py            draw from data/pulse.json
python scripts/pulse.py --fetch    read the last year from the GitHub API first
python scripts/pulse.py --commit   also commit the result through the API, so the commit is signed
"""
import base64
import datetime as dt
import json
import os
import subprocess
import sys
import urllib.request

from draw import ROOT, THEMES, Svg

DATA = ROOT / "data" / "pulse.json"


def graphql(query, **variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": query, "variables": variables}).encode(),
        {"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        out = json.load(r)
    if out.get("errors"):
        sys.exit(f"GitHub API error: {out['errors']}")
    return out["data"]


def fetch():
    q = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
           weeks{contributionDays{date contributionCount}}}}}}"""
    cal = graphql(q, u=os.environ["GITHUB_REPOSITORY_OWNER"])["user"]["contributionsCollection"]["contributionCalendar"]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    DATA.write_text(json.dumps({"start": days[0]["date"], "counts": [d["contributionCount"] for d in days]}) + "\n", "utf-8")


def draw(theme, small):
    data = json.loads(DATA.read_text("utf-8"))
    start, counts = dt.date.fromisoformat(data["start"]), data["counts"]
    total, peak = sum(counts), max(counts)
    top = start + dt.timedelta(days=counts.index(peak))
    W, H, m = (420, 300, 24) if small else (836, 272, 32)
    s = Svg(W, H, theme, f"{total:,} contributions in the last year. Busiest day: {peak}, on {top:%d %B %Y}.")
    t, base = s.t, H - 52
    size = 40 if small else 46
    x = s.text(m, 62, f"{total:,}", size, face="bold")
    s.text(m if small else x + 14, 88 if small else 62, "contributions in the last year", 16, fill="soft")
    span, tall = W - 2 * m, 104 if small else 112
    step = span / len(counts)
    dim, lit = [], []
    for i, c in enumerate(counts):
        x = m + (i + .5) * step
        if c:
            h = 5 + (tall - 5) * (c / peak) ** .55
            lit.append(f"M{x:.1f} {base}V{base - h:.1f}")
        else:
            dim.append(f"M{x:.1f} {base}v-2.5")
    sw = max(step * .72, .9)
    s.add(f'<path d="{"".join(dim)}" stroke="{t["dim"]}" stroke-width="{sw:.2f}"/>')
    bars = "".join(lit)
    s.defs.append(f'<linearGradient id="up" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="{base}" y2="{base - tall}"><stop offset="0" stop-color="{t["ice"]}"/><stop offset=".55" stop-color="{t["ice"]}"/><stop offset="1" stop-color="{t["text"]}"/></linearGradient>'
                  f'<linearGradient id="beam"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".85" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
                  f'<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect class="scan" y="0" width="120" height="{H}" fill="url(#beam)"/></mask>')
    s.add(f'<path d="{bars}" stroke="url(#up)" stroke-width="{sw:.2f}" opacity=".8"/>')
    s.add(f'<g mask="url(#m)"><path d="{bars}" stroke="{t["ice"]}" stroke-width="{sw * 4:.2f}" opacity="{t["halo"]}"/><path d="{bars}" stroke="{t["text"]}" stroke-width="{sw * 1.3:.2f}"/></g>')
    s.css.append(f".scan{{transform:translateX(-130px);animation:scan 8s infinite linear}}@keyframes scan{{to{{transform:translateX({W + 10}px)}}}}")
    px = m + (counts.index(peak) + .5) * step
    label = f"{peak} on {top.day} {top:%B}"
    right = px + s.width(label, 14, "bold") + 14 > W - m
    s.text(px - 9 if right else px + 9, base - tall + 9, label, 14, fill="text", face="bold", anchor="end" if right else "start")
    for i in range(len(counts)):
        d = start + dt.timedelta(days=i)
        if d.day == 1 and (not small or d.month % 3 == 1) and m + i * step < W - m - 22:
            s.text(m + i * step, base + 24, f"{d:%b}", 13, fill="soft")
    s.save(f"pulse{'-small' if small else ''}-{theme}.svg")


def commit():
    files = [DATA] + sorted((ROOT / "assets").glob("pulse*.svg"))
    adds = [{"path": f.relative_to(ROOT).as_posix(), "contents": base64.b64encode(f.read_bytes()).decode()} for f in files]
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    if not subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT, text=True).strip():
        return print("Nothing changed.")
    graphql("mutation($i:CreateCommitOnBranchInput!){createCommitOnBranch(input:$i){commit{oid}}}", i={
        "branch": {"repositoryNameWithOwner": os.environ["GITHUB_REPOSITORY"], "branchName": os.environ["GITHUB_REF_NAME"]},
        "message": {"headline": "Update contribution pulse"}, "expectedHeadOid": head, "fileChanges": {"additions": adds}})


if __name__ == "__main__":
    if "--fetch" in sys.argv:
        fetch()
    for theme in THEMES:
        for small in (False, True):
            draw(theme, small)
    if "--commit" in sys.argv:
        commit()
