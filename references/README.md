# Reference catalog

Delivery: the installer copies this folder into every installed skill as `references/` beside its SKILL.md; in the repo it lives at the root. If neither is on disk, fetch the files from `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>` and say the local catalog was missing.

Search here FIRST, by subject, before building or rendering. This catalog is links, tags and
principles and rights routes. The catalog itself stores links, not other people's media
(copyright + trademark + bloat in this repo); builds use real material rights-aware:
user-owned/provided, official press kit or embed, licensed, or clearly labeled
demo/fan study with source credit; commercial use requires rights or permission. The only media in this repo
is in `examples/`, supplied or approved by the owner, credited, study-only.

## How an agent uses it (first actions)

1. Name the subject and surface in tags, e.g. `saas pricing web`, `gym talking-head 9:16`,
   `portfolio developer`, `checkout app flow`.
2. Grep this folder for those tags: `grep -ri "pricing" references/`. Start in
   `by-subject.md` (subject -> sources), then `sources.md` (what each source is for),
   then `archived.md` (references already viewed frame by frame, with grammar).
3. Open 2-3 best references for that subject and VIEW them visually (screenshots or contact
   sheet actually looked at, video watched whole with frames extracted). A catalog entry is
   a pointer, never proof of viewing.
4. Pick ONE style anchor to follow; the rest only check patterns, states and trust details.
   List what is taken and what is deliberately not copied. Show that proof before code.
5. Catalog miss: research the web for the subject's best real work, view it the same way,
   and propose adding an entry here (format below). Never build generic from memory because
   the catalog had no entry; a blocked report beats a generic build.
6. Login gate: if a reference/component site needs an account for the needed action
   (21st.dev copy/install and similar), stop that route at the gate and tell the user
   which site and action need login. Ask the user to sign in themselves in the browser
   or save the login through the secure vault/card entry; never ask for or accept a
   password in chat, never create an account silently, guess credentials, or bypass
   login/paywall/copy limits. Pause only that gated piece and keep working through a
   no-login alternative meanwhile; resume the gated route only after the user confirms
   they signed in or the vault entry is ready.

## Files

- `by-subject.md` - taxonomy: what you are making -> which sources + archived entries fit.
- `sources.md` - one line per source: URL, best for, access, how to search, license note.
- `archived.md` - references already studied visually, with grammar, take / do-not-copy.
- `design-md.md` - ready-made DESIGN.md libraries: pick one file, adapt, never vendor all.

## Adding an entry

One entry, own words, no copied text or images:

```
- Name — URL — tags: subject, surface, pattern, style — skill: frontend-design
  Viewed: YYYY-MM-DD, screenshots/contact sheet/frames. Take: principles. Material: rights route + credit; commercial use needs rights/permission.
  Access/license: free|freemium|paid; link only.
```

Add only references actually viewed. Prices and access change; write "check", never hard-code
a price as a promise. A paid source is never a requirement: name the free route beside it.
