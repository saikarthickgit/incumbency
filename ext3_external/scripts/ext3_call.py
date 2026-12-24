"""Run a FROZEN incumbency_offer script unchanged, with ext3_external/scripts first on sys.path so that
`render` (and through it the tool schemas) resolves to the EXT3 copy. Usage:
  python ext3_call.py train_sft  --config ../configs/sft_ext3.yaml --data ... --seed S --out ...
  python ext3_call.py evaluate   --config ../configs/sft_ext3.yaml --data ... --tag T --out ... --no_gen
"""
import os, runpy, sys
here = os.path.dirname(os.path.abspath(__file__))
frozen = os.path.abspath(os.path.join(here, "..", "..", "scripts"))
name = sys.argv[1]
assert name in ("train_sft", "evaluate"), name
sys.path[:0] = [here, frozen]
import render
assert os.path.dirname(os.path.abspath(render.__file__)) == here, render.__file__
sys.argv = [os.path.join(frozen, name + ".py")] + sys.argv[2:]
runpy.run_path(sys.argv[0], run_name="__main__")
