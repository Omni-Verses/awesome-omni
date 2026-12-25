#!/usr/bin/env python3
"""Rebuild the tables of README.md and docs/ from the CSV files in data/. Standard library only.

    python3 scripts/build.py           write the files
    python3 scripts/build.py --check   check the data and report whether the files are up to date
"""
import csv, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
load = lambda n: list(csv.DictReader(open(ROOT / 'data' / f'{n}.csv', encoding='utf8')))
MODELS, MODS, BENCH, DATA, SURVEYS, SOURCES = (load(n) for n in ('models', 'modalities', 'benchmarks', 'datasets', 'surveys', 'sample_sources'))
MOD = {m['id']: m for m in MODS}

SHORT = {'speech': 'speech', 'audio': 'sound', 'music': 'music', 'xray': 'X-ray', 'ct': 'CT', 'mri': 'MRI', 'pet': 'PET', 'oct': 'OCT', 'ecg': 'ECG', 'eeg': 'EEG', 'emg': 'EMG', 'meg': 'MEG',
         'fmri': 'fMRI', 'fnirs': 'fNIRS', 'imu': 'IMU', 'sar': 'SAR', 'lidar': 'LiDAR', 'depth': 'depth', 'thermal': 'thermal', 'point_cloud': 'point cloud', 'pathology': 'pathology slide',
         'ultrasound': 'ultrasound', 'fundus_derm': 'fundus or skin image', 'surgical_video': 'endoscopy video', 'microscopy': 'microscopy', 'invasive_neural': 'intracranial signal', 'ppg_wearable': 'wearable signal',
         'other_physio': 'other physiological signal', 'heart_lung_sound': 'heart and lung sound', 'tactile_image': 'touch', 'mmwave': 'mmWave radar', 'wifi_csi': 'WiFi', 'rfid': 'RFID', 'pose_motion': 'body motion',
         'enose': 'electronic nose', 'gnss_track': 'GPS track', 'gaze': 'gaze', 'event': 'event camera', 'time_series': 'time series', 'multispectral': 'multispectral', 'hyperspectral': 'hyperspectral', 'dem': 'elevation',
         'climate_grid': 'climate grid', 'symbolic_music': 'sheet music', 'robot_state_action': 'robot state', 'force_torque': 'force', 'scene3d': '3D scene', 'rgbd': 'RGB-D', 'molecule': 'molecule', 'protein': 'protein',
         'genome': 'DNA or RNA', 'crystal': 'crystal', 'reaction': 'chemical reaction', 'nmr': 'NMR', 'spectroscopy': 'spectrum', 'mass_spec': 'mass spectrum', 'astro_image': 'telescope image', 'astro_spectrum': 'stellar spectrum',
         'light_curve': 'light curve', 'ehr': 'health record', 'clinical_text': 'clinical text', 'reads_variants': 'gene variants', 'formula': 'formula', 'code': 'code', 'table': 'table', 'graph': 'graph', 'gui_web': 'web or GUI',
         'gui_action': 'GUI action', 'actuation': 'device control', 'vector_gis': 'map vector', 'cad': 'CAD', 'mesh': '3D mesh', 'face_gesture': 'face and gesture', 'spatial_audio': 'spatial audio', 'station_obs': 'weather station',
         'simulation_field': 'simulation field', 'knowledge_graph': 'knowledge graph', 'single_cell': 'single-cell data', 'bioacoustics': 'animal sound', 'seismogram': 'seismogram', 'svg': 'SVG', 'transactions': 'transactions'}
