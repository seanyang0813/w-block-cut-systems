"""Build the local review app from the checked fragment and shared base kit.

The preview renderer's srcdoc sandbox is appropriate for inline display,
but not for a standalone app that must navigate to a sibling PDF/certificate.
Promote its inner document to the actual page and omit unused CDN tooltips.
No browser is controlled or simulated by this build step.
"""
from __future__ import annotations

import argparse
import hashlib
from html.parser import HTMLParser
import importlib.util
import json
import os
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
RENDERER = Path(os.environ.get('REVIEW_APP_RENDERER', ''))


class PreviewFrame(HTMLParser):
    inner = None

    def handle_starttag(self, tag, attrs):
        if tag == 'iframe':
            if self.inner is not None:
                raise ValueError('ambiguous preview frame')
            self.inner = dict(attrs)['srcdoc']


def render():
    checkpoint = json.loads((HERE/'PAPER_CHECKPOINT.json').read_text())
    root = HERE.parents[1]
    for path, key in ((HERE/'PAPER.tex', 'source_sha256'),
                      (root/'output/pdf/MATSUMOTO_RELATIVE_COMPARISON.pdf', 'pdf_sha256')):
        if hashlib.sha256(path.read_bytes()).hexdigest() != checkpoint[key]:
            raise ValueError('paper changed after its reviewed checkpoint')
    if not str(RENDERER) or not RENDERER.exists():
        raise FileNotFoundError(
            'Set REVIEW_APP_RENDERER to the local visualize render.py script to rebuild index.html'
        )
    spec = importlib.util.spec_from_file_location('review_visual_base', RENDERER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    frame = PreviewFrame()
    frame.feed(module.render(HERE/'review-map.html', 'Matsumoto relative comparison: expert review'))
    if frame.inner is None:
        raise ValueError('missing preview inner document')
    fragment = (HERE/'review-map.html').read_text()
    header = '<header><h1>Two Matsumoto fiber sums</h1>\n'
    header += '<p>Boundary-relative comparison under Input 1.1; section matching remains open.</p>\n'
    header += '<nav class="viz-row" aria-label="Review manuscript"><a href="../../output/pdf/MATSUMOTO_RELATIVE_COMPARISON.pdf">Read the '+str(checkpoint['pages'])+'-page paper</a>'
    header += '<a href="PAPER.tex">LaTeX source</a><a href="SOURCE_MAP.md">Verification map</a></nav></header>\n'
    app, count = re.subn(r'<body>[\s\S]*?</body>', lambda _: '<body>\n'+header+fragment+'\n</body>', frame.inner)
    if count != 1:
        raise ValueError('ambiguous standalone body')
    app = app.replace('</head>', '<style>html > body{max-width:736px;margin:0 auto;padding:1rem}header{margin-block-end:1.5rem}header p{margin-block:0.5rem}header nav{margin-block-start:0.75rem}</style>\n</head>')
    if '<iframe' in app or re.search(r'<script[^>]*\bsrc=', app):
        raise ValueError('standalone app retains sandbox or remote script')
    return app


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    document = render()
    destination = HERE/'index.html'
    if args.check:
        if destination.read_text() != document:
            raise ValueError('standalone review app is stale')
        print('standalone review app regenerates byte-identically; no iframe or remote scripts')
    else:
        destination.write_text(document)
        print('built standalone expert review app')


if __name__ == '__main__':
    main()
