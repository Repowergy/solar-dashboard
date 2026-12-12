#!/usr/bin/env python3
"""PreToolUse-Hook fuer mcp__Lovable__query_database.

Gibt eine SQL-Abfrage nur dann ohne Rueckfrage frei, wenn sie sicher
nur liest. Alles andere (Schreiben, Loeschen, DDL, Rechte, unbekannte
Funktionen, mehrere Befehle) fuehrt zur normalen Rueckfrage an Nicole.

Grundsatz: im Zweifel nachfragen. Der Hook erlaubt nie etwas, das er
nicht sicher als Leseabfrage erkennt, und er blockiert nichts endgueltig.

Grund: Nicole 12.12.2026 - Lesen ohne Rueckfrage, Schreiben weiter mit Freigabe.
"""
import json
import re
import sys

# Erlaubte Anfangswoerter einer Abfrage.
START_OK = {"select", "with", "table", "values", "show", "explain"}

# Woerter, die auf Schreiben, Rechte oder Sitzungsaenderung hindeuten.
VERBOTEN = {
    "insert", "update", "delete", "merge", "upsert", "truncate", "drop",
    "alter", "create", "grant", "revoke", "comment", "copy", "vacuum",
    "reindex", "cluster", "refresh", "call", "do", "lock", "set", "reset",
    "listen", "notify", "unlisten", "prepare", "execute", "deallocate",
    "discard", "begin", "commit", "rollback", "savepoint", "release",
    "import", "security", "owner", "into", "checkpoint", "load",
}

# Funktionen, die nur lesen. Alles andere vor "(" -> Rueckfrage.
FUNKTIONEN_OK = {
    # Aggregate
    "count", "sum", "avg", "min", "max", "array_agg", "string_agg",
    "jsonb_agg", "json_agg", "jsonb_object_agg", "json_object_agg",
    "bool_and", "bool_or", "every", "percentile_cont", "percentile_disc",
    "mode", "stddev", "stddev_pop", "stddev_samp", "variance", "corr",
    # Fensterfunktionen
    "row_number", "rank", "dense_rank", "lag", "lead", "first_value",
    "last_value", "nth_value", "ntile", "percent_rank", "cume_dist",
    # Text
    "coalesce", "nullif", "greatest", "least", "lower", "upper", "initcap",
    "length", "char_length", "octet_length", "substr", "substring", "left",
    "right", "trim", "ltrim", "rtrim", "btrim", "replace", "split_part",
    "concat", "concat_ws", "format", "position", "strpos", "regexp_replace",
    "regexp_match", "regexp_matches", "regexp_split_to_array",
    "regexp_split_to_table", "regexp_like", "reverse", "md5", "lpad", "rpad",
    "repeat", "translate", "starts_with", "unaccent", "similarity",
    "quote_ident", "quote_literal", "quote_nullable", "encode", "decode",
    # Zahlen
    "round", "trunc", "ceil", "ceiling", "floor", "abs", "sign", "mod",
    "power", "sqrt", "exp", "ln", "log", "width_bucket", "random",
    # Datum
    "now", "date_trunc", "date_part", "extract", "age", "make_interval",
    "make_date", "make_timestamp", "make_timestamptz", "justify_interval",
    "justify_days", "justify_hours", "to_char", "to_date", "to_timestamp",
    "to_number", "timezone", "clock_timestamp", "statement_timestamp",
    "date_bin", "isfinite",
    # JSON
    "jsonb_build_object", "json_build_object", "jsonb_build_array",
    "json_build_array", "jsonb_array_length", "json_array_length",
    "jsonb_array_elements", "jsonb_array_elements_text",
    "json_array_elements", "json_array_elements_text", "jsonb_each",
    "jsonb_each_text", "json_each", "json_each_text", "jsonb_object_keys",
    "json_object_keys", "jsonb_typeof", "json_typeof", "jsonb_extract_path",
    "jsonb_extract_path_text", "json_extract_path", "json_extract_path_text",
    "jsonb_path_query", "jsonb_path_query_first", "jsonb_path_exists",
    "jsonb_strip_nulls", "to_jsonb", "to_json", "row_to_json",
    "jsonb_pretty", "array_to_json", "jsonb_set", "jsonb_insert",
    # Arrays
    "array_length", "cardinality", "unnest", "array_to_string",
    "string_to_array", "array_position", "array_positions", "array_remove",
    "array_append", "array_prepend", "array_cat", "array_upper",
    "array_lower", "generate_series", "generate_subscripts",
    # Typen / Sonstiges
    "cast", "pg_typeof", "format_type", "to_regclass", "to_regproc",
    "to_regtype", "current_setting", "version", "hashtext", "gen_random_uuid",
    # Katalog / Groessen / Statistik (nur lesend)
    "pg_size_pretty", "pg_total_relation_size", "pg_relation_size",
    "pg_table_size", "pg_indexes_size", "pg_database_size",
    "pg_column_size", "pg_get_functiondef", "pg_get_viewdef",
    "pg_get_indexdef", "pg_get_constraintdef", "pg_get_triggerdef",
    "pg_get_expr", "pg_get_userbyid", "pg_get_function_arguments",
    "pg_get_function_result", "pg_get_function_identity_arguments",
    "pg_get_ruledef", "pg_get_serial_sequence", "obj_description",
    "col_description", "shobj_description", "has_table_privilege",
    "has_column_privilege", "has_function_privilege",
    "has_schema_privilege", "pg_has_role", "pg_backend_pid",
    "pg_blocking_pids", "pg_postmaster_start_time", "pg_is_in_recovery",
    "pg_stat_get_live_tuples", "pg_stat_get_dead_tuples",
    "pg_relation_filepath", "pg_get_keywords",
    # Typnamen mit Klammer, z. B. numeric(10,2)
    "numeric", "decimal", "varchar", "char", "character", "interval",
    "timestamp", "timestamptz", "time", "timetz", "bit", "varbit", "float",
}

