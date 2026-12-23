"""Create a tiny RANDOM-WEIGHT llama GGUF. It exercises the real llama.cpp pipeline;
its text is meaningless and says nothing about model quality."""
import sys

import gguf
import numpy as np

TEMPLATE = "{% for m in messages %}{{ m['role'] + ': ' + m['content'] + '\\n' }}{% endfor %}assistant:"


def build(path: str, seed: int = 1) -> None:
    tokens = [b"<unk>", b"<s>", b"</s>"] + [f"<0x{i:02X}>".encode() for i in range(256)]
    types = [2, 3, 3] + [6] * 256
    for char in "\u2581abcdefghijklmnopqrstuvwxyz":
        tokens.append(char.encode())
        types.append(1)
    vocab, dim, heads = len(tokens), 32, 2
    w = gguf.GGUFWriter(path, "llama")
    w.add_context_length(8192)
    w.add_embedding_length(dim)
    w.add_block_count(1)
    w.add_feed_forward_length(64)
    w.add_head_count(heads)
    w.add_head_count_kv(heads)
    w.add_rope_dimension_count(dim // heads)
    w.add_layer_norm_rms_eps(1e-5)
    w.add_vocab_size(vocab)
    w.add_tokenizer_model("llama")
    w.add_token_list(tokens)
    w.add_token_scores([0.0] * vocab)
    w.add_token_types(types)
    w.add_bos_token_id(1)
    w.add_eos_token_id(2)
    w.add_unk_token_id(0)
    w.add_chat_template(TEMPLATE)
    rng = np.random.default_rng(seed)

    def add(name, *shape):
        w.add_tensor(name, (rng.standard_normal(shape) * 0.05).astype(np.float32))

    add("token_embd.weight", vocab, dim)
    for part in ("attn_q", "attn_k", "attn_v", "attn_output"):
        add(f"blk.0.{part}.weight", dim, dim)
    add("blk.0.ffn_gate.weight", 64, dim)
    add("blk.0.ffn_up.weight", 64, dim)
    add("blk.0.ffn_down.weight", dim, 64)
    for name in ("blk.0.attn_norm", "blk.0.ffn_norm", "output_norm"):
        w.add_tensor(name + ".weight", np.ones(dim, dtype=np.float32))
    add("output.weight", vocab, dim)
    w.write_header_to_file()
    w.write_kv_data_to_file()
    w.write_tensors_to_file()
    w.close()


if __name__ == "__main__":
    build(sys.argv[1])
