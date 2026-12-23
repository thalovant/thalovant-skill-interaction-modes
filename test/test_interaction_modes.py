from ovos_bus_client.message import Message

from thalovant_skill_interaction_modes import (
    FALLBACK_PRIORITY,
    InteractionModesSkill,
    clear_interaction_mode,
    get_interaction_mode,
    is_interaction_mode,
    reset_interaction_modes,
    set_interaction_mode,
)


def setup_function():
    reset_interaction_modes()


def message(site_id: str = "kitchen"):
    return Message(
        "test",
        {},
        {"session": {"site_id": site_id, "session_id": f"{site_id}-session"}},
    )


def utterance_message(utterance: str, site_id: str = "kitchen", lang: str = "en-US"):
    return Message(
        "recognizer_loop:utterance",
        {"utterance": utterance, "utterances": [utterance], "lang": lang},
        {"lang": lang, "session": {"site_id": site_id, "session_id": f"{site_id}-session"}},
    )


def test_mode_is_scoped_per_site_id():
    kitchen = message("kitchen")
    office = message("office")

    assert set_interaction_mode(kitchen, "party")
    assert get_interaction_mode(kitchen) == "party"
    assert is_interaction_mode(kitchen, "party")
    assert get_interaction_mode(office) is None

    assert clear_interaction_mode(kitchen, "party")
    assert get_interaction_mode(kitchen) is None


def test_mode_expires(monkeypatch):
    now = 1000.0
    monkeypatch.setattr("thalovant_skill_interaction_modes.time.monotonic", lambda: now)
    client = message("short")

    assert set_interaction_mode(client, "party", ttl_seconds=1)
    assert get_interaction_mode(client) == "party"

    now = 1002.0
    assert get_interaction_mode(client) is None


class HarnessSkill(InteractionModesSkill):
    def __del__(self):
        pass

    @property
    def lang(self):
        return "en-US"

    @property
    def settings(self):
        return {"mode_ttl_seconds": 60}


def test_skill_handlers_speak_localized_status(monkeypatch):
    spoken = []
    skill = HarnessSkill.__new__(HarnessSkill)
    skill.speak_to = lambda message, text, **kwargs: spoken.append(text)

    skill.handle_party_mode_enable(message("living-room"))
    assert get_interaction_mode(message("living-room")) == "party"
    assert "Party mode" in spoken[-1]

    skill.handle_interaction_mode_status(message("living-room"))
    assert "Party mode" in spoken[-1]

    skill.handle_party_mode_disable(message("living-room"))
    assert get_interaction_mode(message("living-room")) is None
    assert spoken[-1]


def test_preview_reply_can_mutate_and_read_mode():
    skill = HarnessSkill.__new__(HarnessSkill)
    context = {"session": {"site_id": "living-room", "session_id": "preview-request"}}

    assert "Party mode" in skill.preview_reply(
        "Switch to party mode.",
        "en-US",
        context,
        commit=True,
    )
    assert get_interaction_mode(message("living-room")) == "party"
    assert "Party mode" in skill.preview_reply(
        "What interaction mode is on?",
        "en-US",
        context,
    )
    assert "Party mode" in skill.preview_reply(
        "What mode am I in?",
        "en-US",
        context,
    )
    assert skill.preview_reply("Switch to work mode.", "en-US", context, commit=True)
    assert get_interaction_mode(message("living-room")) is None
    assert skill.preview_reply("Switch to work mode.", "en-US", context, commit=True) in {
        "Normal mode is on.",
        "This client is in normal mode.",
    }


def test_switch_mode_synonyms_are_classified():
    skill = HarnessSkill.__new__(HarnessSkill)

    assert skill.can_answer(utterance_message("switch to party mode", "living-room", "en-US"))
    assert skill.can_answer(utterance_message("switch to work mode", "living-room", "en-US"))
    assert skill.can_answer(utterance_message("passe en mode fete", "living-room", "fr-FR"))
    assert skill.can_answer(utterance_message("passe en mode travail", "living-room", "fr-FR"))


def test_preview_reply_without_commit_does_not_mutate_mode():
    skill = HarnessSkill.__new__(HarnessSkill)
    context = {"session": {"site_id": "living-room", "session_id": "preview-request"}}

    assert skill.preview_reply("Enable party mode.", "en-US", context, commit=False)
    assert get_interaction_mode(message("living-room")) is None


