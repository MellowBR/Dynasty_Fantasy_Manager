"""
tools/cap_estimate.py — C3 fatia 2 (MAN-C3-F2B): linha de comando do estimador de cap
hit. ALTERNATIVA ao passo ao fim da coleta no sync (D4).

  --latest            Só leitura: o mesmo JSON do GET /api/admin/cap_estimate (sem as
                      linhas por contrato; use --payload para incluí-las).
  (sem --latest)      Calcula e grava se os insumos forem novos (mesmo id = nada gravado).

Guardas (molde do `tools/production_collect.py`): --db obrigatório e ABSOLUTO, 1ª linha
= caminho aberto, engine conferido por PRAGMA database_list, não importa app.py; recusa
se a tabela não existir (nasce no boot do app). Sem rede: o pool vem do cache em disco.

Uso (Render Shell):
    python tools/cap_estimate.py --latest --db /data/dynasty.db
    python tools/cap_estimate.py --db /data/dynasty.db
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Estimador de cap hit (C3 fatia 2)")
    ap.add_argument("--db", required=True, help="caminho ABSOLUTO do banco")
    ap.add_argument("--latest", action="store_true", help="só leitura da última execução")
    ap.add_argument("--payload", action="store_true", help="incluir as linhas por contrato")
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
        if "cap_estimate_runs" not in inspect(db.engine).get_table_names():
            print("⛔ tabela cap_estimate_runs ausente: suba o app uma vez (o boot a cria). "
                  "Nada executado.")
            return 2
        import cap_estimate
        if args.latest:
            out = cap_estimate.latest(include_payload=args.payload)
        else:
            out = cap_estimate.run_estimate()
        print(json.dumps(out, ensure_ascii=False, indent=2))
        db.session.remove()
        db.engine.dispose()
    return 0


if __name__ == "__main__":
    sys.exit(main())
