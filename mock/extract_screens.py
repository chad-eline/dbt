"""Write the data each mock screen shows.

Usage: python mock/extract_screens.py <data_dir> <screens_dir>

Every <screens_dir>/<name>.sql is run against the local build and written to
<data_dir>/screens/<name>.data.js as `window.EXTRACT = {...}`. A script file is used instead of
JSON because a page opened from disk may load scripts but may not fetch files.
"""
import datetime
import json
import pathlib
import re
import sys

import duckdb


def main(data_dir: str, screens_dir: str) -> int:
    data = pathlib.Path(data_dir)
    out = data / "screens"
    out.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(data / "dev.duckdb"), read_only=True)
    con.execute(f"attach '{data / 'raw.duckdb'}' as raw (read_only)")
    failed = 0
    for query in sorted(pathlib.Path(screens_dir).glob("*.sql")):
        sql = query.read_text(encoding="utf-8")
        source = re.search(r"^-- source: (\S+)", sql, re.M)
        target = out / f"{query.stem}.data.js"
        try:
            cursor = con.execute(sql)
            columns = [d[0] for d in cursor.description]
            rows = [[v.isoformat() if hasattr(v, "isoformat") else v for v in row]
                    for row in cursor.fetchall()]
        except duckdb.Error as error:
            target.unlink(missing_ok=True)
            print(f"extract failed: {query.name}: {error}")
            failed += 1
            continue
        extract = {
            "source": source.group(1) if source else query.stem,
            "extracted_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes"),
            "row_count": len(rows),
            "columns": columns,
            "rows": rows,
        }
        target.write_text("window.EXTRACT = " + json.dumps(extract) + ";\n", encoding="utf-8")
        print(f"extract: {query.stem}: {len(rows)} rows -> {target}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
