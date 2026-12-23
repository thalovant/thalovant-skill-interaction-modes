# Common questions

## Will this play music or change every speaker?

No. Party mode lets participating skills make their replies more playful.
It applies to the speaker that asked. Other speakers keep their own modes.

## How do I stop it?

Say “Back to normal”. It also expires after 30 minutes by default, or when the
assistant restarts. [Change the duration](REFERENCE.md#try-it) if needed.

## Which languages work?

The skill includes [65 language and regional resource sets](thalovant_skill_interaction_modes/locale/supported.json).
SkillKit also handles compatible regional variants. Recognition and voice
availability depend on your speech providers.

## Who made it?

[Thalovant contributors](README.md#credits), using OpenVoiceOS and SkillKit.
The skill is Python software, licensed under [Apache-2.0](LICENSE).

## Which Python version do I need?

This checkout requires Python 3.11 or later and `filelock>=4.5.1,<5`.
Python 3.10 cannot install the patched dependency. If you use 3.10,
create a fresh virtual environment with Python 3.11 or later and reinstall
the project there. Existing releases retain their original requirements.

The [installation tests](test/test_dependency_security.py) also verify the
reviewed combo-lock build used by the hub image.

## Why does the terminal light up when party mode starts?

The reply carries `meta.scene` (`PARTY_SCENE` in [the skill](thalovant_skill_interaction_modes/__init__.py)). The Thalovant terminal draws it as four seconds of colour; speakers and other screens ignore it.