OTHER = {'uwb': 'ultra-wideband', 'ndvi_map': 'vegetation map', 'lulc_map': 'land cover map', '3d_asset': '3D asset', '3d_scan': '3D scan', 'sparse_6dof_poses': 'sparse 6-DoF poses', 'transcriptomics': 'RNA expression'}
HOW = {'tools': 'Tools', 'alignment': 'Alignment', 'connector': 'Connector', 'joint': 'Joint', 'other': 'Other', 'undisclosed': 'Not disclosed'}
SUB = [('P1', 'language_audiovisual', 'Language, vision and audio', 'image video speech music'), ('P2', 'touch_smell_taste', 'Touch, smell and taste', 'tactile_image vibrotactile enose odor_molecule'),
       ('P3', 'body_expression', 'Body and expression', 'pose_motion face_gesture sign_language gaze'), ('I1', 'imaging', 'Imaging beyond RGB', 'depth thermal hyperspectral event'),
       ('I2', '3d_spatial', '3D and spatial data', 'point_cloud lidar dem scene3d'), ('I3', 'medical_imaging', 'Medical imaging', 'xray mri ultrasound pathology'),
       ('I4', 'physio_neural', 'Physiological and neural signals', 'ecg eeg fmri ppg_wearable'), ('I5', 'radar_radio_acoustic', 'Radar, radio and acoustic sensing', 'mmwave wifi_csi sonar weather_radar'),
       ('I6', 'motion_force_state', 'Motion, force and machine state', 'imu force_torque robot_state_action battery'), ('I7', 'scientific_observation', 'Scientific observation', 'astro_spectrum seismogram climate_grid mass_spec'),
       ('S1', 'graphics_programs', 'Graphics and design programs', 'cad svg gui_web symbolic_music'), ('S2', 'documents_tables_code', 'Documents, tables and code', 'table code graph ehr'),
       ('S3', 'scientific_notation', 'Scientific notation', 'molecule protein genome crystal'), ('S4', 'machine_records', 'Machine and system records', 'logs can_bus gui_action ais')]
FIELDS = {'section': {'common', 'extended', 'domain', 'agentic'}, 'integration': set(HOW)}


def nm(x, out=False):
    if out and x == 'robot_state_action': return 'action'
    if x.startswith('other:'): return OTHER.get(x[6:], x[6:].replace('_', ' '))
    return SHORT.get(x, MOD[x]['name_en'][0].lower() + MOD[x]['name_en'][1:])
ids = lambda s: [x for x in s.split(';') if x]
day = lambda r: r['date'].replace('-', '&#8209;')      # keeps the date on one line
esc = lambda s: s.replace('|', r'\|').replace('*', r'\*')
lst = lambda s, out=False: ', '.join(nm(x, out) for x in ids(s))
def io(r):
    a, b = lst(r['inputs']), lst(r['outputs'], True)
    c = [x for x in (lst(r['inputs_shown_only']), lst(r['outputs_shown_only'], True)) if x]
    t = f"{a or '-'} → {b or 'labels or embeddings'}" if a or b else ''
    shown = (f"in: {lst(r['inputs_shown_only'])}" if r['inputs_shown_only'] else '') + ('; ' if len(c) == 2 else '') + (f"out: {lst(r['outputs_shown_only'], True)}" if r['outputs_shown_only'] else '')
    return t + (('<br>' if t else '') + f'<sub>shown only, {shown}</sub>' if c else '')
def links(r): return ' · '.join(x for x in (f"[Code]({r['code']})" if r['code'] else '', f"[Page]({r['project']})" if r['project'] else '') if x)
def table(head, rows): return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '|'.join([':--'] * len(head)) + '|'] + ['| ' + ' | '.join(r) + ' |' for r in rows])
def find(name, title):
    """Span of the name in the title, ignoring case, spaces and punctuation; whole words only."""
    at = [i for i, c in enumerate(title) if c.isalnum()]; t = ''.join(title[i].lower() for i in at); n = ''.join(c for c in name.lower() if c.isalnum()); k = t.find(n) if n else -1
    while k >= 0:
        a, b = at[k], at[k + len(n) - 1] + 1
        if not (a and title[a - 1].isalnum()) and not (b < len(title) and title[b].isalnum()): return a, b
        k = t.find(n, k + 1)
def heading(name, title):
    """The title with the name in bold. The name is written separately only if the title does not contain it."""
    core, _, note = name.partition(' ('); words = lambda s: set(re.findall(r'\w+', s.lower())); head = title.split(':')[0]
    span = find(core, title) or find(core + 's', title) or (find(head, title) if ':' in title and find(head, core) and find(head, core)[0] == 0 else None)
    if span:
        a, b = span; b += core.endswith('+') and title[b:b + 1] == '+'
        return '', f'{esc(title[:a])}**{esc(title[a:b])}**{esc(title[b:])}'
    return f"**{esc(core if note and words(note) <= words(title) else name)}**<br>", esc(title)
def work(r, live=False):
    name, title = heading(r['name'], r['title'])
    return f"{name}[{title}]({r['paper']})" + ('<br><sub>⚡ real-time response</sub>' if live and r['real_time'] else '')
