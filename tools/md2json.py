"""Konversi file CP-TP-ATP_SD_*.md menjadi JSON ringkas untuk aplikasi RPM.
Pemakaian: python md2json.py <folder_md> <folder_keluaran>
"""
import json, re, sys, pathlib

HLM = re.compile(r'\s*\(hlm\.? [^)]*\)')

def clean(t):
    return HLM.sub('', t).strip()

def parse_front(text):
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    meta = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(':')
        meta[k.strip()] = v.strip()
    return meta, text[m.end():]

def listval(v):
    return [x.strip() for x in v.strip('[]').split(',') if x.strip()]

def parse(path):
    text = path.read_text(encoding='utf-8')
    meta, body = parse_front(text)
    kode = meta['kode_mapel']
    out = {
        'mapel': meta['mapel'], 'kode': kode, 'jenjang': meta['jenjang'],
        'fase': listval(meta['fase']),
        'sumber_cp': meta['sumber_cp'], 'acuan_tp_atp': meta['acuan_tp_atp'],
        'versi': meta['versi'], 'tanggal': meta['tanggal'],
        'elemen': [], 'fase_detail': {}, 'tp': [], 'atp': {}
    }
    # daftar elemen
    de = re.search(r'^## DAFTAR ELEMEN\n(.*?)(?=^## )', body, re.S | re.M).group(1)
    for line in de.splitlines():
        m = re.match(r'- (E\d+): (.*?) \| fase: \[(.*)\]', line)
        if m:
            out['elemen'].append({'id': m.group(1), 'nama': m.group(2).strip(), 'fase': listval(m.group(3))})
    # per fase
    fases = re.split(r'^## FASE ([A-Z])\n', body, flags=re.M)
    for i in range(1, len(fases), 2):
        f, chunk = fases[i], fases[i + 1]
        chunk = re.split(r'^## (?!#)', chunk, flags=re.M)[0]
        if '[FASE TIDAK ADA DI DOKUMEN]' in chunk.split('###')[0]:
            continue
        fd = {'cp_umum': '', 'elemen': {}}
        m = re.search(r'^### CP-UMUM\n(.*?)(?=^### )', chunk, re.S | re.M)
        if m: fd['cp_umum'] = clean(m.group(1))
        for em in re.finditer(r'^### ELEMEN (E\d+): (.*?)\n(.*?)(?=^### )', chunk, re.S | re.M):
            eid, ename, eb = em.group(1), em.group(2).strip(), em.group(3)
            cp = re.search(r'^#### CP-ELEMEN\n(.*?)(?=^#### )', eb, re.S | re.M)
            fd['elemen'][eid] = {'nama': ename, 'cp': clean(cp.group(1)) if cp else ''}
        out['fase_detail'][f] = fd
        # TP (semua blok ##### di fase ini)
        for tm in re.finditer(r'^##### (\S+)\n(.*?)(?=^#{2,5} |\Z)', chunk, re.S | re.M):
            code, tb = tm.group(1), tm.group(2)
            tp = {'kode': code, 'fase': f, 'elemen': code.split('-')[2]}
            key = None
            for line in tb.splitlines():
                a = re.match(r'- ([a-z_]+): ?(.*)', line)
                b = re.match(r'\s{2,}- (.*)', line)
                if a:
                    key, val = a.group(1), a.group(2).strip()
                    tp[key] = val
                elif b and key == 'kktp':
                    tp.setdefault('kktp_list', []).append(b.group(1).strip())
            tp.pop('frasa_cp', None); tp.pop('alternatif_perumusan', None); tp.pop('kompetensi', None)
            tp['kktp'] = tp.pop('kktp_list', [])
            tp['kelas'] = int(tp['kelas']); tp['semester'] = int(tp['semester'])
            tp['dimensi_profil'] = [x.strip() for x in tp['dimensi_profil'].split(',')]
            out['tp'].append(tp)
        # ATP
        am = re.search(r'^### ATP FASE [A-Z]\n(.*?)(?=^### |\Z)', chunk, re.S | re.M)
        if am:
            for km in re.finditer(r'^#### Kelas (\d+) Semester (\d)\n(.*?)(?=^#### |\Z)', am.group(1), re.S | re.M):
                codes = re.findall(r'^\d+\. (\S+) \|', km.group(3), re.M)
                out['atp'][f'{km.group(1)}-{km.group(2)}'] = codes
    return out

def validate(d):
    errs = []
    tpmap = {t['kode']: t for t in d['tp']}
    if len(tpmap) != len(d['tp']): errs.append('kode TP ganda')
    seen = []
    for ks, codes in d['atp'].items():
        k, s = map(int, ks.split('-'))
        for c in codes:
            seen.append(c)
            t = tpmap.get(c)
            if not t: errs.append(f'ATP {ks}: {c} tidak ada di daftar TP')
            elif (t['kelas'], t['semester']) != (k, s): errs.append(f'{c}: atribut kelas/semester beda dengan ATP {ks}')
    for c in tpmap:
        if seen.count(c) != 1: errs.append(f'{c} muncul {seen.count(c)}x di ATP')
    for t in d['tp']:
        if len(t['kktp']) < 3: errs.append(f"{t['kode']}: KKTP < 3")
        for k in ('rumusan', 'lingkup_materi', 'level_solo'):
            if not t.get(k): errs.append(f"{t['kode']}: {k} kosong")
        fd = d['fase_detail'].get(t['fase'], {})
        if t['elemen'] != 'LE' and t['elemen'] not in fd.get('elemen', {}):
            errs.append(f"{t['kode']}: elemen tidak ditemukan")
    for f, fd in d['fase_detail'].items():
        for eid, e in fd['elemen'].items():
            if not e['cp']: errs.append(f'Fase {f} {eid}: CP kosong')
    return errs

def main(src, dst):
    src, dst = pathlib.Path(src), pathlib.Path(dst)
    dst.mkdir(parents=True, exist_ok=True)
    index, ok = [], True
    for p in sorted(src.glob('CP-TP-ATP_SD_*.md')):
        d = parse(p)
        # urutan ATP ditulis ke setiap TP
        for ks, codes in d['atp'].items():
            for i, c in enumerate(codes, 1):
                for t in d['tp']:
                    if t['kode'] == c: t['urutan_atp'] = i
        errs = validate(d)
        ok &= not errs
        fn = f"{d['kode']}.json"
        (dst / fn).write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
        kelas = sorted({t['kelas'] for t in d['tp']})
        index.append({'kode': d['kode'], 'mapel': d['mapel'], 'fase': d['fase'], 'kelas': kelas,
                      'file': fn, 'jumlah_tp': len(d['tp']), 'versi': d['versi'], 'tanggal': d['tanggal']})
        size = (dst / fn).stat().st_size
        print(f"{fn:10} {d['mapel'][:38]:38} fase={','.join(d['fase']):6} TP={len(d['tp']):3} "
              f"elemen={sum(len(f['elemen']) for f in d['fase_detail'].values()):3} {size/1024:6.1f} KB "
              f"{'OK' if not errs else 'MASALAH: ' + '; '.join(errs[:5])}")
    (dst / 'index.json').write_text(json.dumps({'jenjang': 'SD', 'mapel': index}, ensure_ascii=False, indent=1), encoding='utf-8')
    print('SEMUA VALID' if ok else 'ADA MASALAH')

if __name__ == '__main__':
    main(*sys.argv[1:3])
