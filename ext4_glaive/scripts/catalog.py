"""EXT4 stand-in for the frozen scripts/catalog.py. Placed first on sys.path by ext4_call.py, so the FROZEN render.py,
train_sft.py and evaluate.py run unchanged and read Glaive schemas. Provides tool_schema, TWIN_OWNER and FAM."""
import json, os
_C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "catalog.json")))
TWIN_OWNER = _C["twin_owner"]
FAM = {t: {"twins": tw} for t, tw in _C["twins"].items()}


def tool_schema(name):
    return _C["schemas"][name]
