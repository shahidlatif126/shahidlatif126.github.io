#!/usr/bin/env python3
"""
Fetch DOIs, links and abstracts for every paper in _data/publications.yml
and save them to _data/pub_meta.yml (keyed by each paper's id).

Sources (free, no key needed): Crossref, then OpenAlex, then Semantic Scholar.
Runs on GitHub Actions via .github/workflows/fetch-publications.yml.
Papers that already have an abstract are skipped unless --force is given.

Optional: set a repository variable CONTACT_EMAIL (Settings > Secrets and variables >
Actions > Variables) so Crossref and OpenAlex can use their faster "polite" service.
"""
import difflib, html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBS = os.path.join(ROOT, '_data', 'publications.yml')
META = os.path.join(ROOT, '_data', 'pub_meta.yml')
CONTACT = os.environ.get('CONTACT_EMAIL', '').strip()
UA = 'academic-website-publication-fetcher/1.0' + (f' (mailto:{CONTACT})' if CONTACT else '')
FORCE = '--force' in sys.argv


def with_contact(params):
    if CONTACT:
        params['mailto'] = CONTACT
    return params


def get_json(url, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/json'})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(2 * (i + 1))
        except Exception:
            time.sleep(2 * (i + 1))
    return None


def norm(s):
    return re.sub(r'[^a-z0-9]', '', html.unescape(str(s or '')).lower())


def similar(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def clean_abstract(text):
    if not text:
        return ''
    t = html.unescape(re.sub(r'<[^>]+>', ' ', text))          # strip JATS / HTML tags
    t = re.sub(r'\s+', ' ', t).strip()
    t = re.sub(r'^(abstract|summary)\s*[:.\-–]?\s*', '', t, flags=re.I)
    return t if len(t) > 80 else ''


def from_inverted_index(inv):
    if not inv:
        return ''
    pos = {}
    for word, places in inv.items():
        for p in places:
            pos[p] = word
    return ' '.join(pos[i] for i in sorted(pos))


def crossref_by_doi(doi):
    q = urllib.parse.urlencode(with_contact({}))
    d = get_json('https://api.crossref.org/works/' + urllib.parse.quote(doi) + ('?' + q if q else ''))
    return (d or {}).get('message')


def crossref_search(title):
    q = urllib.parse.urlencode(with_contact({'query.bibliographic': title, 'rows': 5,
                                             'select': 'DOI,title,abstract,URL,author'}))
    d = get_json('https://api.crossref.org/works?' + q)
    best, score = None, 0
    for it in ((d or {}).get('message') or {}).get('items', []):
        t = (it.get('title') or [''])[0]
        s = similar(t, title)
        authors = ' '.join(a.get('family', '') for a in it.get('author', []) or [])
        if s > score and 'latif' in authors.lower():
            best, score = it, s
    return best if score >= 0.90 else None


def openalex_by_doi(doi):
    q = urllib.parse.urlencode(with_contact({}))
    return get_json('https://api.openalex.org/works/https://doi.org/' + urllib.parse.quote(doi) + ('?' + q if q else ''))


def openalex_search(title):
    q = urllib.parse.urlencode(with_contact({'search': title, 'per-page': 5}))
    d = get_json('https://api.openalex.org/works?' + q)
    best, score = None, 0
    for it in (d or {}).get('results', []):
        s = similar(it.get('title') or it.get('display_name'), title)
        if s > score:
            best, score = it, s
    return best if score >= 0.90 else None


def semantic_scholar(doi):
    d = get_json('https://api.semanticscholar.org/graph/v1/paper/DOI:' + urllib.parse.quote(doi) + '?fields=abstract,url')
    return d or {}


def fetch_one(p, old):
    rec = dict(old or {})
    doi = (p.get('doi') or rec.get('doi') or '').strip()
    abstract = rec.get('abstract', '')
    url = rec.get('url', '')

    if not doi:
        it = crossref_search(p['title'])
        if it:
            doi = it.get('DOI', '')
            abstract = abstract or clean_abstract(it.get('abstract'))
            url = url or it.get('URL', '')
    if doi and not abstract:
        it = crossref_by_doi(doi)
        if it:
            abstract = clean_abstract(it.get('abstract'))
            url = url or it.get('URL', '')
    if not abstract:
        oa = openalex_by_doi(doi) if doi else openalex_search(p['title'])
        if oa:
            abstract = clean_abstract(from_inverted_index(oa.get('abstract_inverted_index')))
            if not doi and oa.get('doi'):
                doi = oa['doi'].replace('https://doi.org/', '')
            url = url or (oa.get('primary_location') or {}).get('landing_page_url') or ''
    if doi and not abstract:
        abstract = clean_abstract(semantic_scholar(doi).get('abstract'))

    if doi: rec['doi'] = doi.lower() if doi.lower().startswith('10.') else doi
    if url: rec['url'] = url
    if abstract: rec['abstract'] = abstract
    return rec


def main():
    pubs = yaml.safe_load(open(PUBS, encoding='utf-8')) or []
    meta = yaml.safe_load(open(META, encoding='utf-8')) if os.path.exists(META) else {}
    meta = meta or {}
    ids = {p['id'] for p in pubs}
    meta = {k: v for k, v in meta.items() if k in ids}            # drop removed papers
    missing = []
    for p in pubs:
        old = meta.get(p['id'], {})
        if old.get('abstract') and old.get('doi') and not FORCE:
            continue
        rec = fetch_one(p, old)
        if rec:
            meta[p['id']] = rec
        if not rec.get('abstract'):
            missing.append(p['title'])
        print(('OK   ' if rec.get('abstract') else 'MISS ') + p['title'][:90], flush=True)
        time.sleep(0.4)

    header = ('# Filled automatically by the "Fetch publication details" tool '
              '(.github/workflows/fetch-publications.yml).\n'
              "# Holds each paper's DOI, link and abstract, keyed by the paper's id.\n"
              '# You can also paste or correct an abstract here by hand; the tool keeps it.\n')
    with open(META, 'w', encoding='utf-8') as f:
        f.write(header)
        yaml.safe_dump(meta or {}, f, sort_keys=False, allow_unicode=True, width=100)

    found = sum(1 for p in pubs if meta.get(p['id'], {}).get('abstract'))
    report = f'Abstracts found for {found} of {len(pubs)} publications.\n'
    if missing:
        report += '\nStill missing (paste these by hand in _data/pub_meta.yml if needed):\n' + \
                  '\n'.join('- ' + t for t in missing) + '\n'
    print('\n' + report)
    summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary:
        open(summary, 'a', encoding='utf-8').write('## Publication details\n\n' + report)


if __name__ == '__main__':
    main()
