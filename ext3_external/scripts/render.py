"""EXT3 copy of the frozen scripts/render.py: identical functions, but schemas come from the external catalog.
Placed first on sys.path by the EXT3 wrappers, so the frozen train_sft.py / evaluate.py import THIS module."""
from ext3_catalog import tool_schema

SCORE_PREFIX = '<tool_call>\n{"name":'


def prompt_text(tok, query, tools):
    return tok.apply_chat_template([{"role": "user", "content": query}], tools=[tool_schema(n) for n in tools],
                                   add_generation_prompt=True, tokenize=False)


def target_text(tok, query, tools, name, args):
    """Assistant continuation exactly as Qwen's template renders a tool call (ends with <|im_end|>\\n)."""
    msgs = [{"role": "user", "content": query},
            {"role": "assistant", "tool_calls": [{"type": "function", "function": {"name": name, "arguments": args}}]}]
    full = tok.apply_chat_template(msgs, tools=[tool_schema(n) for n in tools], tokenize=False)
    p = prompt_text(tok, query, tools)
    assert full.startswith(p)
    tgt = full[len(p):]
    assert tgt.startswith(SCORE_PREFIX + ' "' + name + '", "arguments"'), tgt[:80]
    return tgt


def candidate_text(name):
    return f' "{name}", "arguments"'
