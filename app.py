from flask import Flask, request, jsonify
from flask_migrate import Migrate
from flask_cors import CORS
# Ovdje uvozimo našu bazu i tablice iz models.py!
from models import db, Trener, Grupa, Plivac, Termin

app = Flask(__name__)
CORS(app)

# Konfiguracija baze
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/plivacki_klub'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Spajanje baze iz models.py s našom aplikacijom
db.init_app(app)
migrate = Migrate(app, db)


# ==========================================
# CRUD RUTE ZA TABLICU: TRENER
# ==========================================

@app.route('/api/treneri', methods=['GET'])
def get_treneri():
    treneri = Trener.query.all()
    rezultat = []
    for t in treneri:
        rezultat.append({
            'id': t.id,
            'ime': t.ime,
            'prezime': t.prezime,
            'certifikat': t.certifikat
        })
    return jsonify(rezultat)


@app.route('/api/treneri', methods=['POST'])
def add_trener():
    podaci = request.get_json()
    novi_trener = Trener(
        ime=podaci['ime'],
        prezime=podaci['prezime'],
        certifikat=podaci.get('certifikat', '')
    )
    db.session.add(novi_trener)
    db.session.commit()
    return jsonify({'poruka': 'Trener uspješno dodan!'}), 201


@app.route('/api/treneri/<int:id>', methods=['PUT'])
def update_trener(id):
    trener = Trener.query.get_or_404(id)
    podaci = request.get_json()

    trener.ime = podaci['ime']
    trener.prezime = podaci['prezime']
    trener.certifikat = podaci.get('certifikat', trener.certifikat)

    db.session.commit()
    return jsonify({'poruka': 'Podaci o treneru su ažurirani!'})


@app.route('/api/treneri/<int:id>', methods=['DELETE'])
def delete_trener(id):
    trener = Trener.query.get_or_404(id)
    db.session.delete(trener)
    db.session.commit()
    return jsonify({'poruka': 'Trener uspješno obrisan!'})


# ==========================================
# CRUD RUTE ZA TABLICU: GRUPA
# ==========================================

@app.route('/api/grupe', methods=['GET'])
def get_grupe():
    grupe = Grupa.query.all()
    rezultat = []
    for g in grupe:
        rezultat.append({
            'id': g.id,
            'naziv': g.naziv,
            'trener_id': g.trener_id
        })
    return jsonify(rezultat)


@app.route('/api/grupe', methods=['POST'])
def add_grupa():
    podaci = request.get_json()
    nova_grupa = Grupa(
        naziv=podaci['naziv'],
        trener_id=podaci['trener_id']  # Ovdje spremamo ID trenera koji vodi grupu
    )
    db.session.add(nova_grupa)
    db.session.commit()
    return jsonify({'poruka': 'Grupa uspješno dodana!'}), 201


@app.route('/api/grupe/<int:id>', methods=['PUT'])
def update_grupa(id):
    grupa = Grupa.query.get_or_404(id)
    podaci = request.get_json()

    grupa.naziv = podaci['naziv']
    grupa.trener_id = podaci['trener_id']

    db.session.commit()
    return jsonify({'poruka': 'Podaci o grupi su ažurirani!'})


@app.route('/api/grupe/<int:id>', methods=['DELETE'])
def delete_grupa(id):
    grupa = Grupa.query.get_or_404(id)
    db.session.delete(grupa)
    db.session.commit()
    return jsonify({'poruka': 'Grupa uspješno obrisana!'})


# ==========================================
# CRUD RUTE ZA TABLICU: PLIVAC
# ==========================================

@app.route('/api/plivaci', methods=['GET'])
def get_plivaci():
    plivaci = Plivac.query.all()
    rezultat = []
    for p in plivaci:
        rezultat.append({
            'id': p.id,
            'ime': p.ime,
            'prezime': p.prezime,
            'godina_rodenja': p.godina_rodenja,  # <-- Dodano
            'grupa_id': p.grupa_id
        })
    return jsonify(rezultat)


@app.route('/api/plivaci', methods=['POST'])
def add_plivac():
    podaci = request.get_json()
    novi_plivac = Plivac(
        ime=podaci['ime'],
        prezime=podaci['prezime'],
        godina_rodenja=podaci['godina_rodenja'],  # <-- Dodano
        grupa_id=podaci['grupa_id']
    )
    db.session.add(novi_plivac)
    db.session.commit()
    return jsonify({'poruka': 'Plivač uspješno dodan!'}), 201


@app.route('/api/plivaci/<int:id>', methods=['PUT'])
def update_plivac(id):
    plivac = Plivac.query.get_or_404(id)
    podaci = request.get_json()

    plivac.ime = podaci['ime']
    plivac.prezime = podaci['prezime']
    plivac.godina_rodenja = podaci['godina_rodenja']  # <-- Dodano
    plivac.grupa_id = podaci['grupa_id']

    db.session.commit()
    return jsonify({'poruka': 'Podaci o plivaču ažurirani!'})


@app.route('/api/plivaci/<int:id>', methods=['DELETE'])
def delete_plivac(id):
    plivac = Plivac.query.get_or_404(id)
    db.session.delete(plivac)
    db.session.commit()
    return jsonify({'poruka': 'Plivač obrisan!'})


# ==========================================
# CRUD RUTE ZA TABLICU: TERMIN
# ==========================================

@app.route('/api/termini', methods=['GET'])
def get_termini():
    termini = Termin.query.all()
    rezultat = []
    for t in termini:
        rezultat.append({
            'id': t.id,
            'datum_vrijeme': t.datum_vrijeme,  # <-- Ispravljeno
            'fokus_treninga': t.fokus_treninga,  # <-- Ispravljeno
            'grupa_id': t.grupa_id
        })
    return jsonify(rezultat)


@app.route('/api/termini', methods=['POST'])
def add_termin():
    podaci = request.get_json()
    novi_termin = Termin(
        datum_vrijeme=podaci['datum_vrijeme'],
        fokus_treninga=podaci.get('fokus_treninga', ''),  # Koristimo get() u slučaju da ostane prazno
        grupa_id=podaci['grupa_id']
    )
    db.session.add(novi_termin)
    db.session.commit()
    return jsonify({'poruka': 'Termin uspješno dodan!'}), 201


@app.route('/api/termini/<int:id>', methods=['PUT'])
def update_termin(id):
    termin = Termin.query.get_or_404(id)
    podaci = request.get_json()

    termin.datum_vrijeme = podaci['datum_vrijeme']
    termin.fokus_treninga = podaci.get('fokus_treninga', '')
    termin.grupa_id = podaci['grupa_id']

    db.session.commit()
    return jsonify({'poruka': 'Podaci o terminu ažurirani!'})


@app.route('/api/termini/<int:id>', methods=['DELETE'])
def delete_termin(id):
    termin = Termin.query.get_or_404(id)
    db.session.delete(termin)
    db.session.commit()
    return jsonify({'poruka': 'Termin obrisan!'})


if __name__ == '__main__':
    app.run(debug=True)