def models(sec, grp):
    rs = [r for r in MODELS if (r['section'], r['group']) == (sec, grp)]
    how = sec not in ('extended', 'agentic')          # there the heading already says it
    return table(['Date', 'Model', 'Input → output'] + ['Integration'] * how + ['Venue', 'Links'],
                 [[day(r), work(r, True), io(r)] + [HOW[r['integration']]] * how + [r['venue'], links(r)] for r in rs])

used_in, used_out = {m: [] for m in MOD}, {m: [] for m in MOD}
for r in MODELS:
    for m in ids(r['inputs']):
        if m in MOD: used_in[m].append(r)
    for m in ids(r['outputs']):
        if m in MOD: used_out[m].append(r)
covered = {m for m in MOD if used_in[m] or used_out[m]}

def overview():
    c = Counter(r['section'] for r in MODELS)
    return (f"**{len(MODELS)}** models and systems · **{len(MODS)}** modalities, **{len(covered)}** of them covered · **{len(BENCH)}** benchmarks · **{len(DATA)}** datasets · "
            f"**{sum(bool(r['code']) for r in MODELS)}** works with code")
def modmap():
    rows = []
    for code, s, name, pics in SUB:
        ms = [m for m in MODS if m['subclass'] == s]; cov = [m for m in ms if m['id'] in covered]; n = len({r['name'] + r['paper'] for m in ms for r in used_in[m['id']] + used_out[m['id']]})
        im = ' '.join(f'<img src="assets/samples/{p}.png" width="68" alt="{MOD[p]["name_en"]}" title="{MOD[p]["name_en"]}">' for p in pics.split())
        rows.append([f'**{code}**', f'[{name}](docs/modalities.md#{code.lower()})', im, f'{len(cov)} of {len(ms)}', str(n)])
    return table(['', 'Subclass', 'Samples', 'Covered', 'Models'], rows)
def bench(g): return table(['Date', 'Benchmark', 'Input', 'Size', 'Output', 'What it controls', 'Links'], [[day(r), work(r), r['inputs'], r['size'], r['output'], r['control'], links(r)] for r in sorted((r for r in BENCH if r['group'] == g), key=lambda r: r['date'], reverse=True)])
def data(g): return table(['Date', 'Dataset', 'Modalities', 'Size', 'Where pairs and labels come from', 'Links'], [[day(r), work(r), r['modalities'], r['size'], r['pairs_from'], links(r)] for r in DATA if r['group'] == g])
def surveys(): return table(['Date', 'Survey', 'Organized by', 'Venue', 'Links'], [[day(r), f"[{esc(r['title'])}]({r['paper']})", r['organized_by'], r['venue'], links(r)] for r in SURVEYS])

def block(key):
    kind, *a = key.split(':')
    return {'overview': overview, 'map': modmap, 'models': models, 'count': lambda s, g=None: str(sum(r['section'] == s and g in (None, r['group']) for r in MODELS)), 'benchmarks': bench, 'datasets': data, 'surveys': surveys}[kind](*a)
def readme():
    t = (ROOT / 'README.md').read_text(encoding='utf8')
    def f(m):
        inline = '\n' not in m[2]; b = block(m[1]); return f'<!-- BEGIN {m[1]} -->' + (b if inline else f'\n\n{b}\n\n') + f'<!-- END {m[1]} -->'
    return re.sub(r'<!-- BEGIN (.+?) -->(.*?)<!-- END \1 -->', f, t, flags=re.S)

