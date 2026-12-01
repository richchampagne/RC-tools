# rcnsp.py
# Rich Champagne
# 261130.1437
#
# rcnsp [--keys file] [--db file] [--nocompress] [--verbose] [file|mask ...]
# build: uvx --with pycryptodome pyinstaller --onefile rcnsp.py

# /// script
# dependencies = ["pycryptodome"]
# ///

import glob, hashlib, json, os, re, struct, subprocess, sys, time, urllib.request
from Crypto.Cipher import AES
from Crypto.Util import Counter
try:
    import msvcrt
except ImportError:
    msvcrt = None

class Cancel(Exception):
    pass

def esc():
    while msvcrt and msvcrt.kbhit():
        c = msvcrt.getch()
        if c in (b'\x00', b'\xe0'):
            msvcrt.getch()
        elif c in (b'\x1b', b'q', b'Q'):
            return True
    return False

CT = {0: 'Meta', 1: 'Program', 2: 'Data', 3: 'Control', 4: 'HtmlDocument',
      5: 'LegalInformation', 6: 'DeltaFragment'}
MT = {0x80: 'Application', 0x81: 'Patch', 0x82: 'AddOnContent', 0x83: 'Delta'}

def readkeys(path):
    k = {}
    for line in open(path):
        if '=' in line:
            a, b = line.split('=', 1)
            k[a.strip().lower()] = b.strip()
    return k

def mul(t):
    v = int.from_bytes(t[::-1], 'big') << 1
    if v >> 128:
        v ^= (1 << 128) | 0x87
    return (v & ((1 << 128) - 1)).to_bytes(16, 'big')[::-1]

