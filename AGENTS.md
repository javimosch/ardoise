# AGENTS.md
Layout: src/{main,voice,overlay,audio,state,model}.src; build with ./build.sh.
Test without a microphone: `ardoise draw`, `ardoise show`, `ardoise serve --no-mic` + `ardoise say`.
Gotchas: no MSAA flag with a transparent window (depth 24, opaque); MFL has no three-part `for`; channels are unbounded (`make(chan T)`).

Skills: `.agents/skills/ardoise-dev` (build, test, voice, screen, site) and `.agents/skills/ardoise-models` (3D).