def page():
    L = ['<!-- Generated by scripts/build.py. Edit data/*.csv instead. -->', '', '# Find a model by modality', '', '[Back to the list](../README.md)', '',
         f'All {len(MODS)} modalities of the map, with the models that report results for them. Newest models come first; where there are more than 15, the newest 15 are shown and the rest are in [`data/models.csv`](../data/models.csv). '
         'A dash marks a modality that no listed model with at least three modalities covers. That is a gap in this list and possibly in the field: models that pair one modality with text alone are outside its scope.', '',
         '**Jump to:** ' + ' · '.join(f'[{c} {n}](#{c.lower()})' for c, _, n, _ in SUB), '']
    def who(rs):
        if not rs: return '-'
        s = ', '.join(f"[{esc(r['name'])}]({r['paper']})" for r in rs[:15]); return f'**{len(rs)}**: ' + s + (', …' if len(rs) > 15 else '')
    cls = {'P': 'Perceptual', 'I': 'Instrumental', 'S': 'Symbolic'}; last = ''
    why = {'P': 'What people sense or express with their bodies; anyone can judge it.', 'I': 'What instruments measure and people cannot sense; reading it takes training.', 'S': 'What people or machines write under a formal convention; a program can parse it.'}
    for code, s, name, _ in SUB:
        if code[0] != last: last = code[0]; L += [f'## {cls[last]} modalities', '', why[last], '']
        L += [f'<a id="{code.lower()}"></a>', '', f'### {code} {name}', '',
              table(['Sample', 'Modality', 'Models that read it', 'Models that generate it'],
                    [[f'<img src="../assets/samples/{m["id"]}.png" width="96" alt="{m["name_en"]}">', f'**{m["name_en"]}**', who(used_in[m['id']]), who(used_out[m['id']])] for m in MODS if m['subclass'] == s]), '']
    return '\n'.join(L + ['Sources and licenses of the samples: [IMAGE_CREDITS.md](../IMAGE_CREDITS.md).', ''])

def credits():
    L = ['<!-- Generated by scripts/build.py from data/sample_sources.csv. -->', '', '# Image credits', '', 'The thumbnails in `assets/samples/` show one sample per modality and also appear, smaller, in `assets/overview.png`. Samples were cropped, resized or plotted from the sources below. '
         'Adaptations of share-alike samples are available under the same license. Samples marked "own work" were drawn for this project and contain no real records. The pictures of applications in `assets/overview.png` were generated with an image model and show no real person or patient.', '']
    def src(u): return ', '.join(f'[source{i + 1 if ";" in u else ""}]({x.strip()})' for i, x in enumerate(u.split(' ; '))) if u else '-'
    return '\n'.join(L + [table(['Modality', 'What is shown', 'Author', 'License', 'Source'], [[MOD[r['id']]['name_en'], esc(r['description']), esc(r['author']), r['license'], src(r['source_url'])] for r in SOURCES]), ''])

def validate():
    e = []
    for i, r in enumerate(MODELS, 2):
        w = f"data/models.csv line {i} ({r['name']})"
        for k in ('name', 'title', 'date', 'paper', 'section', 'group', 'integration'):
            if not r[k]: e.append(f'{w}: {k} is empty')
        if not re.fullmatch(r'\d{4}-\d{2}', r['date']): e.append(f'{w}: date must be YYYY-MM')
        for k, ok in FIELDS.items():
            if r[k] not in ok: e.append(f'{w}: {k} must be one of {sorted(ok)}')
        if f"BEGIN models:{r['section']}:{r['group']} " not in (ROOT / 'README.md').read_text(encoding='utf8'): e.append(f"{w}: no README table for {r['section']}/{r['group']}")
        ms = [x for k in ('inputs', 'outputs', 'inputs_shown_only', 'outputs_shown_only') for x in ids(r[k])]
        e += [f'{w}: unknown modality {x}' for x in ms if x not in MOD and not x.startswith('other:')]
        if len(set(ms)) < 3: e.append(f'{w}: fewer than three modalities')
        for k in ('paper', 'code', 'project'):
            if r[k] and not r[k].startswith('http'): e.append(f'{w}: {k} is not a URL')
    d = Counter(r['paper'] for r in MODELS); e += [f'data/models.csv: {p} appears {n} times' for p, n in d.items() if n > 1]
    keys = [(r['date'], r['name'].lower()) for r in MODELS]
    if keys != sorted(keys, reverse=True): e.append('data/models.csv: rows must be sorted by date, newest first')
    return e

if __name__ == '__main__':
    err = validate()
    if err: print('\n'.join(err)); sys.exit(1)
    out = {'README.md': readme(), 'docs/modalities.md': page(), 'IMAGE_CREDITS.md': credits()}
    if '--check' in sys.argv:
        old = [n for n, t in out.items() if not (ROOT / n).exists() or (ROOT / n).read_text(encoding='utf8') != t]
        print('out of date, run scripts/build.py: ' + ', '.join(old) if old else 'data valid, files up to date'); sys.exit(bool(old))
    for n, t in out.items(): (ROOT / n).write_text(t, encoding='utf8'); print(n, len(t) // 1024, 'KB')