def test_status_fallback_claims_trailing_context_and_french_status():
    spoken = []
    skill = HarnessSkill.__new__(HarnessSkill)
    skill.speak_to = lambda message, text, **kwargs: spoken.append(text)

    english = utterance_message("what mode are we in Montreal", "living-room", "en-US")
    assert skill.can_answer(english)
    assert skill.handle_fallback(english) is True
    assert spoken[-1] in {"Normal mode is on.", "This client is in normal mode."}

    spoken.clear()
    singular_english = utterance_message("what mode am I in", "living-room", "en-US")
    assert skill.can_answer(singular_english)
    assert skill.handle_fallback(singular_english) is True
    assert spoken[-1] in {"Normal mode is on.", "This client is in normal mode."}

    spoken.clear()
    natural_english = utterance_message("what interaction mode is on", "living-room", "en-US")
    assert skill.can_answer(natural_english)
    assert skill.handle_fallback(natural_english) is True
    assert spoken[-1] in {"Normal mode is on.", "This client is in normal mode."}

    spoken.clear()
    active_english = utterance_message("which mode is active", "living-room", "en-US")
    assert skill.can_answer(active_english)
    assert skill.handle_fallback(active_english) is True
    assert spoken[-1] in {"Normal mode is on.", "This client is in normal mode."}

    french = utterance_message("quel mode est actif", "living-room", "fr-FR")
    assert skill.can_answer(french)
    assert skill.handle_fallback(french) is True
    assert spoken[-1] in {"Le mode normal est actif.", "Ce client est en mode normal."}

    spoken.clear()
    natural_french = utterance_message("dans quel mode suis je", "living-room", "fr-FR")
    assert skill.can_answer(natural_french)
    assert skill.handle_fallback(natural_french) is True
    assert spoken[-1] in {"Le mode normal est actif.", "Ce client est en mode normal."}

    spoken.clear()
    live_shape = Message(
        "ovos.skills.fallback.thalovant-skill-interaction-modes.thalovant.request",
        {"utterance": "quel mode est actif", "lang": "fr-FR"},
        {"session": {"site_id": "living-room", "session_id": "living-room-session"}},
    )
    assert skill.can_answer(live_shape)
    assert skill.handle_fallback(live_shape) is True
    assert spoken[-1] in {"Le mode normal est actif.", "Ce client est en mode normal."}


def test_fallback_priority_runs_in_low_pipeline():
    assert FALLBACK_PRIORITY > 90


def test_wall_clock_jump_does_not_extend_mode(monkeypatch):
    now = 1000.0
    monkeypatch.setattr("thalovant_skill_interaction_modes.time.monotonic", lambda: now)
    client = message("clock-test")
    assert set_interaction_mode(client, "party", ttl_seconds=60)
    monkeypatch.setattr("thalovant_skill_interaction_modes.time.time", lambda: -9999999)
    now += 61
    assert get_interaction_mode(client) is None


def test_visitor_churn_evicts_oldest_scope_without_touching_recent_scope():
    from thalovant_skill_interaction_modes import _CLIENT_MODES

    for index in range(_CLIENT_MODES.max_entries + 1):
        assert set_interaction_mode(message(f"visitor-{index}"), "party")
    assert get_interaction_mode(message("visitor-0")) is None
    assert get_interaction_mode(message(f"visitor-{_CLIENT_MODES.max_entries}")) == "party"
    assert len(_CLIENT_MODES) == _CLIENT_MODES.max_entries


def test_modes_require_explicit_mode_requests_after_translation_repairs():
    skill = HarnessSkill.__new__(HarnessSkill)
    assert not skill.can_answer(utterance_message("Jeg er ikke klar.", lang="da-DK"))
    assert not skill.can_answer(utterance_message("-Ez, ez.", lang="eu-ES"))
    assert skill.can_answer(utterance_message("Aktivér festtilstand", lang="da-DK"))
    assert skill.can_answer(utterance_message("Desaktibatu festa modua", lang="eu-ES"))
    assert skill.can_answer(utterance_message("เปิดโหมดปาร์ตี้", lang="th-TH"))


def test_french_party_lines_are_spelled_to_be_read_aloud():
    """espeak-ng reads "fete" as "fəte" and "desactive" as "dəzaktiv"."""
    import re
    from pathlib import Path

    import thalovant_skill_interaction_modes

    locale = Path(thalovant_skill_interaction_modes.__file__).parent / "locale"
    unaccented = re.compile(r"\b(?:fete|desactive|active)\b", re.IGNORECASE)
    for lang in ("fr-FR", "fr-CA", "fr-BE", "fr-CH"):
        for name in ("party.mode.enabled", "party.mode.disabled", "party.mode.status"):
            text = (locale / lang / "dialog" / f"{name}.dialog").read_text(encoding="utf-8")
            assert not unaccented.search(text), f"{lang}/{name}: {text!r}"


def test_party_mode_starts_with_a_burst_of_colour_and_ends_without_one():
    skill = HarnessSkill()
    metas = []
    skill.dialog = lambda name, *_args, **_kwargs: name
    skill.speak_to = lambda _message, text, **kwargs: metas.append((text, kwargs.get("meta")))

    skill.handle_party_mode_enable(message("living-room"))
    skill.handle_party_mode_disable(message("living-room"))

    assert metas == [("party.mode.enabled", {"scene": {"kind": "party"}}), ("party.mode.disabled", None)]
