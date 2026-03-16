<!-- Manuelles Testprotokoll fuer die Todo-App. -->

# Testprotokoll (manuell)

1. Registrierung mit gueltigen Daten -> Erfolgsmeldung, Login moeglich.
2. Registrierung mit leerem Feld -> Fehleranzeige.
3. Registrierung mit bereits vergebenem Username -> Fehleranzeige.
4. Registrierung mit bereits vergebener E-Mail -> Fehleranzeige.
5. Login mit falschem Passwort -> Fehleranzeige.
6. Login mit korrekten Daten -> Weiterleitung auf Task-Liste.
7. Task erstellen mit leerem Titel -> Fehleranzeige.
8. Task erstellen mit >50 Zeichen -> Fehleranzeige.
9. Task erstellen korrekt -> Task erscheint in Liste.
10. Task bearbeiten und speichern -> Aenderungen sichtbar.
11. Task loeschen -> Task verschwindet aus Liste.
12. Task umschalten erledigt/offen -> Status aendert sich.
13. Zugriff auf fremde Task per URL -> 404.
14. API ohne Token -> 401.
15. API mit gueltigem Token -> JSON nur eigene Tasks.
