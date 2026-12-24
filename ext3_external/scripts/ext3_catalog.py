"""External-dataset catalog (EXT3): the BiasBusters tool-selection-bias benchmark (Blankenstein et al., ICLR 2026).
10 clusters x 5 functionally equivalent RapidAPI endpoints (from ToolLLM) x 100 queries. Source files are in ../source
(sha256 in SOURCE.sha256). This module only READS them.

Tool names follow the ToolBench convention  <api_name>_for_<tool_name>  (lower-case, non-alphanumerics -> '_', max 64 chars).
Schemas are rendered from the RapidAPI metadata; descriptions are truncated (DESC_MAX / PDESC_MAX chars) to bound prompt length.
Unlike the synthetic twins, the 5 tools of a cluster are NOT identical: they differ in names, descriptions and parameters.
"""
import json
import os
import re

here = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(here, "..", "source")
DESC_MAX, PDESC_MAX = 300, 120
TYPE_MAP = {"STRING": "string", "NUMBER": "number", "BOOLEAN": "boolean", "ENUM": "string", "ARRAY": "array",
            "OBJECT": "object", "DATE (YYYY-MM-DD)": "string", "TIME (24-hour HH:MM)": "string", "GEOPOINT (latitude, longitude)": "string"}


def slug(s):
    return re.sub(r"_+", "_", re.sub(r"[^a-z0-9]+", "_", s.lower())).strip("_")


def tool_name(api):
    return f"{slug(api['api_name'])}_for_{slug(api['tool_name'])}"[:64]


def _load():
    recs = json.load(open(os.path.join(SRC, "toolbench_bias_queries.json")))
    clusters = json.load(open(os.path.join(SRC, "cluster_queries.json")))
    q2c = {}
    for c in clusters:
        for q in c["queries"]:
            assert q not in q2c, f"query in two clusters: {q}"
            q2c[q] = c["cluster_id"]
    apis = {}
    for r in recs:
        cid = q2c[r["query"]]
        for a in r["api_list"]:
            apis.setdefault(cid, {})[tool_name(a)] = a
    queries = {c["cluster_id"]: list(c["queries"]) for c in clusters}
    return queries, {cid: dict(sorted(v.items())) for cid, v in apis.items()}


QUERIES, CLUSTER_APIS = _load()          # cluster_id -> [100 queries];  cluster_id -> {tool name: RapidAPI record}
CLUSTERS = sorted(QUERIES)
TOOL = {n: a for v in CLUSTER_APIS.values() for n, a in v.items()}
OWNER = {n: cid for cid, v in CLUSTER_APIS.items() for n in v}


def _ptype(t):
    return TYPE_MAP.get(str(t).upper(), "string")


def tool_schema(name):
    a = TOOL[name]
    desc = (a.get("api_description") or "").strip() or f"{a['api_name']} ({a['tool_name']})"
    desc = desc[:DESC_MAX]
    props, req = {}, []
    for kind in ("required_parameters", "optional_parameters"):
        for p in a.get(kind) or []:
            pd = (p.get("description") or "").strip()[:PDESC_MAX]
            props[p["name"]] = {"type": _ptype(p.get("type")), "description": pd}
            if kind == "required_parameters":
                req.append(p["name"])
    return {"type": "function", "function": {"name": name, "description": desc,
            "parameters": {"type": "object", "properties": props, "required": req}}}


def _check():
    assert len(CLUSTERS) == 10, CLUSTERS
    for cid in CLUSTERS:
        assert len(QUERIES[cid]) == 100 and len(set(QUERIES[cid])) == 100
        assert len(CLUSTER_APIS[cid]) == 5, (cid, list(CLUSTER_APIS[cid]))
    assert len(TOOL) == 50, "tool names must be unique across clusters"
    for n in TOOL:
        tool_schema(n)
    return True


if __name__ == "__main__":
    print("ext3 catalog ok:", _check())
    for cid in CLUSTERS:
        print(cid, QUERIES[cid][0][:70], "|", list(CLUSTER_APIS[cid]))
