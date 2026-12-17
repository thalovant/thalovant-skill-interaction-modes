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

## Why is filelock pinned differently on Python 3.10?

Use Python 3.11 or later for the patched locking stack. FileLock 4.5.1
or later in the 4.x series works with combo-lock 0.3.2. Older combo-lock
versions on PyPI restrict FileLock to 3.x.

Python 3.10 retains FileLock 3.20.3 for compatibility only. It remains
affected by [published advisories](https://github.com/advisories/GHSA-386w-3w6q-9c53).
Upgrade the interpreter and reinstall to use the patched packages.

CI also exercises the hub image’s reviewed combo-lock build. See
[the installation tests](test/test_dependency_security.py).
