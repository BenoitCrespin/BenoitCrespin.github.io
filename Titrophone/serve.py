#!/usr/bin/env python3
"""Serveur local HTTPS pour tester le jeu dans un navigateur ou dans un casque (Quest 3).

Le casque exige une adresse HTTPS pour passer en mode VR : un certificat
auto-signé est créé au premier lancement (avec openssl).

Usage : python3 serve.py [port]   (port par défaut : 8443)
"""
import http.server
import os
import socket
import ssl
import subprocess
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8443
DOSSIER = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(DOSSIER, "cert.pem")
CLE = os.path.join(DOSSIER, "key.pem")


def ip_locale():
    """Adresse IP de la machine sur le réseau local (aucun paquet n'est envoyé)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


def creer_certificat():
    if os.path.exists(CERT) and os.path.exists(CLE):
        return
    print("Création d'un certificat auto-signé...")
    subprocess.run(
        ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
         "-keyout", CLE, "-out", CERT, "-days", "365", "-subj", "/CN=localhost"],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )


def main():
    creer_certificat()
    os.chdir(DOSSIER)
    serveur = http.server.ThreadingHTTPServer(("0.0.0.0", PORT), http.server.SimpleHTTPRequestHandler)
    contexte = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    contexte.load_cert_chain(CERT, CLE)
    serveur.socket = contexte.wrap_socket(serveur.socket, server_side=True)

    print()
    print("  Sur cet ordinateur : https://localhost:%d/" % PORT)
    print("  Dans le casque     : https://%s:%d/" % (ip_locale(), PORT))
    print()
    print("  (Ctrl+C pour arrêter)")
    try:
        serveur.serve_forever()
    except KeyboardInterrupt:
        print("\nServeur arrêté.")


if __name__ == "__main__":
    main()