def xts(key, data):
    k1 = AES.new(key[:16], AES.MODE_ECB)
    k2 = AES.new(key[16:], AES.MODE_ECB)
    out = b''
    for sector in range(len(data) // 0x200):
        tw = k2.encrypt(sector.to_bytes(16, 'big'))
        for q in range(sector * 0x200, sector * 0x200 + 0x200, 16):
            x = bytes(a ^ b for a, b in zip(data[q:q + 16], tw))
            out += bytes(a ^ b for a, b in zip(k1.decrypt(x), tw))
            tw = mul(tw)
    return out

def pfs(data):
    count, slen = struct.unpack('<II', data[4:12])
    tab = data[16:16 + 24 * count + slen]
    base = 16 + len(tab)
    r = {}
    for i in range(count):
        off, size, so, _ = struct.unpack('<QQII', tab[24 * i:24 * i + 24])
        s = tab[24 * count + so:]
        r[s[:s.index(b'\0')].decode()] = (base + off, size)
    return r, base

def header(keys, nca):
    h = xts(bytes.fromhex(keys['header_key']), nca[:0xC00])
    if h[0x200:0x204] != b'NCA3':
        raise ValueError('cannot decrypt NCA header, wrong keys?')
    return h

def keygen(h):
    return max(h[0x206], h[0x220])

LAST = b''

def metaxml(keys, nsp, ents):
    global LAST
    mn = [n for n in ents if n.endswith('.cnmt.nca')][0]
    off, size = ents[mn]
    nsp.seek(off)
    nca = nsp.read(size)
    h = header(keys, nca)
    mk = max(keygen(h) - 1, 0)
    kaek = ('application', 'ocean', 'system')[h[0x207]]
    area = AES.new(bytes.fromhex(keys['key_area_key_%s_%02x' % (kaek, mk)]),
                   AES.MODE_ECB).decrypt(h[0x300:0x340])
    for i in range(4):
        st, en = struct.unpack('<II', h[0x240 + i * 16:0x248 + i * 16])
        if en > st:
            break
    st, en = st * 0x200, en * 0x200
    fs = h[0x400 + i * 0x200:0x600 + i * 0x200]
    sec = nca[st:en]
    if fs[4] == 3:
        ctr = bytearray(fs[0x140:0x148][::-1] + bytes(8))
        ctr[8:] = (st >> 4).to_bytes(8, 'big')
        sec = AES.new(area[0x20:0x30], AES.MODE_CTR, counter=Counter.new(
            128, initial_value=int.from_bytes(ctr, 'big'))).decrypt(sec)
    elif fs[4] != 1:
        raise ValueError('unknown section encryption')
    po, ps = struct.unpack('<QQ', fs[0x40:0x50])
    p, pbase = pfs(sec[po:po + ps])
    cn = [n for n in p if n.endswith('.cnmt')][0]
    c = sec[po + p[cn][0]:po + p[cn][0] + p[cn][1]]
    LAST = c
    tid, ver, typ = struct.unpack('<QIB', c[:13])
    ext, cnt = struct.unpack('<HH', c[14:18])
    dls = struct.unpack('<I', c[0x18:0x1C])[0]
    e = c[0x20:0x20 + ext]
    rec = []
    for i in range(cnt):
        r = c[0x20 + ext + i * 0x38:0x20 + ext + (i + 1) * 0x38]
        rec.append((r[:32].hex(), r[32:48].hex(),
                    int.from_bytes(r[48:54], 'little'), r[54]))
    mid = mn[:-9]
    rec.append((hashlib.sha256(nca).hexdigest(), mid, size, 0))
    x = ['<?xml version="1.0" encoding="utf-8"?>', '<ContentMeta>',
         '  <Type>%s</Type>' % MT[typ], '  <Id>0x%016x</Id>' % tid,
         '  <Version>%d</Version>' % ver,
         '  <RequiredDownloadSystemVersion>%d</RequiredDownloadSystemVersion>' % dls]
    gens = []
    for hs, cid, sz, t in rec:
        g = keygen(h)
        for ext_ in ('.nca', '.ncz'):
            if cid + ext_ in ents and t:
                nsp.seek(ents[cid + ext_][0])
                try:
                    g = keygen(header(keys, nsp.read(0xC00)))
                except ValueError:
                    pass
        gens.append(g)
        x += ['  <Content>', '    <Type>%s</Type>' % CT[t], '    <Id>%s</Id>' % cid,
              '    <Size>%d</Size>' % sz, '    <Hash>%s</Hash>' % hs,
              '    <KeyGeneration>%d</KeyGeneration>' % g, '  </Content>']
    x += ['  <Digest>%s</Digest>' % c[-32:].hex(),
          '  <KeyGenerationMin>%d</KeyGenerationMin>' % min(gens)]
    if len(e) >= 12:
        oid, rsv = struct.unpack('<QI', e[:12])
        x += ['  <RequiredSystemVersion>%d</RequiredSystemVersion>' % rsv,
              '  <OriginalId>0x%016x</OriginalId>' % oid]
    x.append('</ContentMeta>')
    return mid, '\n'.join(x).encode()

def nsp2cnmt(keys, path):
    with open(path, 'rb') as f:
        ents, base = pfs(f.read(0x100000))
        if not any(n.endswith('.cnmt.nca') for n in ents):
            return 'no cnmt.nca'
        mid, xml = metaxml(keys, f, ents)
        old = [n for n in ents if n.endswith('.cnmt.xml')]
        order = sorted(ents, key=lambda n: ents[n][0])
        if old:
            f.seek(ents[old[0]][0])
            raw = f.read(ents[old[0]][1])
            cur = raw.replace(b'\r\n', b'\n').lstrip(b'\xef\xbb\xbf').rstrip()
            if cur == xml:
                msg = 'cnmt.xml ok'
            else:
                rd = rb'[ \t]*<(RequiredDownloadSystemVersion|RequiredSystemVersion|RequiredApplicationVersion)>.*?</\1>\n?'
                dl = rb'[ \t]*<Content>\n[ \t]*<Type>DeltaFragment</Type>.*?</Content>\n?'
                c2, x2 = re.sub(rd, b'', cur), re.sub(rd, b'', xml)
                c2 = re.sub(rb'<(/?)(PatchId|ApplicationId)>', rb'<\1OriginalId>', c2)
                c2, x2 = re.sub(dl, b'', c2, flags=re.S), re.sub(dl, b'', x2, flags=re.S)
                if c2 == x2:
                    msg = 'cnmt.xml ok (version fields, deltas and Id tag name ignored)'
                else:
                    a, b = c2.decode(errors='replace').split('\n'), x2.decode().split('\n')
                    d = next((i for i in range(min(len(a), len(b))) if a[i].strip() != b[i].strip()), min(len(a), len(b)))
                    msg = 'cnmt.xml differs at line %d: file has %r, rebuilt has %r, cnmt: %s' % (
                        d + 1, a[d].strip() if d < len(a) else None, b[d].strip() if d < len(b) else None,
                        LAST[:0x40].hex())
            if cur == raw:
                return msg
            repl = {old[0]: cur}
            msg = 'fixed'
        else:
            repl = {mid + '.cnmt.xml': xml}
            order = []
            for n in sorted(ents, key=lambda n: ents[n][0]):
                order.append(n)
                if n.endswith('.cnmt.nca'):
                    order.append(mid + '.cnmt.xml')
            msg = 'added'
        sizes = dict((n, ents[n][1]) for n in ents)
        sizes.update((n, len(v)) for n, v in repl.items())
        strs = b''.join(n.encode() + b'\0' for n in order)
        strs += bytes(32 - (16 + 24 * len(order) + len(strs)) % 32)
        head = struct.pack('<4sIII', b'PFS0', len(order), len(strs), 0)
        off = so = 0
        for n in order:
            head += struct.pack('<QQII', off, sizes[n], so, 0)
            off += sizes[n]
            so += len(n.encode()) + 1
        tmp = path + '.tmp'
        with open(tmp, 'wb') as o:
            o.write(head + strs)
            for n in order:
                if n in repl:
                    o.write(repl[n])
                    continue
                f.seek(ents[n][0])
                left = sizes[n]
                while left:
                    if esc():
                        raise Cancel
                    b = f.read(min(left, 1 << 24))
                    o.write(b)
                    left -= len(b)
    os.replace(tmp, path)
    return msg

def nsp2nsp(path):
    with open(path, 'rb') as f:
        h = f.read(16)
        if h[:4] != b'PFS0':
            return 'not a PFS0'
        count, slen = struct.unpack('<II', h[4:12])
        tab = f.read(24 * count + slen)
        old = h + tab
        base = len(old)
        ents = {}
        for i in range(count):
            off, size, so, _ = struct.unpack('<QQII', tab[24 * i:24 * i + 24])
            s = tab[24 * count + so:]
            ents[s[:s.index(b'\0')].decode()] = (off, size)
        xml = [n for n in ents if n.endswith('.cnmt.xml')]
        if not xml:
            return 'no cnmt.xml, not changed'
        f.seek(base + ents[xml[0]][0])
        txt = f.read(ents[xml[0]][1]).decode()
        need = {}
        for c in re.findall(r'<Content>(.*?)</Content>', txt, re.S):
            t, i, z, x = (re.search('<%s>(.*?)</%s>' % (k, k), c).group(1)
                          for k in ('Type', 'Id', 'Size', 'Hash'))
            if t == 'DeltaFragment':
                continue
            n = i + ('.cnmt.nca' if t == 'Meta' else '.nca')
            need[i + '.ncz' if i + '.ncz' in ents else n] = (int(z), x.lower())
        for n in need:
            if n not in ents:
                return 'missing ' + n + ', not changed'
        order = list(need)
        for ext in ('.cnmt.nca', '.cnmt.xml', '.tik', '.cert'):
            order += [n for n in ents if n.endswith(ext) and n not in order]
        order += [n for n in ents if not n.endswith(('.nca', '.ncz')) and n not in order]
        dropped = [n for n in ents if n not in order]
        strs = b''.join(n.encode() + b'\0' for n in order)
        strs += bytes(32 - (16 + 24 * len(order) + len(strs)) % 32)
        head = struct.pack('<4sIII', b'PFS0', len(order), len(strs), 0)
        off = so = 0
        for n in order:
            head += struct.pack('<QQII', off, ents[n][1], so, 0)
            off += ents[n][1]
            so += len(n.encode()) + 1
        head += strs
        rewrite = head != old
        if path.lower().endswith('.nsz') and list(ents) == order:
            rewrite = False
        tmp = path + '.tmp'
        o = open(tmp, 'wb') if rewrite else None
        if o:
            o.write(head)
        err = None
        for n in order:
            off, size = ents[n]
            f.seek(base + off)
            sha = hashlib.sha256() if n in need and not n.endswith('.ncz') else None
            if sha and need[n][0] != size:
                err = 'wrong size ' + n
                break
            while size:
                if esc():
                    err = 'canceled'
                    break
                b = f.read(min(size, 1 << 24))
                if not b:
                    err = 'truncated ' + n
                    break
                if sha:
                    sha.update(b)
                if o:
                    o.write(b)
                size -= len(b)
            if err:
                break
            if sha and sha.hexdigest() != need[n][1] and sha.hexdigest()[:32] != n.split('.')[0]:
                err = 'bad hash ' + n
                break
        if o:
            o.close()
    if err:
        if rewrite:
            os.remove(tmp)
        return err + ', not changed'
    if not rewrite:
        return 'ok'
    os.replace(tmp, path)
    return 'rebuilt' + (', dropped ' + ', '.join(dropped) if dropped else '')

URL = 'https://raw.githubusercontent.com/blawar/titledb/master/US.en.json'

def names(db):
    tsv = db + '.tsv'
    try:
        old = os.path.exists(db)
        if not old or time.time() - os.path.getmtime(db) > 7 * 86400:
            print(('updating' if old else 'downloading') + ' titledb:', w(URL))
            try:
                urllib.request.urlretrieve(URL, db + '.tmp')
                os.replace(db + '.tmp', db)
            except Exception as e:
                if not old:
                    raise
                print('titledb update failed, using old one:', w(e))
        if not os.path.exists(tsv) or os.path.getmtime(tsv) < os.path.getmtime(db):
            with open(db, encoding='utf-8') as f, open(tsv, 'w', encoding='utf-8') as o:
                for v in json.load(f).values():
                    if v.get('id') and v.get('name'):
                        o.write('%s\t%s\n' % (v['id'].upper(), v['name'].replace('\n', ' ')))
        with open(tsv, encoding='utf-8') as f:
            return dict(l.rstrip('\n').split('\t', 1) for l in f)
    except Exception as e:
        print('no titledb:', e)
        return {}

def official(db, tid):
    n = int(tid, 16)
    for c in (n, n & ~0xFFF if n & 0x800 else 0, (n & ~0xFFF) - 0x1000 if n & 0x1000 else 0):
        if c and '%016X' % c in db:
            s = re.sub('[\u2122\u00ae\u00a9]', '', db['%016X' % c]).replace(':', ' -')
            return re.sub(r'\s+', ' ', re.sub(r'[<>"/\\|?*]', '', s)).strip(' .')
    return None

def idver(path):
    with open(path, 'rb') as f:
        h = f.read(16)
        if h[:4] != b'PFS0':
            return None, None, 'not a PFS0'
        count, slen = struct.unpack('<II', h[4:12])
        tab = f.read(24 * count + slen)
        for i in range(count):
            off, size, so, _ = struct.unpack('<QQII', tab[24 * i:24 * i + 24])
            s = tab[24 * count + so:]
            if s[:s.index(b'\0')].endswith(b'.cnmt.xml'):
                f.seek(16 + len(tab) + off)
                txt = f.read(size).decode()
                i = re.search(r'<Id>0x([0-9a-fA-F]{16})</Id>', txt)
                v = re.search(r'<Version>(\d+)</Version>', txt)
                if i and v:
                    return i.group(1), v.group(1), ''
    return None, None, 'no cnmt.xml'

def newname(db, path):
    base, ext = os.path.splitext(os.path.basename(path))
    title = re.sub(r'\s*\([\d.]+ [KMGT]B\)', '', base.split('[')[0]).strip()
    i, v, why = idver(path)
    if why == 'not a PFS0' and ext.lower() not in ('.xci', '.xcz', '.nup'):
        return None, why
    if not i:
        i = re.search(r'\[([0-9a-fA-F]{16}(?:\+[0-9a-fA-F]{16})*)\]', base)
        v = re.search(r'\[v(\d+)\]', base)
        if not (i and v):
            return None, why + ' and no [TitleID] [vVersion] in file name'
        i, v = i.group(1), v.group(1)
    if '+' not in i:
        title = official(db, i) or title
    if not title:
        return None, 'no name in file name or titledb'
    return '%s [%s] [v%s]%s' % (title, i.upper(), v, ext), ''

def w(s):
    return '\033[97m%s\033[0m' % s

def gb(n):
    return '%.2f GB' % (n / 2 ** 30) if abs(n) >= 2 ** 30 else '%.1f MB' % (n / 2 ** 20)

def hms(e):
    h, m, s = int(e // 3600), int(e % 3600 // 60), e % 60
    if h:
        return '%d:%02d:%06.3f hrs' % (h, m, s)
    if m:
        return '%d:%06.3f mins' % (m, s)
    return '%.3f secs' % s

def nsz(keys, path):
    out = os.path.splitext(path)[0] + ('.xcz' if path.lower().endswith('.xci') else '.nsz')
    size, t0 = os.path.getsize(path), time.time()
    if os.path.exists(out):
        return w('duplicate, %s exists' % os.path.basename(out)), 0
    r = subprocess.Popen(['uv', 'tool', 'run', 'nsz', '--keys', keys, '-C', '--block',
                          '--quick-verify', '--fix-padding',
                          '--threads', str(os.cpu_count() or 4),
                          '--minimal-output', path],
                         stdout=subprocess.PIPE, bufsize=0)
    done = {'Compressing': 'Compressed', 'Verifying': 'Verified'}
    step, buf, live, dupe = 'Compressing', b'', False, False
    while True:
        try:
            c = r.stdout.read(1)
            stop = False
        except KeyboardInterrupt:
            c, stop = b'', True
        if c and c not in b'\r\n':
            buf += c
            continue
        if stop or esc():
            if msvcrt:
                subprocess.run(['taskkill', '/pid', str(r.pid), '/t', '/f'], capture_output=True)
            else:
                r.kill()
            r.wait()
            print('\033[?25h')
            for i in range(20):
                try:
                    if os.path.exists(out) and os.path.getmtime(out) >= t0 - 2:
                        os.remove(out)
                    break
                except OSError:
                    time.sleep(0.5)
            raise Cancel
        line, buf = buf.decode(errors='ignore').strip(), b''
        m = re.search(r'(\d+)% (\w+)', line)
        if m and m.group(2) == 'Done':
            print('\r  100%%: %s\033[K\033[?25h' % w(done.get(step, step)))
            step, live = 'Verifying', False
        elif m:
            step, live = m.group(2), True
            print('\r\033[?25l  %3d%%: %s\033[K' % (int(m.group(1)), w(step)), end='', flush=True)
        elif 'already exists' in line:
            dupe = True
        elif line and 'Failed to extract TitleID' not in line:
            print(line)
        if not c:
            break
    if live:
        print('\033[?25h')
    r.wait()
    if dupe:
        return w('duplicate, already compressed'), 0
    if r.returncode or not os.path.exists(out) or os.path.getmtime(out) < t0 - 2:
        return w('nsz failed'), 0
    new = os.path.getsize(out)
    if not new:
        return w('nsz failed'), 0
    os.remove(path)
    return 'compressed, ' + w('%s to %s, saved %s (%d%%) in %s' % (
        gb(size), gb(new), gb(size - new), (size - new) * 100 // size,
        hms(time.time() - t0))), size - new

VER = '261130.1437'
EXTS = ('.nsp', '.nsz', '.xci', '.xcz', '.nup')
HOME = os.path.dirname(sys.executable if getattr(sys, 'frozen', False)
                       else os.path.abspath(__file__))
Y, B, D = '\033[33m', '\033[94m', '\033[0m'

def usage():
    print(f"""
\033[93mRCnsp {VER}{D}  Rich Champagne
Copyright (c) 2026 Rich Champagne. All rights reserved.

Cleans, fixes, renames and compresses Switch games in one pass.

\033[97mrcnsp [--keys file] [--db file] [--nocompress] [--verbose] [file|mask ...]{D}

  No file or mask: every .nsp .nsz .xci .xcz .nup in the current folder.
  Folders and other file types are never touched.

  Each file goes through:
    {Y}cnmt{D}  adds a missing cnmt.xml or fixes a broken one, rebuilt from the
          encrypted cnmt.nca so it always matches the real contents
    {Y} nsp{D}  checks every NCA's size and SHA-256 against cnmt.xml, drops junk
          (deltas, leftovers), puts the parts in the standard order;
          rewritten only when something changes
    {Y}name{D}  renames to "Title [TitleID] [vVersion]" with the official name
          from titledb (updates and DLC named after their game)
    {Y} nsz{D}  .nsp -> .nsz, .xci -> .xcz: block compression on all cores,
          verified, original deleted only after a good verify

  Bad files go to .BAD, duplicates to .DUPE. A summary shows the total
  space saved. \033[93mq{D} or \033[93mCtrl+C{D} stops cleanly (half-written file deleted,
  errorlevel {B}3{D}).

  {Y}--keys{D}        keys file (default: prod.keys or keys.txt in the current
                folder, next to rcnsp, or in %USERPROFILE%\\.switch)
  {Y}--db{D}          titledb (default: US.en.json next to rcnsp,
                downloaded once, refreshed weekly)
  {Y}--nocompress{D}  check, fix and rename only
  {Y}--verbose{D}     also show the cnmt result when it's already fine

Examples:
  rcnsp                   do everything in this folder
  rcnsp z*                only names starting with z
  rcnsp --nocompress      fix and rename, keep .nsp/.xci
  rcnsp --keys d:\\keys\\prod.keys "Some Game.nsp"
""")

def findkeys():
    for d in (os.getcwd(), HOME, os.path.expanduser('~/.switch')):
        for n in ('prod.keys', 'keys.txt'):
            p = os.path.join(d, n)
            if os.path.isfile(p):
                return p
    return None

os.system('')
a = sys.argv[1:]
if a and a[0].lower() in ('-h', '--help', '/?', '-?', '/h'):
    usage()
    sys.exit(0)
keys = None
dbf = os.path.join(HOME, 'US.en.json')
comp, verbose = True, False
while a and a[0].startswith('--'):
    o = a[0].lower()
    if o == '--keys' and len(a) > 1:
        keys, a = a[1], a[2:]
    elif o == '--db' and len(a) > 1:
        dbf, a = a[1], a[2:]
    elif o == '--nocompress':
        comp, a = False, a[1:]
    elif o == '--verbose':
        verbose, a = True, a[1:]
    elif o in ('--nsz', '--bad'):
        a = a[1:]
    else:
        print('\033[31munknown switch: %s\033[0m  (rcnsp --help)' % a[0])
        sys.exit(2)
if keys and not os.path.isfile(keys):
    print('\033[31mkeys file not found: %s\033[0m' % keys)
    sys.exit(1)
keys = keys or findkeys()
if not keys:
    print('\033[31mno keys found\033[0m')
    print('  put prod.keys or keys.txt in the current folder, next to rcnsp,')
    print('  or in %s, or use: rcnsp --keys path\\prod.keys' % os.path.join(os.path.expanduser('~'), '.switch'))
    sys.exit(1)
k = readkeys(keys)
if 'header_key' not in k:
    print('\033[31mno header_key in %s, not a keys file?\033[0m' % keys)
    sys.exit(1)
print()
db = names(dbf)
files, seen = [], set()
for x in a or ['*']:
    m = [x] if os.path.exists(x) else sorted(glob.glob(x.replace('[', '[[]')), key=str.lower)
    for p in m:
        if os.path.isfile(p) and p.lower().endswith(EXTS) and p.lower() not in seen:
            seen.add(p.lower())
            files.append(p)
if not files:
    print('nothing to do: no .nsp .nsz .xci .xcz .nup' + (' matching ' + ' '.join(a) if a else ' here'))
total, start, canceled = 0, time.time(), False
for p in files:
    print('\n\033[33m' + p + '\033[0m')
    fail = dupe = False
    try:
        if esc():
            raise Cancel
        if os.path.exists(p + '.tmp'):
            os.remove(p + '.tmp')
        if not p.lower().endswith(('.xci', '.xcz', '.nup')):
            r = nsp2cnmt(k, p)
            if verbose or not (r.startswith('cnmt.xml ok') or 'differs' in r):
                print('  cnmt:', w(r))
            r = nsp2nsp(p)
            print('   nsp:', w(r))
            if r.startswith('canceled'):
                raise Cancel
            fail = not r.startswith(('ok', 'rebuilt'))
        if fail:
            print('  stopped')
        else:
            n, why = newname(db, p)
            t = os.path.join(os.path.dirname(p), n) if n else None
            if not n:
                print('  name:', w('skipped: ' + why))
                fail = True
            elif os.path.basename(p) == n:
                print('  name:', w('ok'))
            elif os.path.exists(t) and t.lower() != p.lower():
                print('  name:', w('duplicate, ' + n + ' exists'))
                dupe = True
            else:
                os.rename(p, t)
                p = t
                print('  name: \033[32m' + n + '\033[0m')
            if comp and p.lower().endswith(('.nsp', '.xci')) and not (fail or dupe):
                r, n = nsz(keys, p)
                print('   nsz:', r)
                total += n
                fail = 'nsz failed' in r
                dupe = 'duplicate' in r
    except (Cancel, KeyboardInterrupt):
        if os.path.exists(p + '.tmp'):
            os.remove(p + '.tmp')
        print('\033[31m  canceled\033[0m')
        canceled = True
        break
    except Exception as e:
        print(' error:', w('%s: %s' % (type(e).__name__, e)))
        print('  stopped')
        fail = True
    if fail or dupe:
        f, lab = ('.BAD', '   bad:') if fail else ('.DUPE', '  dupe:')
        try:
            if os.path.exists(p + '.tmp'):
                os.remove(p + '.tmp')
            d = os.path.join(os.path.dirname(p), f)
            os.makedirs(d, exist_ok=True)
            t = os.path.join(d, os.path.basename(p))
            if os.path.exists(t):
                print('\033[31m%s exists in %s, not moved\033[0m' % (lab, f))
            else:
                os.rename(p, t)
                print('\033[31m%s moved to %s\033[0m' % (lab, f))
        except Exception as e:
            print('\033[31m%s could not move: %s\033[0m' % (lab, e))
if total:
    print('Total saved:', w('%s in %s' % (gb(total), hms(time.time() - start))))
print()
sys.exit(3 if canceled else 0)
