"""
model_smoke_test.py -- check the Claude setup end to end without publishing.

Calls claude_client.generate() the way the generators do (same model, beta,
fallback opt-in, effort levels and token limits) with a short prompt in the
blog's subject area, and prints what came back. Exits 1 on any failure.

Run (in CI): python scraper/model_smoke_test.py
"""
import sys

from claude_client import MODEL, generate, make_client

PROMPT = (
    "In exactly two sentences, explain to a defender why an internet-facing VPN "
    "appliance with an actively exploited authentication bypass (for example "
    "CVE-2026-0257) should be patched before anything else this week. Then on a "
    "new line write 'HEADLINE: ' followed by a 40 to 70 character headline."
)


def main():
    client = make_client()
    ok = True
    for effort, max_tokens in (("low", 4000), ("medium", 8000)):
        try:
            text, response = generate(client, PROMPT, max_tokens=max_tokens,
                                      effort=effort, label=f"smoke-{effort}")
        except Exception as e:  # report every failure, keep going
            print(f"FAIL effort={effort}: {type(e).__name__}: {e}")
            ok = False
            continue
        types_ = [b.type for b in response.content]
        has_headline = "HEADLINE:" in text
        print(f"  blocks={types_} text_chars={len(text)} headline_line={has_headline}")
        print("  " + text.replace("\n", "\n  ")[:600])
        if not text or response.stop_reason != "end_turn" or not has_headline:
            print(f"FAIL effort={effort}: unexpected result")
            ok = False
    print(("PASS" if ok else "FAIL") + f": {MODEL} smoke test")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
