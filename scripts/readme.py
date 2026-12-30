"""Builds README.md. The first part is a grid of tiles whose gaps are part of the images, so nothing may sit between them."""
from draw import ROOT

ME = "https://github.com/demonjd2026-afk"
PROJECTS = [
    ("lamplighter", "Lamplighter", "an on-call engineer agent that fixes an outage, then proves the fix on live traffic. 30 of 30 test runs handled, 0 wrong actions."),
    ("spark-gate", "Spark Gate", "a CI gate that blocks a model upgrade when your agent would behave worse. 150 of 150 seeded faults caught, 0 false alarms."),
    ("headroom", "Headroom", "step inside a real transformer in XR and pull out one of its attention heads. All 1,000,000 possible inputs checked."),
    ("firedrill", "Firedrill", "an agent runtime that rehearses crash recovery before it sends a payment. 51 crash tests, same end state every time."),
    ("quern", "Quern", "a typed language for data pipelines, where data bugs are compile errors. 84 tests, two back ends that must agree."),
    ("khetsat", "KhetSat", "replays crop rotations through NASA weather data and tells farmers which holds up. 45 years replayed, in seven languages."),
    ("knotwatch", "knotwatch", "finds deadlocks on QNX OS 8.0, including ones that have not happened yet. Demo deadlock caught one second after it hit."),
    ("callward", "Callward", "phone agents that learn from every attempt to con them. Four guards, one vault. 12 attack types replayed against each guard."),
]


def image(name, alt, width, small=False, ext="svg", still=False):
    out = "<picture>"
    if still:
        out += (f'<source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/{name}-small-still.webp">'
                f'<source media="(prefers-reduced-motion: reduce)" srcset="assets/{name}-still.webp">')
    if small:
        out += f'<source media="(max-width: 600px)" srcset="assets/{name}-small.{ext}">'
    return out + f'<img src="assets/{name}.{ext}" width="{width}" align="top" alt="{alt}"></picture>'


SITE, IN = "https://demonjd2026-afk.github.io/", "https://www.linkedin.com/in/jayanth-dolai-7b115213a/"
WIDE = {"headroom", "khetsat"}
tiles = "".join(
    [f'<a href="{SITE}">{image("hero", "Jayanth Dolai, Forward Deployed Engineer at Optum. I build AI that has to prove its work before it acts.", 800, True, "webp", True)}</a>',
     f'<a href="{SITE}">{image("portfolio", "Open my portfolio", 400)}</a>', f'<a href="{IN}">{image("linkedin", "Connect on LinkedIn", 400)}</a>']
    + [f'<a href="{ME}/{slug}">{image(slug, f"{name}: {line}", 800 if slug in WIDE else 400, slug in WIDE)}</a>' for slug, name, line in PROJECTS]
    + [f'<a href="{ME}?tab=repositories">{image("pulse", "Contributions over the last year, one line per day, redrawn daily.", 800, True)}</a>',
       f'<a href="{IN}">{image("career", "2015 NIT Trichy, 2020 Software Engineer, 2025 Senior Engineer, now Forward Deployed Engineer.", 800, True)}</a>'])

