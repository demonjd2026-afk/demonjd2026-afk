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

from draw import PAD, ROOT, T, Tile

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


def draw(small):
    data = json.loads(DATA.read_text("utf-8"))
    start, counts = dt.date.fromisoformat(data["start"]), data["counts"]
    total, peak = sum(counts), max(counts)
    top = start + dt.timedelta(days=counts.index(peak))
    name = "pulse-small" if small else "pulse"
    W, H, m = (413, 350, 26) if small else (826, 350, 32)
    m += PAD
    s = Tile(W, H, f"{total:,} contributions in the last year. Busiest day: {peak}, on {top:%d %B %Y}.", name, (.4, .55, .72))
    base = H - 62
    x = s.text(m - 2, 82, f"{total:,}", 50 if small else 64, face="bold")
    s.text(m if small else x + 16, 110 if small else 82, "contributions in the last year", 17, fill="text")
    span, tall = W - 2 * m, 120 if small else 158
    step = span / len(counts)
    dim, lit = [], []
    for i, c in enumerate(counts):
        x = m + (i + .5) * step
        if c:
            lit.append(f"M{x:.1f} {base}V{base - 6 - (tall - 6) * (c / peak) ** .55:.1f}")
        else:
            dim.append(f"M{x:.1f} {base}v-3")
    sw = max(step * .72, .9)
    bars = "".join(lit)
    s.defs.append(f'<linearGradient id="up" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="{base}" y2="{base - tall}"><stop offset="0" stop-color="{T["blue"]}"/><stop offset=".35" stop-color="{T["ice"]}"/><stop offset="1" stop-color="{T["mint"]}"/></linearGradient>'
                  f'<linearGradient id="beam"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".85" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
                  f'<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect class="scan" width="140" height="{H}" fill="url(#beam)"/></mask>')
    s.add(f'<path d="{"".join(dim)}" stroke="#ffffff66" stroke-width="{sw:.2f}"/><path d="{bars}" stroke="url(#up)" stroke-width="{sw:.2f}"/>')
    s.add(f'<g mask="url(#m)"><path d="{bars}" stroke="{T["ice"]}" stroke-width="{sw * 4:.2f}" opacity=".5"/><path d="{bars}" stroke="#fff" stroke-width="{sw * 1.3:.2f}"/></g>')
    s.css.append(f".scan{{transform:translateX(-150px);animation:scan 7s infinite linear}}@keyframes scan{{to{{transform:translateX({W + 10}px)}}}}")
    px = m + (counts.index(peak) + .5) * step
    label = f"{peak} on {top.day} {top:%B}"
    right = px + s.width(label, 14.5, "bold") + 14 > W - m
    s.text(px - 9 if right else px + 9, base - tall + 11, label, 14.5, face="bold", anchor="end" if right else "start")
    for i in range(len(counts)):
        d = start + dt.timedelta(days=i)
        if d.day == 1 and (not small or d.month % 3 == 1) and m + i * step < W - m - 22:
            s.text(m + i * step, base + 26, f"{d:%b}", 13, fill="soft", face="mono")
    s.save(name)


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
    for small in (False, True):
        draw(small)
    if "--commit" in sys.argv:
        commit()
