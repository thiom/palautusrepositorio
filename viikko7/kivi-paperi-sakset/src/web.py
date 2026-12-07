import os
import secrets

from flask import Flask, redirect, render_template, request, session

from luo_peli import luo_peli
from tuomari import EKA, JOHTO_VAHINTAAN, TASAPELI, VOITTOJA_VAHINTAAN

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

KAKSINPELI = "a"
SIIRROT = {"k": "kivi", "p": "paperi", "s": "sakset"}

# tekoälyjen muisti ei mahdu sessioon, joten pelit ovat palvelimen muistissa
pelit = {}


def nykyinen_peli():
    return pelit.get(session.get("peli"))


def saanto():
    return (
        f"voittaja tarvitsee vähintään {VOITTOJA_VAHINTAAN} voittoa"
        f" ja {JOHTO_VAHINTAAN} voiton johdon"
    )


def pelin_voittaja(kaksinpeli, tuomari):
    voittaja = tuomari.voittaja()

    if voittaja is None:
        return None
    if voittaja == EKA:
        return "pelaaja 1 voitti pelin" if kaksinpeli else "voitit pelin"
    return "pelaaja 2 voitti pelin" if kaksinpeli else "tietokone voitti pelin"


def loppusivu(peli):
    return render_template(
        "loppu.html",
        tuomari=peli.tuomari,
        voittaja=pelin_voittaja(session.get("kaksinpeli"), peli.tuomari),
        edellinen=session.get("edellinen"),
    )


def kierroksen_kuvaus(kaksinpeli, ekan_siirto, tokan_siirto, tulos):
    eka, toka = ("pelaaja 1", "pelaaja 2") if kaksinpeli else ("sinä", "tietokone")

    if tulos == TASAPELI:
        voittaja = "tasapeli"
    elif tulos == EKA:
        voittaja = "pelaaja 1 voitti" if kaksinpeli else "voitit"
    else:
        voittaja = "pelaaja 2 voitti" if kaksinpeli else "tietokone voitti"

    return f"{eka}: {SIIRROT[ekan_siirto]} · {toka}: {SIIRROT[tokan_siirto]} · {voittaja}"


@app.get("/")
def alku():
    return render_template("alku.html", saanto=saanto())


@app.post("/uusi")
def uusi():
    tyyppi = request.form.get("tyyppi", "")
    peli = luo_peli(tyyppi)

    if peli is None:
        return redirect("/")

    pelit.pop(session.get("peli"), None)
    tunnus = secrets.token_hex(8)
    pelit[tunnus] = peli
    session.clear()
    session.update(peli=tunnus, kaksinpeli=tyyppi == KAKSINPELI)

    return redirect("/peli")


@app.get("/peli")
def peli_sivu():
    peli = nykyinen_peli()

    if peli is None:
        return redirect("/")

    if peli.tuomari.peli_paattynyt():
        return loppusivu(peli)

    if not session["kaksinpeli"]:
        otsikko = "sinun siirtosi"
    elif "ekan_siirto" in session:
        otsikko = "pelaaja 2"
    else:
        otsikko = "pelaaja 1"

    return render_template(
        "peli.html",
        otsikko=otsikko,
        saanto=saanto(),
        siirrot=SIIRROT,
        tuomari=peli.tuomari,
        edellinen=session.get("edellinen"),
    )


@app.post("/siirto")
def siirto():
    peli = nykyinen_peli()

    if peli is None:
        return redirect("/")

    siirto = request.form.get("siirto", "")

    if session["kaksinpeli"] and "ekan_siirto" not in session:
        if siirto in SIIRROT:
            session["ekan_siirto"] = siirto
        return redirect("/peli")

    if session["kaksinpeli"]:
        ekan_siirto = session.pop("ekan_siirto")
        kierros = peli.pelaa_kierros(ekan_siirto, siirto)
    else:
        ekan_siirto = siirto
        kierros = peli.pelaa_kierros(ekan_siirto)

    if kierros is not None:
        tokan_siirto, tulos = kierros
        session["edellinen"] = kierroksen_kuvaus(
            session["kaksinpeli"], ekan_siirto, tokan_siirto, tulos
        )

    return redirect("/peli")


@app.post("/lopeta")
def lopeta():
    peli = pelit.pop(session.get("peli"), None)

    if peli is None:
        return redirect("/")

    sivu = loppusivu(peli)
    session.clear()

    return sivu


if __name__ == "__main__":
    # portti 5000 on Macissa varattu
    app.run(port=int(os.environ.get("PORT", 5001)))
