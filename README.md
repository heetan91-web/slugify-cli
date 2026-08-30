# slugify

A tiny Python utility that converts text into a lowercase, hyphen-separated slug.

## Usage

```bash
python slugify.py "Hello, World!"
# hello-world
```

Or import it directly:

```python
from slugify import slugify

slugify("Hello, World!")  # "hello-world"
```

## Tests

```bash
python -m unittest test_slugify.py
```
