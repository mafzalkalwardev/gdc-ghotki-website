# Project status

type: web
repo: https://github.com/mafzalkalwardev/gdc-ghotki-website
live:

- [x] 0 intake — done
- [x] 1 docs — done
- [x] 2 github — done
- [x] 3 issues — done
- [x] 4 backend — done
- [x] 5 frontend — done
- [x] 6 review — done
- [x] 7 media — done
- [x] 8 readme — done
- [x] 9 ship — done
- [x] 10 closeout — done

## Issues

- #1 public pages when empty
- #2 live notices
- #3 programs, events, downloads, results
- #4 faculty search and filter
- #5 enquiry form
- #6 editor role
- #7 notice-board design
- #8 discovery and error pages
- #9 college-supplied content

## Notes

- Project: Govt Degree College Ghotki website (`gdc-ghotki-website`).
- Idea: a public Django site so students and parents can read college information, and staff can update it in the admin.
- Folder kept at `D:\gdc-ghotki-website` because that path was given at intake.
- Existing Django starter is the source of truth for stack and college rules. Do not invent college facts.
- Review: tests green, no secrets tracked. College content remains issue #9.
- Media: ffmpeg missing, so demo.gif and demo.mp4 were skipped. Screenshots, logo, favicon, OG image, and workflow PNG are in `docs/media/`.
- Graphify skipped: `graphify` is not on PATH, and `gsd-tools.cjs graphify build` failed because the local GSD install is missing `package.json`.
- Deploy skipped: Vercel token invalid; Django cannot run on GitHub Pages. Next step is in `docs/RUNBOOK.md`.
- Release: https://github.com/mafzalkalwardev/gdc-ghotki-website/releases/tag/v0.1.0
