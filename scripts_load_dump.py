"""Load a mysqldump (INSERT-only data) into the local SQLite DB. Usage: python scripts_load_dump.py dump.sql"""
import re, sqlite3, sys
SKIP = {"auth_permission", "django_content_type", "django_migrations", "django_admin_log", "django_session", "django_site"}
sql = open(sys.argv[1], encoding="utf-8", errors="replace").read()
con = sqlite3.connect("db.sqlite3"); con.execute("PRAGMA foreign_keys=OFF")
ESC = {"n": "\n", "r": "\r", "t": "\t", "0": "\0", "Z": "\x1a", "b": "\b"}

def parse_values(s, i):
    rows = []
    n = len(s)
    while i < n:
        while s[i] in " \n\r,": i += 1
        if s[i] == ";": break
        assert s[i] == "(", s[i:i+30]
        i += 1; row = []
        while True:
            while s[i] in " ": i += 1
            c = s[i]
            if c == "'":
                i += 1; buf = []
                while True:
                    c = s[i]
                    if c == "\\":
                        buf.append(ESC.get(s[i+1], s[i+1])); i += 2
                    elif c == "'":
                        if s[i+1] == "'": buf.append("'"); i += 2
                        else: i += 1; break
                    else: buf.append(c); i += 1
                row.append("".join(buf))
            else:
                m = re.compile(r"[^,)]+").match(s, i); tok = m.group(0).strip(); i = m.end()
                row.append(None if tok == "NULL" else (float(tok) if re.fullmatch(r"-?\d+\.\d+(e[-+]?\d+)?", tok, re.I) else int(tok)))
            while s[i] == " ": i += 1
            if s[i] == ",": i += 1; continue
            if s[i] == ")": i += 1; break
        rows.append(row)
    return rows

tot = 0
for m in re.finditer(r"INSERT INTO `(\w+)` \(([^)]*)\) VALUES ", sql):
    t = m.group(1)
    if t in SKIP: continue
    cols = [c.strip("` ") for c in m.group(2).split(",")]
    have = {r[1] for r in con.execute(f"PRAGMA table_info({t})")}
    if not have: print("missing table", t); continue
    keep = [k for k, c in enumerate(cols) if c in have]
    rows = parse_values(sql, m.end())
    q = f"INSERT OR REPLACE INTO {t} ({','.join(chr(34)+cols[k]+chr(34) for k in keep)}) VALUES ({','.join('?'*len(keep))})"
    for r in rows: con.execute(q, [r[k] for k in keep])
    print(t, len(rows)); tot += len(rows)
con.commit(); print("total", tot)
