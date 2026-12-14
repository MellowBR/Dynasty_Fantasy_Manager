"""
tools/production_collect.py — C3 fatia 1 (MAN-C3-F2A): linha de comando da coleta da
produção semanal. ALTERNATIVA ao passo do sync (D3/D4) — recuperação e conferência.

  --status            Só leitura do banco: o mesmo JSON do GET /api/admin/production_status.
  (sem --status)      Uma coleta da temporada CORRENTE (`current_season` do banco), com
                      `--max-weeks N` semanas novas (padrão 3, como o sync).

Guardas (molde do `tools/regua_sync_ensaio.py`): --db obrigatório e ABSOLUTO, 1ª linha
= caminho aberto, engine conferido por PRAGMA database_list, não importa app.py
(create_app roda no import). As tabelas nascem no boot do app: se faltarem, recusa.
Rede: só GET no Sleeper. Nunca coleta outra temporada que não a corrente.

Uso (Render Shell):
    python tools/production_collect.py --status --db /data/dynasty.db
    python tools/production_collect.py --db /data/dynasty.db --max-weeks 3
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

TABLES = ("scoring_rules", "player_week_production", "production_week_status",
          "production_collect_log")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Coleta da produção semanal (C3 fatia 1)")
    ap.add_argument("--db", required=True, help="caminho ABSOLUTO do banco")
    ap.add_argument("--status", action="store_true", help="só leitura do estado")
    ap.add_argument("--max-weeks", type=int, default=3)
    args = ap.parse_args(argv)

    db_path = Path(args.db)
    if not db_path.is_absolute():
        print(f"⛔ --db precisa ser absoluto: {args.db}. Nada executado.")
        return 2
    db_path = db_path.resolve()
    if not db_path.is_file():
        print(f"⛔ banco não encontrado: {db_path}. Nada executado.")
        return 2
    print(f"banco: {db_path}")

    from flask import Flask
    from sqlalchemy import inspect, text
    from models import db
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + db_path.as_posix()
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    with app.app_context():
        rows = db.session.execute(text("PRAGMA database_list")).fetchall()
        opened = Path(next(r for r in rows if r[1] == "main")[2]).resolve()
        if opened != db_path:
            print(f"⛔ o engine abriu {opened}, não {db_path}. Abortado.")
            return 2
        missing = [t for t in TABLES if t not in inspect(db.engine).get_table_names()]
        if missing:
            print(f"⛔ tabelas ausentes {missing}: suba o app uma vez (o boot as cria). "
                  f"Nada executado.")
            return 2
        import production_collect
        if args.status:
            out = production_collect.status()
        else:
            out = production_collect.collect(origin="cli", max_new=max(1, args.max_weeks))
        print(json.dumps(out, ensure_ascii=False, indent=2))
        db.session.remove()
        db.engine.dispose()
    return 0 if args.status or not out.get("errors") else 1


if __name__ == "__main__":
    sys.exit(main())
