"""Run a FROZEN incumbency_offer script unchanged with ext4_glaive/scripts first on sys.path (so `catalog` = EXT4 stand-in,
`render` = the frozen render.py). Usage: python ext4_call.py {train_sft|evaluate} <args of that script>"""
import os, runpy, sys
here = os.path.dirname(os.path.abspath(__file__))
frozen = os.path.abspath(os.path.join(here, "..", "..", "scripts"))
name = sys.argv[1]
assert name in ("train_sft", "evaluate"), name
sys.path[:0] = [here, frozen]
import catalog, render
assert os.path.dirname(os.path.abspath(catalog.__file__)) == here and os.path.dirname(os.path.abspath(render.__file__)) == frozen
sys.argv = [os.path.join(frozen, name + ".py")] + sys.argv[2:]
runpy.run_path(sys.argv[0], run_name="__main__")
