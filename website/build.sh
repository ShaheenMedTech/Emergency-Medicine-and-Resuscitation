#!/usr/bin/env bash
# Build the book website into website/site. The DOCX is the only source of the text.
set -euo pipefail
cd "$(dirname "$0")"
python3 docx_to_site.py ../DOCX/Emergency_Medicine_and_Resuscitation.docx
mkdocs build --strict -f mkdocs.gen.yml
