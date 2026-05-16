from flask_sqlalchemy import SQLAlchemy

# Inicijaliziramo bazu ovdje, ali je ne vežemo odmah za app
db = SQLAlchemy()


# --- MODELI (TABLICE U BAZI) ---

class Trener(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ime = db.Column(db.String(50), nullable=False)
    prezime = db.Column(db.String(50), nullable=False)
    certifikat = db.Column(db.String(50))

    grupe = db.relationship('Grupa', backref='trener', lazy=True)


class Grupa(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    naziv = db.Column(db.String(50), nullable=False)

    trener_id = db.Column(db.Integer, db.ForeignKey('trener.id'), nullable=False)

    plivaci = db.relationship('Plivac', backref='grupa', lazy=True)
    termini = db.relationship('Termin', backref='grupa', lazy=True)


class Plivac(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ime = db.Column(db.String(50), nullable=False)
    prezime = db.Column(db.String(50), nullable=False)
    godina_rodenja = db.Column(db.Integer, nullable=False)

    grupa_id = db.Column(db.Integer, db.ForeignKey('grupa.id'), nullable=False)


class Termin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    datum_vrijeme = db.Column(db.String(50), nullable=False)
    fokus_treninga = db.Column(db.String(100))

    grupa_id = db.Column(db.Integer, db.ForeignKey('grupa.id'), nullable=False)