README = f"""<p align="center">{tiles}</p>

<p align="center">Each tile shows how that project works. Amber is not proven yet. Pick one to open its code.</p>

## Track record

- **Forward Deployed Engineer, Cohort 5** at UnitedHealth Group: one of 30 people selected from India.
- **Merged into [github/awesome-copilot](https://github.com/github/awesome-copilot/pull/6918)**, GitHub's own collection of agents and instructions.
- **Judges' Favorite** in Microsoft's [Fabric Ontology Innovation Contest](https://community.fabric.microsoft.com/discussions/fiq_fabric_iq_gallery/beyond-time-management-an-ontology-for-personal-energy/5176511#M18).
- **Certified** by Microsoft (Azure AI Apps and Agents, Fabric Data Engineer, Fabric Analytics Engineer, SQL AI Developer), Databricks (Data Engineer, Generative AI Engineer) and Oracle (OCI Foundations).

## More builds

| Project | What it does | Try it |
| :-- | :-- | :-- |
| [Lacuna]({ME}/lacuna) | Finds what your credit card contract left out | [Live](https://lacuna.jayanthdolai.workers.dev) |
| [Weft]({ME}/weft) | Ask your notes a question and see exactly where the answer came from | [Demo](https://youtu.be/cZA019kHpRE) |
| [Still Nine]({ME}/still-nine) | Everyone said ok; finds the one person still working from the old time | [Live](https://still-nine.jayanthdolai.workers.dev) |
| [Hundredfold]({ME}/hundredfold) | Finds where code mixes up rupees and paise, or seconds and milliseconds | [Live](https://hundredfold.runnova.ai) |
| [Precedent]({ME}/precedent) | Decision memory for Jira: warns when new work would reverse an old decision | [Demo](https://youtu.be/HB8RnSnJa-A) |
| [Ledgerline]({ME}/ledgerline) | Checks a merchant's books against PayPal and acts within their rules | [Demo](https://youtu.be/cKiMP7jMIPw) |

<details>
<summary><b>And twelve more</b></summary>
<br>

| Project | What it does | Try it |
| :-- | :-- | :-- |
| [Countersign]({ME}/countersign) | The AI reads the receipt, code signs off on every number | [Live](https://countersign-pi.vercel.app/) |
| [Winnow]({ME}/winnow) | Checks recruiting clinical trials against your situation, in your own browser | [Live](https://winnow-trials.jayanthdolai.workers.dev/) |
| [Standby]({ME}/standby) | Plan a live show cue by cue, then run it to the second | [Live](https://demonjd2026-afk.github.io/standby/) |
| [Untaught]({ME}/untaught) | Shows parents whether tutoring worked, or grades just went up | [Live](https://untaught-pied.vercel.app) |
| [Alcove]({ME}/alcove) | A private, encrypted space for each person on a shared phone | [Live](https://alcove-cyan.vercel.app) |
| [Bol Bahi]({ME}/bol-bahi) | A voice-first ledger for women's self-help groups, in six languages | [Live](https://bol-bahi-kf5q.onrender.com/) |
| [Spillikin]({ME}/Spillikin) | Column lineage that coding agents check before they edit a model | [Live](https://demonjd2026-afk.github.io/Spillikin/) |
| [Truecast]({ME}/truecast) | Football commentary where a verifier checks every line against the event log | [Code]({ME}/truecast) |
| [Wayglow]({ME}/wayglow) | A daily Reddit game: one dark valley, lit by everyone who walks it | [Demo](https://youtu.be/Z7c8exRwXyk) |
| [NYC Mobility]({ME}/nyc-mobility-fabric) | Ask questions of live New York transit data in plain English | [Live](https://nyc-mta-realtime-ai.streamlit.app/) |
| [GridSense]({ME}/gridsense) | Live grid carbon intensity, with a 24-hour forecast | [Live](https://gridsense-carbon.streamlit.app) |
| [GlobalWatch]({ME}/globalwatch-fabric) | World air quality, streaming and historical, with hazard alerts | [Live](https://globalwatch-fabric.streamlit.app/) |

</details>

## Toolbox

**Agents** LangGraph, Model Context Protocol, evals and guardrails, voice agents<br>
**Languages** Python, Java, TypeScript, SQL<br>
**Data** Databricks, Microsoft Fabric, Spark, Kafka, PostgreSQL, MongoDB<br>
**Platform** Kubernetes, Azure, Terraform, Airflow, GitHub Actions

<sub>Every tile is drawn by the Python in [scripts](scripts). The contribution chart redraws itself every night.</sub>
"""
(ROOT / "README.md").write_text(README, "utf-8")
