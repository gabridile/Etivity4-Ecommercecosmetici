from sqlalchemy import create_engine, text

ENGINE_URL = "mysql+pymysql://etivity:Gabriele@localhost:3306/Ecommercecosmetici?charset=utf8mb4"
engine = create_engine(ENGINE_URL, future=True)

with engine.begin() as conn:
    row = conn.execute(text("select database() as db, now() as ts")).mappings().first()
    print("== connessione ok ==", row["db"], row["ts"])

    print("\n== top venduti ==")
    for r in conn.execute(text("""
        select a.nome, sum(ct.quantita) as pezzi
        from contiene ct
        join articolo a on a.idarticolo = ct.idarticolo
        group by a.idarticolo, a.nome
        order by pezzi desc
        limit 5
    """)):
        print(r)

    print("\n== media stelle per articolo ==")
    for r in conn.execute(text("""
        select a.nome, round(avg(r.valutazione),2) as media, count(*) as n_rec
        from recensione r
        join articolo a on a.idarticolo = r.idarticolo
        group by a.nome
        order by media desc, n_rec desc
    """)):
        print(r)