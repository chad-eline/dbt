"""Rebuild the raw DuckDB file for the mock build from the committed tutorial CSVs.

Usage: python mock/load_raw.py <raw.duckdb> <csv_dir>

The file is rebuilt from scratch on every run so a build never depends on what an earlier
run left behind. The load timestamps are a fixed constant for the same reason: the mock
build does not evaluate source freshness.
"""
import hashlib
import pathlib
import sys

import duckdb

LOADED_AT = "2018-04-10 00:00:00"


def main(db_path: str, csv_dir: str) -> int:
    csvs = pathlib.Path(csv_dir)
    pinned = dict(
        reversed(line.split(maxsplit=1))
        for line in (csvs / "SHA256SUMS").read_text().splitlines()
        if line.strip()
    )
    for name, want in pinned.items():
        got = hashlib.sha256((csvs / name).read_bytes()).hexdigest()
        if got != want:
            print(f"raw data changed: {name} sha256 {got} does not match the pinned {want}")
            return 1

    db = pathlib.Path(db_path)
    db.unlink(missing_ok=True)
    con = duckdb.connect(str(db))
    con.execute("create schema jaffle_shop; create schema stripe;")
    con.execute(
        f"""create table jaffle_shop.customers as
            select id::integer as id, first_name::varchar as first_name, last_name::varchar as last_name
            from read_csv('{csvs}/jaffle_shop_customers.csv', header = true)"""
    )
    con.execute(
        f"""create table jaffle_shop.orders as
            select id::integer as id, user_id::integer as user_id, order_date::date as order_date,
                   status::varchar as status, timestamp '{LOADED_AT}' as _etl_loaded_at
            from read_csv('{csvs}/jaffle_shop_orders.csv', header = true)"""
    )
    con.execute(
        f"""create table stripe.payment as
            select id::integer as id, orderid::integer as orderid, paymentmethod::varchar as paymentmethod,
                   status::varchar as status, amount::integer as amount, created::date as created,
                   timestamp '{LOADED_AT}' as _batched_at
            from read_csv('{csvs}/stripe_payments.csv', header = true)"""
    )
    for table in ("jaffle_shop.customers", "jaffle_shop.orders", "stripe.payment"):
        print(f"raw.{table}: {con.execute(f'select count(*) from {table}').fetchone()[0]} rows")
    con.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
