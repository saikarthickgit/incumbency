"""Parse Glaive v2 into single-call records. Untrusted input: run with python -I.
Keeps rows whose system prompt defines exactly ONE function and whose FIRST assistant turn is a <functioncall> to it.
Record: name, schema (parsed JSON), query (first USER turn, stripped), args (dict). Writes data/glaive_calls.jsonl."""
import json, re, sys
import pandas as pd
src, out = sys.argv[1], sys.argv[2]
df = pd.read_parquet(src)
n_in = len(df); kept = 0; why = {}
def bad(k):
    why[k] = why.get(k, 0) + 1
with open(out, "x") as f:
    for sysmsg, chat in zip(df["system"], df["chat"]):
        i = sysmsg.find("{")
        if i < 0: bad("no_function"); continue
        try:
            dec = json.JSONDecoder(); objs = []; s = sysmsg[i:].strip()
            while s:
                o, j = dec.raw_decode(s); objs.append(o); s = s[j:].strip()
        except Exception:
            bad("schema_parse"); continue
        if len(objs) != 1: bad("n_functions_%d" % len(objs)); continue
        sch = objs[0]
        m = re.match(r"\s*USER:\s*(.*?)\s*ASSISTANT:\s*(.*?)(?:<\|endoftext\|>|$)", chat, re.S)
        if not m: bad("chat_format"); continue
        q, a = m.group(1).strip(), m.group(2).strip()
        if not a.startswith("<functioncall>"): bad("first_turn_not_call"); continue
        body = a[len("<functioncall>"):].strip()
        mm = re.match(r'\{"name":\s*"([^"]+)",\s*"arguments":\s*\'(.*)\'\s*\}\s*$', body, re.S)
        try:
            name, args = (mm.group(1), json.loads(mm.group(2))) if mm else (lambda d: (d["name"], d["arguments"] if isinstance(d["arguments"], dict) else json.loads(d["arguments"])))(json.loads(body))
        except Exception:
            bad("call_parse"); continue
        if name != sch.get("name") or not isinstance(args, dict): bad("name_mismatch"); continue
        f.write(json.dumps(dict(name=name, schema=sch, query=q, args=args)) + "\n"); kept += 1
print(json.dumps(dict(rows=n_in, kept=kept, dropped=why), indent=1))
