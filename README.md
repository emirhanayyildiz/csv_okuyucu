# CSV Reader

A lightweight Tkinter utility for opening and previewing local CSV files.

## Features

- Open CSV files through a native file picker.
- Detect common comma, semicolon, tab and pipe delimiters.
- Read UTF-8 and UTF-8-with-BOM files.
- Limit input size to 10 MB and preview output to 5,000 rows.
- Display file contents as plain text; no data is uploaded.

## Requirements

- Python 3.10+
- Tkinter (included with many desktop Python installations)

## Run

```bash
python csv_okuyucu.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).
