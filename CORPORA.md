# Corpora

Each corpus is a git repository. `root` is the local path a chat session resolves
`cella:<path>` against. `web-base` is the hosted blob URL the encyclopedia's HTML
turns `cella:` pointers into clickable links against — set it once the corpus repo
is pushed to a host, and re-run `python3 tools/build_site.py`.

| namespace | root | web-base | status |
|-----------|------|----------|--------|
| cella | /home/wlloyd/Cella Framework | https://github.com/Vilhelm82/Cella_Framework/blob/main | audited (this build) |
| lev4  | /home/wlloyd/Lloyd_Engine_V4 | REPLACE_ME | follow-up (not yet audited) |

## Setting `web-base`

After you push the Cella Framework repo to a git host, replace `REPLACE_ME` in the
`cella` row with the **blob base URL** — the URL prefix that, joined with a
repo-relative path, points at that file. Examples:

- GitHub:  `https://github.com/<user>/<repo>/blob/main`
- GitLab:  `https://gitlab.com/<user>/<repo>/-/blob/main`

The site generator URL-encodes the path (spaces, parentheses, unicode) automatically,
so a pointer `` `cella:archive/.../(H_c) ≥ 2 Lemma.md` `` becomes a working link. Until
`web-base` is a real URL (not `REPLACE_ME`), pointers render as plain code — nothing
breaks, they just aren't clickable yet.
