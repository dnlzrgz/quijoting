# quijoting

<p style="text-align: center;">
An extremely simple, single-file script to extract all your highlights from your Kindle "My Clippings.txt" files.
</p>

## Motivation
Every time I finish a book, I like to move the highlights into Obsidian to review them later and take some notes. Since I don't use external services like Readwise to do this, I spent quite some time manually copying and pasting. Finally, I decided to wrote down something to make this process faster.

>[!Note]
> As you can see, `quijoting` is extremely simple. If you need complex filtering or anything else than just extracting the highlights by book, you can modify the script or simple pipe the JSON output into utilities like `jq`.

## Run
You can run it directly without installing anything using [uv](https://docs.astral.sh/uv/):

```bash
uv run quijoting.py "My Clippings.txt" > highlights.txt

# Or

uv run quijoting.py "My Clippings.txt" --format json > highlights.json
```
