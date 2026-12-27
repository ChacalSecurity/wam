#!/usr/bin/env python3
"""
Genera los artefactos de WAM (Wetware Adversarial Matrix) a partir de los CSV de data/:

  stix/wam.json                 Bundle STIX 2.1 compatible con MITRE ATT&CK Navigator
  layers/*.json                 Capas de Navigator (reversibilidad, madurez, tiempo, capas)
  docs/tecnicas/W-Txxxx.md      Una ficha por técnica
  docs/matriz.md                Vista de la matriz en Markdown

Uso:
  python3 scripts/build.py --repo USUARIO/REPOSITORIO [--branch main]

Solo usa la biblioteca estándar de Python 3.8+.
Los identificadores STIX son deterministas (uuid5): regenerar no cambia los IDs.
"""
import argparse
import csv
import json
import re
import unicodedata
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

VERSION = "0.1"
DOMAIN = "wam"                      # identificador de dominio en Navigator
NAV_DATA_VERSION = "1"              # Navigator exige un número de versión de datos
NAV_APP_VERSION = "5.1.0"
LAYER_FORMAT = "4.5"
KILL_CHAIN = "wetware-adversarial-matrix"
SOURCE = "wam"
NS = uuid.UUID("6d1f3c2e-9a7b-4c1e-8f2a-5b3c4d5e6f70")  # espacio de nombres fijo de WAM
CREATED = "2026-12-16T00:00:00.000Z"

def sid(kind, key):
    return f"{kind}--{uuid.uuid5(NS, f'{kind}:{key}')}"

