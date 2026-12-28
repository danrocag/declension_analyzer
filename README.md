Produces detailed analysis of the declension of German text, intended for use with [Luckentext](https://github.com/danrocag/Luckentext).

## Usage

Analyze a single sentence and output report to stdout:
```
uv run declension-analyzer sentence "Meitner ist ein Einschlagkrater auf der erdabgewandten Seite des Mondes."
```

Analize a German Wikipedia article and save report to `output.json`
````
uv run declension-analyzer wikipedia Mittelalter > output.json
````
