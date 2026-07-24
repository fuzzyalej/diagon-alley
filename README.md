# Diagon Alley

Personal marketplace for Claude Code skills and plugins.

## Install

Add the marketplace once, then install anything from it:

```
/plugin marketplace add fuzzyalej/diagon-alley
```

## Available plugins

### picasso

Installs a design framework (brandbook, design system, tokens, demo screens) into any project and fights AI slop with baked-in taste, a warn-only lint hook, and an on-demand review.

```
/plugin install picasso@diagon-alley
```

### design-extractor

Reverse-engineers any website's design system into a structured `DESIGN.md` file.

```
/plugin install design-extractor@diagon-alley
```

### openpowers

Spec-driven feature development workflow. Orchestrates openspec + superpowers for guided, paper-trailed feature delivery.

```
/plugin install openpowers@diagon-alley
```

---

## Adding a new item

**Skill bundled here**: create `skills/<name>/skills/<name>/SKILL.md` and `skills/<name>/.claude-plugin/plugin.json`, then add an entry to `.claude-plugin/marketplace.json` with `"source": "./skills/<name>"`.

**Plugin in its own repo**: add it to `.claude-plugin/marketplace.json` with `"source": { "source": "github", "repo": "owner/repo" }`. The external repo needs a `.claude-plugin/plugin.json` at its root.