# SQL-Schluesselwoerter, auf die eine Klammer folgen darf.
KLAMMER_WOERTER = {
    "in", "exists", "any", "all", "some", "values", "over", "filter",
    "within", "as", "from", "join", "on", "using", "lateral", "and", "or",
    "not", "select", "where", "then", "else", "when", "case", "row",
    "array", "by", "having", "distinct", "union", "intersect", "except",
    "between", "like", "ilike", "similar", "is", "partition", "rows",
    "range", "groups", "explain", "with", "recursive", "limit", "offset",
    "end", "nulls", "asc", "desc", "materialized", "grouping", "sets",
    "rollup", "cube", "tablesample", "ordinality", "escape", "returning",
    "of", "to", "at", "zone", "both", "leading", "trailing", "for",
}


def bereinigen(sql):
    """Kommentare entfernen, Texte und Namen in Anfuehrungszeichen neutralisieren."""
    out = []
    i, n = 0, len(sql)
    while i < n:
        c = sql[i]
        if sql.startswith("--", i):
            j = sql.find("\n", i)
            i = n if j < 0 else j
            out.append(" ")
        elif sql.startswith("/*", i):
            tiefe, i = 1, i + 2
            while i < n and tiefe:
                if sql.startswith("/*", i):
                    tiefe, i = tiefe + 1, i + 2
                elif sql.startswith("*/", i):
                    tiefe, i = tiefe - 1, i + 2
                else:
                    i += 1
            if tiefe:
                return None  # offener Kommentar -> unsicher
            out.append(" ")
        elif c == "'":
            # Backslash gilt nur in E'...' als Escape (standard_conforming_strings).
            escape = (i > 0 and sql[i - 1] in "eE"
                      and (i < 2 or not (sql[i - 2].isalnum() or sql[i - 2] == "_")))
            i += 1
            while True:
                if i >= n:
                    return None  # offener Text -> unsicher
                if escape and sql[i] == "\\" and i + 1 < n:
                    i += 2
                    continue
                if sql[i] == "'":
                    if i + 1 < n and sql[i + 1] == "'":
                        i += 2
                        continue
                    i += 1
                    break
                i += 1
            out.append(" '' ")
        elif c == '"':
            j = sql.find('"', i + 1)
            while j >= 0 and j + 1 < n and sql[j + 1] == '"':
                j = sql.find('"', j + 2)
            if j < 0:
                return None
            # Name in Anfuehrungszeichen: neutraler Platzhalter, der vor "("
            # als unbekannte Funktion gilt.
            out.append(" zitierter_name ")
            i = j + 1
        elif c == "$":
            m = re.match(r"\$([A-Za-z_][A-Za-z0-9_]*)?\$", sql[i:])
            if m:
                tag = m.group(0)
                j = sql.find(tag, i + len(tag))
                if j < 0:
                    return None
                out.append(" '' ")
                i = j + len(tag)
            else:
                out.append(c)
                i += 1
        else:
            out.append(c)
            i += 1
    return "".join(out).lower()


def pruefen(sql):
    """Gibt (True, Grund) bei reiner Leseabfrage zurueck, sonst (False, Grund)."""
    if not isinstance(sql, str) or not sql.strip():
        return False, "keine SQL-Abfrage erkannt"
    text = bereinigen(sql)
    if text is None:
        return False, "Kommentar oder Text nicht sauber abgeschlossen"

    teile = [t for t in text.split(";") if t.strip()]
    if len(teile) != 1:
        return False, "mehrere Befehle in einer Abfrage"
    text = teile[0]

    woerter = re.findall(r"[a-z_][a-z0-9_$]*", text)
    if not woerter:
        return False, "keine SQL-Abfrage erkannt"
    if woerter[0] not in START_OK:
        return False, "beginnt nicht mit SELECT/WITH/EXPLAIN/SHOW"

    treffer = sorted(set(woerter) & VERBOTEN)
    if treffer:
        return False, "enthaelt " + ", ".join(w.upper() for w in treffer)

    for m in re.finditer(r"([a-z_][a-z0-9_$]*(?:\s*\.\s*[a-z_][a-z0-9_$]*)*)\s*\(", text):
        name = re.sub(r"\s+", "", m.group(1)).split(".")[-1]
        if name in KLAMMER_WOERTER or name in FUNKTIONEN_OK:
            continue
        return False, "ruft Funktion %s() auf, die nicht als nur-lesend bekannt ist" % name

    return True, "reine Leseabfrage"


def main():
    try:
        daten = json.load(sys.stdin)
        sql = (daten.get("tool_input") or {}).get("sql")
        ok, grund = pruefen(sql)
    except Exception as fehler:  # im Zweifel nachfragen
        ok, grund = False, "Hook-Pruefung fehlgeschlagen: %s" % type(fehler).__name__

    if ok:
        entscheidung = "allow"
        text = "Automatisch erlaubt: %s." % grund
    else:
        entscheidung = "ask"
        text = "Rueckfrage noetig: %s." % grund

    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": entscheidung,
            "permissionDecisionReason": text,
        }
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