def read_csv(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def slug(text):
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

def gh_anchor(heading):
    """Ancla tal como la genera GitHub para un título Markdown, codificada como URI válida."""
    from urllib.parse import quote
    a = re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")
    return quote(a, safe="-_")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="TU_USUARIO/wam",
                    help="usuario/repositorio de GitHub donde se publicará")
    ap.add_argument("--branch", default="main")
    ap.add_argument("--author", default="ChacalSecurity",
                    help="nombre que figura como autor (identity STIX)")
    args = ap.parse_args()

    repo_url = f"https://github.com/{args.repo}"
    raw_base = f"https://raw.githubusercontent.com/{args.repo}/{args.branch}"
    blob_base = f"{repo_url}/blob/{args.branch}"
    bundle_url = f"{raw_base}/stix/wam.json"
    modified = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")

    tactics = read_csv("tacticas.csv")
    layers_meta = read_csv("capas.csv")
    techniques = read_csv("tecnicas.csv")

    by_tactic_name = {t["tactica"]: t for t in tactics}
    layer_names = {l["capa"] for l in layers_meta}
    errors = []
    seen = set()
    for t in techniques:
        if t["id"] in seen:
            errors.append(f"ID duplicado: {t['id']}")
        seen.add(t["id"])
        if t["tactica"] not in by_tactic_name:
            errors.append(f"{t['id']}: táctica desconocida '{t['tactica']}'")
        if t["capa"] not in layer_names:
            errors.append(f"{t['id']}: capa desconocida '{t['capa']}'")
    if errors:
        raise SystemExit("Errores en data/:\n  " + "\n  ".join(errors))

    identity_id = sid("identity", args.author)
    common = {
        "spec_version": "2.1",
        "created": CREATED,
        "modified": modified,
        "created_by_ref": identity_id,
    }
    objects = [{
        "type": "identity",
        "id": identity_id,
        "spec_version": "2.1",
        "created": CREATED,
        "modified": modified,
        "name": args.author,
        "identity_class": "organization",
    }]

    tactic_ids = []
    for t in tactics:
        tid = sid("x-mitre-tactic", t["id"])
        tactic_ids.append(tid)
        objects.append({
            "type": "x-mitre-tactic",
            "id": tid,
            **common,
            "name": t["tactica"],
            "description": f"{t['objetivo']}. Origen: {t['origen']}.",
            "x_mitre_shortname": t["shortname"],
            "x_mitre_domains": [DOMAIN],
            "x_mitre_version": VERSION,
            "external_references": [{
                "source_name": SOURCE,
                "external_id": t["id"],
                "url": f"{blob_base}/docs/matriz.md#{gh_anchor(t['tactica'])}",
            }],
        })

    objects.append({
        "type": "x-mitre-matrix",
        "id": sid("x-mitre-matrix", "wam"),
        **common,
        "name": "WAM - Wetware Adversarial Matrix",
        "description": ("Matriz de tácticas y técnicas adversarias contra sistemas de "
                        "computación biológica (organoides, cultivos neuronales, WaaS). "
                        f"Versión {VERSION}. Matriz conceptual, sin parámetros operativos."),
        "tactic_refs": tactic_ids,
        "x_mitre_domains": [DOMAIN],
        "x_mitre_version": VERSION,
        "external_references": [{"source_name": SOURCE, "external_id": "WAM", "url": repo_url}],
    })

    for t in techniques:
        tac = by_tactic_name[t["tactica"]]
        ref = [{
            "source_name": SOURCE,
            "external_id": t["id"],
            "url": f"{blob_base}/docs/tecnicas/{t['id']}.md",
        }]
        ap_id = sid("attack-pattern", t["id"])
        desc = t["descripcion"]
        if t["analogo"] and t["analogo"] != "—":
            desc += f"\n\nAnálogo: {t['analogo']}."
        desc += (f"\n\nMadurez: {t['madurez']}. Reversibilidad del impacto: {t['reversibilidad']}. "
                 f"Tiempo hasta el impacto: {t['tiempo_impacto']}.")
        objects.append({
            "type": "attack-pattern",
            "id": ap_id,
            **common,
            "name": t["tecnica"],
            "description": desc,
            "kill_chain_phases": [{"kill_chain_name": KILL_CHAIN, "phase_name": tac["shortname"]}],
            "external_references": ref,
            "x_mitre_platforms": [t["capa"]],
            "x_mitre_domains": [DOMAIN],
            "x_mitre_is_subtechnique": False,
            "x_mitre_detection": t["deteccion"],
            "x_mitre_version": VERSION,
            "x_wam_madurez": t["madurez"],
            "x_wam_reversibilidad": t["reversibilidad"],
            "x_wam_tiempo_impacto": t["tiempo_impacto"],
            "x_wam_analogo": t["analogo"],
        })
        mid = t["id"].replace("W-T", "W-M")
        coa_id = sid("course-of-action", mid)
        objects.append({
            "type": "course-of-action",
            "id": coa_id,
            **common,
            "name": f"Mitigación de {t['id']}",
            "description": t["mitigacion"],
            "x_mitre_domains": [DOMAIN],
            "x_mitre_version": VERSION,
            "external_references": [{"source_name": SOURCE, "external_id": mid,
                                     "url": f"{blob_base}/docs/tecnicas/{t['id']}.md#{gh_anchor('Mitigación')}"}],
        })
        objects.append({
            "type": "relationship",
            "id": sid("relationship", f"{mid}-mitigates-{t['id']}"),
            **common,
            "relationship_type": "mitigates",
            "source_ref": coa_id,
            "target_ref": ap_id,
        })

    bundle = {"type": "bundle", "id": sid("bundle", f"wam-{VERSION}"), "objects": objects}
    out = ROOT / "stix" / "wam.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(bundle, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # ---------------- Capas de Navigator ----------------
    def layer(name, description, score_fn, gradient, legend, comment_fn=None, color_fn=None):
        techs = []
        for t in techniques:
            tac = by_tactic_name[t["tactica"]]
            entry = {
                "techniqueID": t["id"],
                "tactic": tac["shortname"],
                "enabled": True,
                "showSubtechniques": False,
                "metadata": [
                    {"name": "Capa", "value": t["capa"]},
                    {"name": "Madurez", "value": t["madurez"]},
                    {"name": "Reversibilidad", "value": t["reversibilidad"]},
                    {"name": "Tiempo hasta el impacto", "value": t["tiempo_impacto"]},
                    {"name": "Análogo", "value": t["analogo"]},
                ],
            }
            if score_fn:
                entry["score"] = score_fn(t)
            if color_fn:
                entry["color"] = color_fn(t)
            if comment_fn:
                entry["comment"] = comment_fn(t)
            techs.append(entry)
        obj = {
            "name": name,
            "versions": {"attack": NAV_DATA_VERSION, "navigator": NAV_APP_VERSION, "layer": LAYER_FORMAT},
            "domain": DOMAIN,
            "customDataURL": bundle_url,
            "description": description,
            "sorting": 3 if score_fn else 0,   # 3 = puntuación descendente
            "layout": {"layout": "side", "aggregateFunction": "average", "showID": True,
                       "showName": True, "showAggregateScores": False, "countUnscored": False,
                       "expandedSubtechniques": "none"},
            "hideDisabled": False,
            "techniques": techs,
            "legendItems": legend,
            "showTacticRowBackground": True,
            "tacticRowBackground": "#1f2937",
            "selectTechniquesAcrossTactics": True,
            "selectSubtechniquesWithParent": False,
            "selectVisibleTechniques": False,
            "metadata": [{"name": "Versión WAM", "value": VERSION},
                         {"name": "Repositorio", "value": repo_url}],
            "links": [{"label": "Repositorio WAM", "url": repo_url}],
        }
        if gradient:
            obj["gradient"] = gradient
        return obj

    rev = {"Irreversible": 3, "Parcial": 2, "Reversible": 1, "No aplica": 0}
    mad = {"Demostrado (análogo)": 3, "Plausible": 2, "Especulativo": 1}
    tim = {"Minutos": 4, "Horas": 3, "Días": 2, "Semanas": 1, "No aplica": 0}
    layer_color = {l["capa"]: l["color"] for l in layers_meta}

    layers = {
        "wam-reversibilidad.json": layer(
            "WAM v0.1 · Reversibilidad del impacto",
            "Puntuación: 3 irreversible, 2 parcial, 1 reversible, 0 no aplica (técnica habilitadora).",
            lambda t: rev[t["reversibilidad"]],
            {"colors": ["#ffffff", "#fde68a", "#fb923c", "#dc2626"], "minValue": 0, "maxValue": 3},
            [{"label": "Irreversible", "color": "#dc2626"}, {"label": "Parcial", "color": "#fb923c"},
             {"label": "Reversible", "color": "#fde68a"}, {"label": "No aplica", "color": "#ffffff"}],
            comment_fn=lambda t: t["descripcion"]),
        "wam-madurez.json": layer(
            "WAM v0.1 · Madurez",
            "Puntuación: 3 demostrado en entornos análogos, 2 plausible, 1 especulativo.",
            lambda t: mad[t["madurez"]],
            {"colors": ["#e5e7eb", "#fcd34d", "#ef4444"], "minValue": 1, "maxValue": 3},
            [{"label": "Demostrado (análogo)", "color": "#ef4444"}, {"label": "Plausible", "color": "#fcd34d"},
             {"label": "Especulativo", "color": "#e5e7eb"}],
            comment_fn=lambda t: t["descripcion"]),
        "wam-tiempo-impacto.json": layer(
            "WAM v0.1 · Tiempo hasta el impacto",
            "Puntuación: 4 minutos, 3 horas, 2 días, 1 semanas, 0 no aplica.",
            lambda t: tim[t["tiempo_impacto"]],
            {"colors": ["#ffffff", "#bfdbfe", "#fde047", "#fb923c", "#dc2626"], "minValue": 0, "maxValue": 4},
            [{"label": "Horas", "color": "#fb923c"}, {"label": "Días", "color": "#fde047"},
             {"label": "Semanas", "color": "#bfdbfe"}, {"label": "No aplica", "color": "#ffffff"}],
            comment_fn=lambda t: t["descripcion"]),
        "wam-capas.json": layer(
            "WAM v0.1 · Capas",
            "Color por capa principal de la técnica. Las capas también funcionan como filtro de plataforma.",
            None, None,
            [{"label": l["capa"], "color": l["color"]} for l in layers_meta],
            comment_fn=lambda t: t["descripcion"],
            color_fn=lambda t: layer_color[t["capa"]]),
    }
    ldir = ROOT / "layers"
    ldir.mkdir(exist_ok=True)
    for fname, obj in layers.items():
        (ldir / fname).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # ---------------- Documentación ----------------
    ddir = ROOT / "docs" / "tecnicas"
    ddir.mkdir(parents=True, exist_ok=True)
    for t in techniques:
        tac = by_tactic_name[t["tactica"]]
        md = f"""# {t['id']} · {t['tecnica']}

| Atributo | Valor |
|---|---|
| Táctica | {tac['id']} {t['tactica']} |
| Capa | {t['capa']} |
| Madurez | {t['madurez']} |
| Reversibilidad del impacto | {t['reversibilidad']} |
| Tiempo hasta el impacto | {t['tiempo_impacto']} |
| Análogo | {t['analogo']} |

## Descripción

{t['descripcion']}

## Detección

{t['deteccion']}

## Mitigación

{t['mitigacion']}

## Evidencia y referencias

_Pendiente. Toda técnica debe citar al menos una fuente que sostenga su madurez
(incidente análogo, publicación o razonamiento técnico documentado)._

---
[Volver a la matriz](../matriz.md) · WAM v{VERSION}
"""
        (ddir / f"{t['id']}.md").write_text(md, encoding="utf-8")

    lines = [f"# Matriz WAM v{VERSION}", "",
             "Vista en Markdown de la matriz. La versión interactiva se abre en ATT&CK Navigator "
             "(ver el README).", ""]
    for tac in tactics:
        lines += [f"## {tac['tactica']}", "", f"**{tac['id']}** · {tac['objetivo']}. _Origen: {tac['origen']}._", "",
                  "| ID | Técnica | Capa | Madurez | Reversibilidad |", "|---|---|---|---|---|"]
        for t in techniques:
            if t["tactica"] == tac["tactica"]:
                lines.append(f"| [{t['id']}](tecnicas/{t['id']}.md) | {t['tecnica']} | {t['capa']} | "
                             f"{t['madurez']} | {t['reversibilidad']} |")
        lines.append("")
    (ROOT / "docs" / "matriz.md").write_text("\n".join(lines), encoding="utf-8")

    nav_link = ("https://mitre-attack.github.io/attack-navigator/"
                f"#bundleURL={bundle_url}&version={NAV_DATA_VERSION}&domain={DOMAIN}")
    (ROOT / "docs" / "navigator-url.txt").write_text(nav_link + "\n", encoding="utf-8")

    # Sustituye el marcador de repositorio en la documentación (solo la primera vez)
    if args.repo != "TU_USUARIO/wam":
        for doc in ("README.md", "CONTRIBUTING.md"):
            f = ROOT / doc
            if f.exists():
                f.write_text(f.read_text(encoding="utf-8").replace("TU_USUARIO/wam", args.repo),
                             encoding="utf-8")

    n_coa = sum(1 for o in objects if o["type"] == "course-of-action")
    print(f"OK · {len(tactics)} tácticas · {len(techniques)} técnicas · {n_coa} mitigaciones "
          f"· {len(objects)} objetos STIX · {len(layers)} capas")
    print(f"Bundle:    {bundle_url}")
    print(f"Navigator: {nav_link}")

if __name__ == "__main__":
    main()
