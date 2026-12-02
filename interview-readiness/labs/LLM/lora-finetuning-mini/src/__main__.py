from __future__ import annotations

import json

from .dataset import TEST, TRAIN
from .model import accuracy, apply_adapter, train_baseline, train_lora


def main() -> None:
    base, vocab = train_baseline()
    base_acc = accuracy(base, vocab, TEST)
    adapter = train_lora(base, vocab, rank=2)
    adapted = apply_adapter(base, adapter)
    adapted_acc = accuracy(adapted, vocab, TEST)

    print("=== LAB-10 LoRA mini (measured lab output; CPU/stdlib) ===")
    print(
        json.dumps(
            {
                "train_size": len(TRAIN),
                "test_size": len(TEST),
                "vocab_size": len(vocab),
                "lora_rank": adapter.rank,
                "baseline_acc": round(base_acc, 4),
                "adapted_acc": round(adapted_acc, 4),
                "delta_acc": round(adapted_acc - base_acc, 4),
                "note": "Educational linear LoRA simulation — not HuggingFace PEFT/GPU training",
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
