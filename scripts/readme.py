"""Builds README.md, so the light, dark, phone and reduced-motion variants stay in step."""
from cards import CARDS
from draw import ROOT

ME = "https://github.com/demonjd2026-afk"


def pic(name, alt, width, small=False):
    out = ["<picture>"]
    if small:
        out += [f'<source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/{name}-small-dark.svg">',
                f'<source media="(max-width: 600px)" srcset="assets/{name}-small-light.svg">']
    out += [f'<source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">',
            f'<img src="assets/{name}-light.svg" width="{width}" alt="{alt}">', "</picture>"]
    return "".join(out)


hero = ('<picture><source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/hero-dark-still.webp">'
        '<source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-light-still.webp">'
        '<source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.webp">'
        '<img src="assets/hero-light.webp" width="100%" alt="Jayanth Dolai. A glass gate sweeps across the name: red shards go in, solid letters come out."></picture>')
cards = "\n".join(f'<a href="{ME}/{slug}">{pic(slug, f"{name}: {line} {proof}.", 410)}</a>' for slug, name, line, proof, _ in CARDS)

README = f"""<p align="center">{hero}</p>

<h3 align="center">I build AI that has to prove its work before it acts.</h3>

<p align="center">Forward Deployed Engineer at Optum / UnitedHealth Group. Outside work I ship agents, developer tools and data platforms, and nearly all of them ask the same question: how do you know it's right?</p>

<p align="center">
<a href="https://demonjd2026-afk.github.io/">{pic("link-site", "Open my portfolio", 260)}</a>
<a href="https://www.linkedin.com/in/jayanth-dolai-7b115213a/">{pic("link-linkedin", "Connect on LinkedIn", 260)}</a>
</p>

## Things that prove themselves

Each picture shows how the project works. Red is unproven, blue is proven. Pick one to open its code.

<p align="center">
{cards}
</p>

<details>
<summary><b>More builds, most of them live</b></summary>
<br>

| Project | What it does | Try it |
| :-- | :-- | :-- |
| [Precedent]({ME}/precedent) | Decision memory for Jira: warns when new work would reverse an old decision | [Demo](https://youtu.be/HB8RnSnJa-A) |
| [Ledgerline]({ME}/ledgerline) | Checks a merchant's books against PayPal and acts within their rules | [Demo](https://youtu.be/cKiMP7jMIPw) |
| [Countersign]({ME}/countersign) | The AI reads the receipt, code signs off on every number | [Live](https://countersign-pi.vercel.app/) |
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

## The last twelve months

<p align="center">{pic("pulse", "Contributions over the last year, one line per day, redrawn daily.", "100%", True)}</p>

## How I got here

<p align="center">{pic("career", "2015 NIT Trichy, 2020 Software Engineer, 2025 Senior Software Engineer, 2026 Forward Deployed Engineer.", "100%", True)}</p>

- **Forward Deployed Engineer, Cohort 5** at UnitedHealth Group: one of 30 people selected from India.
- **Merged into [github/awesome-copilot](https://github.com/github/awesome-copilot/pull/6918)**, GitHub's own collection of agents and instructions.
- **Judges' Favorite** in Microsoft's [Fabric Ontology Innovation Contest](https://community.fabric.microsoft.com/discussions/fiq_fabric_iq_gallery/beyond-time-management-an-ontology-for-personal-energy/5176511#M18).
- **Certified** by Microsoft (Azure AI Apps and Agents, Fabric Data Engineer, Fabric Analytics Engineer, SQL AI Developer), Databricks (Data Engineer, Generative AI Engineer) and Oracle (OCI Foundations).

## What I work with

| Area | Tools I reach for |
| :-- | :-- |
| **Agents** | LangGraph, Model Context Protocol, evals and guardrails, voice agents |
| **Languages** | Python, Java, TypeScript, SQL |
| **Data** | Databricks, Microsoft Fabric, Spark, Kafka, PostgreSQL, MongoDB |
| **Platform** | Kubernetes, Azure, Terraform, Airflow, GitHub Actions |

<p align="center">Got a problem where being wrong is expensive? <a href="https://www.linkedin.com/in/jayanth-dolai-7b115213a/">Tell me about it.</a></p>
"""
(ROOT / "README.md").write_text(README, "utf-8")
