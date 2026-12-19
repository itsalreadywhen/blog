"""
claude_client.py -- the one place the generators call Claude (PLAN.md H4).

Model: Claude Opus 5.5. Things that differ from the claude-opus-4-8 calls this
replaced, and why this wrapper exists:

- Thinking is always on and counts toward max_tokens, so callers pass a
  max_tokens sized for thinking plus the reply, never the reply alone.
- Effort is set explicitly (the model's default is "medium").
- The reply is read from the text blocks; the response can start with
  thinking blocks, so content[0] is not safe.
- Opus 5.5 runs safety classifiers (cyber among them) that can decline a
  benign request. On a security blog that is a real risk, so every call opts
  into server-side fallback: on a decline the API re-runs the request on the
  model Anthropic recommends for that category, inside the same call. If the
  whole chain still refuses, RefusedError is raised so the workflow fails
  loudly instead of publishing an empty post.
"""
import anthropic

MODEL = "claude-opus-5-5"
FALLBACK_BETA = "server-side-fallback-2026-07-01"
EFFORT_BETA = "mid-conversation-output-config-2026-07-01"


class RefusedError(RuntimeError):
    """The model (and its fallback) declined the request."""


def generate(client, prompt, *, max_tokens, effort="medium", label="claude", tools=None, schema=None, rounds=None, shared="", cache=False):
    """Send one user prompt; return (text, response).

    text is every text block joined together. The response is returned so a
    caller can inspect stop_reason (e.g. the digest's max_tokens guard). Pass a
    list as rounds to collect every response of a turn that paused.

    shared is text several calls in a row read (a story's sources). It goes first
    and is cached, so the second reader on pays a twentieth of the price. A new
    reply format or effort level would throw that cache away, so the effort rides
    in a message after it and the caller asks for JSON in the prompt instead of
    passing a schema. cache=True caches the turns of one long search call.
    """
    messages = [{"role": "user", "content": prompt}]
    extra = {"tools": tools} if tools else {}
    betas = [FALLBACK_BETA]
    config = {"effort": effort}
    if cache:
        extra["cache_control"] = {"type": "ephemeral"}
    if shared:
        assert not schema and not tools
        betas.append(EFFORT_BETA)
        config = {"effort": "medium"}
        messages = [{"role": "user", "content": [{"type": "text", "text": shared, "cache_control": {"type": "ephemeral"}},
                                                 {"type": "text", "text": prompt}]},
                    {"role": "system", "content": [], "output_config": {"effort": effort}}]
    if schema:  # reply is JSON matching this schema
        config["format"] = {"type": "json_schema", "schema": schema}
    text = ""
    for _ in range(6):
        # Streamed because long requests (the fact check) outlast a plain HTTP call.
        with client.beta.messages.stream(
            model=MODEL,
            max_tokens=max_tokens,
            betas=betas,
            fallbacks="default",
            output_config=config,
            messages=messages,
            **extra,
        ) as stream:
            response = stream.get_final_message()
        if rounds is not None:
            rounds.append(response)
        text += "".join(b.text for b in response.content if b.type == "text")
        # A long server-side tool turn (web search) can pause; resend to go on.
        if response.stop_reason != "pause_turn":
            break
        messages = messages + [{"role": "assistant", "content": response.content}]

    fallback_ran = any(
        getattr(entry, "type", "") == "fallback_message"
        for entry in (getattr(response.usage, "iterations", None) or [])
    )
    usage = response.usage
    print(f"[{label}] model={response.model} stop={response.stop_reason} "
          f"effort={effort} in={usage.input_tokens} out={usage.output_tokens}"
          + (f" cached={usage.cache_read_input_tokens} stored={usage.cache_creation_input_tokens}"
             if getattr(usage, "cache_read_input_tokens", 0) or getattr(usage, "cache_creation_input_tokens", 0) else "")
          + (" (served by fallback)" if fallback_ran else ""))

    if response.stop_reason == "refusal":
        details = getattr(response, "stop_details", None)
        category = getattr(details, "category", None) if details else None
        raise RefusedError(
            f"[{label}] declined by {response.model} and its fallback "
            f"(category: {category}). Nothing was published.")

    return text.strip(), response


def make_client(api_key=None):
    return anthropic.Anthropic(api_key=api_key) if api_key else anthropic.Anthropic()
