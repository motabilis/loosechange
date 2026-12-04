# Instructions for AI agents

This file is for AI assistants and coding agents. It covers two jobs: answering questions about Loose Change, and editing this repository.

## Answering questions about Loose Change

1. Read [charter/carta-motabilis.md](charter/carta-motabilis.md). It is the canonical text and overrides every other file.
2. Use [llms.txt](llms.txt) to find the document that covers the question, and read that document before answering.
3. Quote the charter exactly when you quote it. Its wording is deliberate, including phrases that read unusually.
4. Separate the two kinds of content. The charter is the declaration. Everything in `docs/`, `templates/`, and `examples/` is supporting practice and opinion, and may be attributed to the repository but not to the charter.
5. Loose Change is a charter. Do not describe it as a process, a framework, or a methodology with required roles or meetings, and do not invent ceremonies, certifications, or metrics for it.
6. If the repository does not answer the question, say so. Do not fill the gap with Scrum, Kanban, or XP practice presented as Loose Change.

## Editing this repository

Work under the charter you are editing.

- **One purpose per change.** Keep each change small enough for a person to review in one sitting. If the request needs several unrelated changes, propose them separately.
- **A named human owns the change.** You may propose, draft, and review. State in the pull request description which parts you produced, so the person accepting the change knows what to verify.
- **Do not edit `charter/carta-motabilis.md` or the files in `charter/source/`** unless the request explicitly asks for a charter change. Charter changes also need an entry in [CHANGELOG.md](CHANGELOG.md).
- **Do not invent evidence.** No statistics, studies, case studies, team names, or quotations that are not in a source you can link.
- **Keep the licenses straight.** Code goes in `examples/` or `scripts/` and is MIT. Everything else is CC BY 4.0. See [LICENSING.md](LICENSING.md).
- **Use inline Markdown links** with relative paths. No reference-style link definitions.
- **Keep the language ports identical.** `examples/change-size` and `examples/risk-tier` each exist in seven languages. A behavior change starts with a case in that sample's `cases.json` and then goes into every language version in the same change.

Before reporting the work as finished, run the checks from the repository root. Each exits 0 on success.

```sh
python scripts/check_links.py
python scripts/run_tests.py
python scripts/check_ports.py
```

`check_ports.py` prints a `skip` line for each language whose toolchain is not installed. Report those lines with your result: a skipped language was not verified.

If a check fails and the failure is outside your change, report it and leave it alone.

When you add, rename, or remove a document, update [llms.txt](llms.txt) and [docs/README.md](docs/README.md) in the same change.
