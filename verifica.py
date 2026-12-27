#!/usr/bin/env python3
"""Verifica offline l'archivio V3 PR15 di GitHub Actions senza estrarre file."""
import argparse
import hashlib
import io
import plistlib
import sys
import zipfile

IPA = "LiveContainer+SideStore-V3-PR15.ipa"
FILES = {IPA, "Diagnosi-V2.diff", "SHA256.txt", "SideSign-PR15.diff",
         "V2Checks.swift", "revisioni.txt"}
REFS = """LiveContainer 8db91242de6e8aba139bbb97dcd897dc7ea6294b
SideStore 6c257acf15ef95a47759aaf4ff73819d5305d03a
SideSign 963bb456041407535948aed989185cce8c129073
V3 (+pr15v3) con pannello diagnostico V2 e PR 15 di SideSign
https://github.com/SideStore/SideSign/pull/15"""
HOST = "Payload/LiveContainer.app/"
MODULE = HOST + "Frameworks/SideStoreApp.framework/"


class Errore(Exception):
    pass


def verifica(condizione, errore):
    if not condizione:
        raise Errore(errore)


def controlla_zip(z, esterno=False):
    nomi = z.namelist()
    verifica(len(nomi) == len(set(nomi)), "Nomi duplicati nell'archivio.")
    if esterno:
        verifica(set(nomi) == FILES, "Attesi i sei file di V3 PR15.")
        verifica(all(i.file_size for i in z.infolist()), "File V3 vuoto.")
    verifica(sum(i.file_size for i in z.infolist()) <= 256 * 1024**2,
             "Archivio oltre il limite di verifica di 256 MiB.")
    verifica(z.testzip() is None, "Controllo CRC fallito.")


def controlla(percorso):
    with zipfile.ZipFile(percorso) as z:
        controlla_zip(z, esterno=True)
        verifica(z.read("revisioni.txt").decode().splitlines() == REFS.splitlines(),
                 "Revisioni diverse da quelle previste per V3 PR15.")
        dati = z.read(IPA)
        digest = hashlib.sha256(dati).hexdigest()
        verifica(z.read("SHA256.txt").decode().splitlines() == [digest + "  " + IPA],
                 "SHA256.txt non corrisponde all'IPA.")
    with zipfile.ZipFile(io.BytesIO(dati)) as z:
        controlla_zip(z)
        for base, bundle, versione in (
            (HOST, "com.kdt.livecontainer", "3.8.16"),
            (MODULE, "com.SideStore.SideStore", "0.7.0-20261206.542+pr15v3"),
        ):
            info = plistlib.loads(z.read(base + "Info.plist"))
            verifica(info["CFBundleIdentifier"] == bundle, "Bundle ID inatteso.")
            verifica(info["CFBundleShortVersionString"] == versione, "Versione inattesa.")
        modulo = z.read(MODULE + "SideStore")
        for marker in (b"SSCacheAuditV2", b"X-Apple-I-Client-Bundle-Id", b"X-Apple-Client-App-Name"):
            verifica(marker in modulo, "Marcatore assente nel modulo SideStore.")
    print("OK · V3 PR15 · SHA-256 IPA", digest)
    print("Controllo di coerenza interna. Autenticità e accesso Apple restano da verificare.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivio", help="ZIP originale di GitHub Actions")
    try:
        controlla(parser.parse_args().archivio)
    except Errore as exc:
        sys.exit("Verifica fallita. " + str(exc))
    except Exception:
        sys.exit("Verifica fallita. Archivio o metadati illeggibili o incompleti.")
