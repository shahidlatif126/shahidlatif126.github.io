#!/usr/bin/env python3
"""
Fetch Google Scholar metrics (citations, h-index, i10-index and citations per year)
through SerpApi's Google Scholar Author API and save them to _data/scholar.yml.

Runs weekly on GitHub Actions (.github/workflows/update-scholar.yml).
Needs the repository secret SERPAPI_KEY. If anything goes wrong, the file is left
unchanged, so the website keeps showing the last good numbers.
"""
import json, os, re, sys, urllib.parse, urllib.request
from datetime import datetime, timezone
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROFILE = os.path.join(ROOT, '_data', 'profile.yml')
OUT = os.path.join(ROOT, '_data', 'scholar.yml')


def author_id():
    """Read the Scholar user id from the Google Scholar link in _data/profile.yml."""
    prof = yaml.safe_load(open(PROFILE, encoding='utf-8')) or {}
    for link in prof.get('links', []):
        if link.get('icon') == 'scholar':
            q = urllib.parse.urlparse(link['url']).query
            uid = urllib.parse.parse_qs(q).get('user', [''])[0]
            if uid:
                return uid, link['url']
    sys.exit('No Google Scholar link with "user=" found in _data/profile.yml')


def parse(data):
    """Turn SerpApi's cited_by block into a small, stable structure."""
    cited = data.get('cited_by') or {}
    out = {}
    since_year = None
    for row in cited.get('table', []):
        for key, val in row.items():
            name = {'citations': 'citations', 'h_index': 'h_index', 'i10_index': 'i10_index'}.get(key)
            if not name or not isinstance(val, dict):
                continue
            out[name] = int(val.get('all') or 0)
            for k, v in val.items():
                m = re.fullmatch(r'since_(\d{4})', k)
                if m:
                    since_year = int(m.group(1))
                    out[name + '_since'] = int(v or 0)
    if since_year:
        out['since_year'] = since_year
    graph = [{'year': int(g['year']), 'citations': int(g.get('citations') or 0)}
             for g in cited.get('graph', []) if 'year' in g]
    if graph:
        out['per_year'] = sorted(graph, key=lambda g: g['year'])
    return out


def main():
    key = os.environ.get('SERPAPI_KEY', '').strip()
    if not key:
        sys.exit('SERPAPI_KEY secret is missing (Settings > Secrets and variables > Actions).')
    uid, profile_url = author_id()
    url = 'https://serpapi.com/search.json?' + urllib.parse.urlencode(
        {'engine': 'google_scholar_author', 'author_id': uid, 'hl': 'en', 'api_key': key})
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={'Accept': 'application/json'}), timeout=60) as r:
            data = json.loads(r.read().decode('utf-8'))
    except Exception as e:
        sys.exit(f'Could not reach SerpApi: {e}')
    if data.get('error'):
        sys.exit('SerpApi error: ' + str(data['error']))

    metrics = parse(data)
    if not metrics.get('citations'):
        sys.exit('No citation numbers in the response; keeping the previous values.')

    metrics['updated'] = datetime.now(timezone.utc).strftime('%Y-%m-%d')
    metrics['profile_url'] = profile_url
    header = ('# Google Scholar metrics, updated automatically every week by\n'
              '# .github/workflows/update-scholar.yml (via SerpApi). You do not need to edit this file.\n')
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(header)
        yaml.safe_dump(metrics, f, sort_keys=False, allow_unicode=True)
    print(f"Citations {metrics['citations']} · h-index {metrics.get('h_index')} · i10-index {metrics.get('i10_index')}")
    summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary:
        open(summary, 'a', encoding='utf-8').write(
            f"## Google Scholar metrics\n\nCitations **{metrics['citations']}** · h-index **{metrics.get('h_index')}** · "
            f"i10-index **{metrics.get('i10_index')}** (updated {metrics['updated']})\n")


if __name__ == '__main__':
    main()
