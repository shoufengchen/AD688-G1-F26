"""Give each numbered Quarto outline entry and heading two static text columns."""
import os
import re
from pathlib import Path

# Preserve Quarto's original tags, inline markup, anchors, and entity encoding.
ENTRY = re.compile(
    r'(?P<open><(?P<tag>a|h[23])\b(?=[^>]*\s(?:id="toc-[^"]+"|data-anchor-id="[^"]+"))[^>]*>)'
    r'(?P<number>\d+(?:\.\d+)*\.?) (?P<label>.*?)'
    r'(?P<close></(?P=tag)>)', re.DOTALL
)


def columns(entry):
    return (entry['open'] + '<span class="numbered-title"><span>' + entry['number']
            + ' </span><span>' + entry['label'] + '</span></span>' + entry['close'])


if __name__ == '__main__':
    output = Path(os.environ.get('QUARTO_PROJECT_OUTPUT_DIR', '_site'))
    for page in output.glob('*.html'):
        source = page.read_text(encoding='utf-8')
        formatted, count = ENTRY.subn(columns, source)
        if count:
            page.write_text(formatted, encoding='utf-8')
