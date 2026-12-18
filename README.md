# awesome-arabic-dev

Curated, evaluated directory of open-source tools, libraries, fonts, and references for building reliable Arabic and RTL software.

Each entry is evaluated on real-world Arabic and RTL readiness rather than listed blindly.

## Categories

- [UI, CSS, and RTL Styling](categories/ui-and-rtl.md)
- [Arabic Web and App Fonts](categories/fonts.md)
- [Internationalization and Formatting](categories/i18n-and-formatting.md)
- [Arabic NLP and Open-Source AI](categories/nlp-and-ai.md)
- [Linters, CLI Tools, and Automation](categories/cli-and-linters.md)

## Evaluation Criteria

| Rating | Meaning |
| --- | --- |
| Full | Supports Arabic shaping, RTL layout, and logical properties cleanly out of the box. |
| Good | Solid support with minor configuration or manual bidi handling required. |
| Partial | Useful for Arabic projects, though key edge cases require extra work. |

## Verification

Run the local structure check before opening a pull request:

```bash
python3 scripts/check_structure.py
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for submission standards and table formatting rules.

## License

MIT
