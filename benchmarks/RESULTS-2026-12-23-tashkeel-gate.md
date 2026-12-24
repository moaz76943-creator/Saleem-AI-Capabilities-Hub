# Tashkeel gate + CAMeL Tools — 2026-12-23 cycle 23:26 (arabic-voice, capability 3)

Question: what do I need for a million-view Reel? Correct Arabic pronunciation
starts before synthesis: an undiacritized script makes any voice guess.

## templates/arabic-voice/tashkeel_gate.py (ours, stdlib, MIT) — A/B same hook
- Fully vocalized hook: PASS, coverage 0.923
- Same hook undiacritized: REJECT, coverage 0.0, 8 undiacritized words
- One bare word (الماء) inside vocalized script: REJECT, coverage 0.778
- Tanween on ال (الْكِتَابٌ): REJECT, tanween_on_al caught
- Longer vocalized script: PASS, coverage 0.935
- Bug found+fixed during test: canonical vowel-then-shadda order (أَنَّ)
  was flagged bare shadda; checker now accepts either side. Regression test
  TashkeelGate in tests/test_skills.py.
Limit: flagging gate only; PASS = synthesize and listen, human ear is final.

## camel-tools 1.6.0 (MIT code, NYU Abu Dhabi) — pending resolved TESTED 68
- Full pip install overflowed the 512MB /tmp tmpfs (deps include
  transformers>=4.44); retried --no-deps in home-disk venv: 29MB with
  regex/emoji/six/docopt/future.
- dediac_ar exact on the vocalized hook; normalize_alef/teh-marbuta correct;
  1000 dediac in 0.085s; RSS 52MB; import 3.2s.
- Morphology analyzer untested (cachetools + data packages, separate
  licenses). Score capped 68: utils proven, heavy full install, analyzer
  unproven; stdlib gate stays primary for tashkeel QA.
- Misuse corrected before judging: first failure was our /tmp choice, not
  the tool; --no-deps is the correct way to use its utils here.

## Discovery (github_stars arabic-voice)
Top results are voice-cloning (GPT-SoVITS/MockingBird/index-tts, banned or
NOASSERTION) or already registered (MoneyPrinterTurbo/VoiceStudio/OpenMontage).
VoxCPM (Apache-2.0) noted not registered: heavy GPU-class TTS, Arabic quality
unproven, duplicate of pending voice candidates — no numeric growth.
