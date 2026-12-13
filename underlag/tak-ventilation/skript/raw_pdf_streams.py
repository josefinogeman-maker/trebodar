import sys, re, zlib
data = open(sys.argv[1], 'rb').read()
out = []
for m in re.finditer(rb'stream\r?\n', data):
    s = m.end()
    e = data.find(b'endstream', s)
    if e < 0: e = len(data)
    chunk = data[s:e]
    try:
        d = zlib.decompressobj().decompress(chunk)
    except Exception:
        continue
    # extract text in (..) Tj / TJ
    txt = re.findall(rb'\((.*?)(?<!\\)\)', d)
    if txt:
        out.append(b''.join(txt))
sys.stdout.buffer.write(b'\n'.join(out))
