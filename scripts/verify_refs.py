#!/usr/bin/env python3
"""Verify cited DOIs against Crossref (title, year, authors) and build Harvard-style references.
Input: manuscript/references/cited_dois.txt (one DOI per line, '# key' comments allowed). Output: verification.csv, references.md"""
import csv, json, subprocess, time, datetime, re
def cr(doi):
    for k in range(4):
        t = subprocess.run(["curl", "-s", "--max-time", "40", f"https://api.crossref.org/works/{doi}"], capture_output=True).stdout
        try: return json.loads(t)["message"]
        except Exception: time.sleep(2 * (k + 1))
    return None
def dc(doi):  # DataCite fallback (OSF, Zenodo)
    t = subprocess.run(["curl", "-s", "--max-time", "40", f"https://api.datacite.org/dois/{doi}"], capture_output=True).stdout
    try:
        a = json.loads(t)["data"]["attributes"]
        return dict(title=[a["titles"][0]["title"]], author=[{"family": c.get("familyName", c.get("name")), "given": c.get("givenName", "")} for c in a["creators"]],
                    issued={"date-parts": [[a["publicationYear"]]]}, **{"container-title": [a.get("publisher", "")]}, type="preprint", publisher=a.get("publisher"))
    except Exception: return None
def zen(doi):  # Zenodo API fallback for 10.5281/zenodo.N (DataCite host not reachable from the sandbox)
    if not doi.lower().startswith("10.5281/zenodo."): return None
    t = subprocess.run(["curl", "-s", "--max-time", "40", f"https://zenodo.org/api/records/{doi.split('.')[-1]}"], capture_output=True).stdout
    try:
        a = json.loads(t)["metadata"]
        return dict(title=[a["title"]], author=[{"family": c["name"].split(",")[0].strip(), "given": (c["name"].split(",")[1].strip() if "," in c["name"] else "")} for c in a["creators"]],
                    issued={"date-parts": [[int(a["publication_date"][:4])]]}, **{"container-title": ["Zenodo"]}, type="dataset", publisher="Zenodo")
    except Exception: return None
rows = []; refs = []
for line in open("manuscript/references/cited_dois.txt"):
    doi = line.split("#")[0].strip()
    if not doi: continue
    m = cr(doi); src = "crossref"
    if m is None: m = dc(doi); src = "datacite"
    if m is None: m = zen(doi); src = "zenodo"
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    if m is None: rows.append(dict(doi=doi, verified=False, source="none", accessed_utc=now)); continue
    au = m.get("author", []); yr = (m.get("issued", {}).get("date-parts") or [[None]])[0][0] or (m.get("published", {}).get("date-parts") or [[None]])[0][0]
    title = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", (m.get("title") or [""])[0])).strip(); sub = (m.get("subtitle") or [""])
    if sub and sub[0] and sub[0].lower() not in title.lower(): title += ": " + re.sub(r"\s+", " ", sub[0]).strip()
    cont = (m.get("container-title") or [""])[0] or (m.get("institution", [{}])[0].get("name", "") if m.get("institution") else "") or (m.get("publisher") or "")
    names = [f"{a.get('family', a.get('name', ''))}, {''.join(x[0] + '.' for x in re.split(r'[ -]', a.get('given', '')) if x)}".strip(", ") for a in au]
    names = names[:6] + (["et al."] if len(names) > 6 else [])
    auth = ", ".join(names[:-1]) + (", and " if len(names) > 1 and names[-1] != "et al." else ", ") + names[-1] if len(names) > 1 else (names[0] if names else (m.get("publisher") or ""))
    auth = auth.replace(", et al.", ", et al.")
    vol = m.get("volume", ""); pg = m.get("page", m.get("article-number", ""))
    ref = f"{auth} ({yr}). {title}. {cont}{(' ' + vol) if vol else ''}{(', ' + pg) if pg else ''}. doi: {doi}"
    if m.get("type") in ("posted-content", "preprint"): ref += " [Preprint]"
    refs.append((names[0] if names else "", yr, ref))
    rows.append(dict(doi=doi, verified=True, source=src, title=title, year=yr, first_author=names[0] if names else "", container=cont, type=m.get("type"), accessed_utc=now))
    time.sleep(0.2)
with open("manuscript/references/verification.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["doi", "verified", "source", "title", "year", "first_author", "container", "type", "accessed_utc"]); w.writeheader(); w.writerows(rows)
import html
open("manuscript/references/references.md", "w").write("\n\n".join(html.unescape(r) for _, _, r in sorted(refs, key=lambda x: (x[0].lower(), str(x[1])))) + "\n")
print(f"{sum(r['verified'] for r in rows)}/{len(rows)} verified")
