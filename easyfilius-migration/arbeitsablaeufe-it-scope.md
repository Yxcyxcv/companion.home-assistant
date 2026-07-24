# Easyfilius 4.3.201 → Easyfilius 5: Arbeitsabläufe & Systemlandschaft

Ziel dieses Dokuments: Alle Arbeitsschritte und Arbeitsabläufe rund um den Umstieg
auf Easyfilius 5 geordnet erfassen, inkl. der beteiligten Systeme (u. a. IT-Scope),
um darauf aufbauend spätere Automatisierungen zu planen.

Stand: 2026-07-24

---

## 1. Übersicht: Arbeitsablauf → System

| # | Arbeitsablauf | System / Tool | Bemerkung |
|---|---------------|---------------|-----------|
| 1 | Freischaltungen | easyfilius | Lizenz-/Modulfreischaltungen |
| 2 | Angebotserstellung | easyfilius | |
| 3 | Auftragserstellung | easyfilius | |
| 4 | Rechnungserstellung | easyfilius | |
| 5 | Einkauf | IT-Scope (alternativ Distributoren-Portale) | Preis-/Verfügbarkeitsabfrage, Bestellung |
| 6 | E-Mail-Bearbeitung | Outlook | |
| 7 | Termine einstellen | Outlook | Kalender |
| 8 | Telefonie | Contact (Enreach) | |
| 9 | Chat / interne Kommunikation | Microsoft Teams | |
| 10 | Aufstellungen für Geschäftskunden | Excel | z. B. Geräte-/Vertragsübersichten |
| 11 | Kundenkommunikation | SuperChat | Messenger-Kanäle gebündelt |

---

## 2. Gruppierung nach Prozessbereichen

### 2.1 Vertrieb & Abrechnung (Kernprozess in easyfilius)
Kette: **Angebot → Auftrag → Rechnung** (+ Freischaltungen)

1. **Freischaltungen** – easyfilius
2. **Angebotserstellung** – easyfilius
3. **Auftragserstellung** – easyfilius (idealerweise aus Angebot übernommen)
4. **Rechnungserstellung** – easyfilius (idealerweise aus Auftrag übernommen)

### 2.2 Einkauf / Beschaffung
- **ITscope** als primäres Portal (Preisvergleich, Verfügbarkeit, Bestellung)
- Fallback: direkte **Distributoren-Portale**
- Schnittstelle zum Vertriebsprozess: Angebotskalkulation braucht aktuelle EK-Preise

#### ITscope-Module (Stand unseres Portals, itscope.com)

| Bereich | Modul | Relevanz für unsere Abläufe |
|---------|-------|------------------------------|
| Allgemein | Dashboard, Produkte, Produktkategorien, Produktvergleich | Produktsuche (> 7 Mio. Produkte), Vergleich vor Angebotserstellung |
| Allgemein | Sammlungen | Produktlisten für wiederkehrende Angebote/Warenkörbe |
| Allgemein | Partnernetzwerk, Mein Adressbuch | Lieferanten finden und verwalten |
| **Einkauf** | Einkaufsboard | Zentrale Übersicht laufender Beschaffungen |
| **Einkauf** | Bestellungen | Bestellabwicklung bei Distributoren |
| **Verkauf** | Angebote, Verkaufsboard, Aufträge | ⚠️ Überschneidung mit easyfilius (dort führen wir Angebot/Auftrag/Rechnung) – Abgrenzung definieren |
| **Verkauf** | Preiskalkulation | EK→VK-Kalkulation; Kandidat für Übernahme nach easyfilius 5 |
| **Verkauf** | Portale | Kundensichtbare Produktportale |
| Katalog | Produkt-Designer | Eigene Produktdatenpflege |

#### Prozess: Produktrecherche & Preisvergleich in ITscope (Ist-Ablauf)

So läuft die Einkaufsrecherche heute ab (Beispiel: VoIP-Telefon Yealink SIP-T85W):

1. **Suche** über die globale Suchleiste (Produkte, Personen, Bestellungen);
   letzte Suchen werden vorgeschlagen. Suche nach Artikelbezeichnung,
   Hersteller-Artikelnummer oder EAN.
2. **Trefferliste filtern**: Reiter Produkte/Sammlungen/Bestellungen/Aufträge;
   Filter nach Produkttyp, Hersteller, Lieferant, Preis, Verfügbarkeit;
   „Nur Partner" grenzt auf angebundene Lieferanten ein.
   Achtung: dasselbe Produkt kann mehrfach gelistet sein (unterschiedliche
   Artikelnummern/EANs) – korrekte Variante anhand EAN prüfen.
3. **Produktdetailseite** öffnen: Datenblatt, technische Daten, Historie,
   Beschreibung; eindeutige Kennungen sind Hersteller-Artikelnummer, EAN
   und ITscope-ID.
4. **Bezugsquellen vergleichen**: Liste aller Distributoren (z. B. KOSATEC,
   NetFactory, CTT, ADN, Systeam, Herweck, KOMSA, ALLNET, COMPLUS, EET …)
   mit Distributor-Artikelnummer, Lagerbestand/Verfügbarkeit und Preis
   (inkl. ausgewiesener Versandkosten). Gruppierung nach Verfügbarkeit,
   Sortierung nach Preis. **Entscheidungskriterium: Gesamtpreis inkl.
   Versand + Verfügbarkeit**, nicht nur der niedrigste Artikelpreis.
5. **In den Warenkorb** legen (Allgemeiner Warenkorb oder projektbezogen)
   → weiter zur Bestellung über das Einkaufsboard.

**Automatisierungsideen zu diesem Prozess:**
- EK-Preis und Verfügbarkeit der Top-Bezugsquelle per ITscope-API direkt in
  die easyfilius-5-Angebotskalkulation ziehen (Suche per EAN/Herstellernummer).
- Preis-Alerts/Sammlungen für wiederkehrend verkaufte Artikel
  (z. B. Standard-Telefonie-Hardware Yealink) pflegen, statt jedes Mal neu zu suchen.
- Regel für die Bezugsquellen-Wahl definieren (günstigster Gesamtpreis bei
  Verfügbarkeit „auf Lager", bevorzugte Distributoren), damit sie später
  automatisierbar ist.

**Wichtig für die Automatisierung:** ITscope hat auch eigene Verkaufsmodule
(Angebote, Aufträge). Unser führendes System dafür bleibt easyfilius –
ITscope dient primär Einkauf, Preisrecherche und Kalkulation. Zu klären:
ITscope-API/Schnittstelle, um EK-Preise und Verfügbarkeiten direkt in die
easyfilius-5-Angebotserstellung zu übernehmen (keine manuelle Doppelpflege).

### 2.3 Kommunikation
| Kanal | System |
|-------|--------|
| E-Mail | Outlook |
| Termine/Kalender | Outlook |
| Telefonie | Contact (Enreach) |
| Intern (Chat) | Microsoft Teams |
| Kunden (Messenger) | SuperChat |

### 2.4 Auswertungen / Reporting
- **Aufstellungen für Geschäftskunden** – Excel

---

## 3. Automatisierungspotenzial (erste Einschätzung)

| Ablauf | Potenzial | Idee |
|--------|-----------|------|
| Angebot → Auftrag → Rechnung | Hoch | Durchgängige Übernahme in easyfilius 5 prüfen, keine Doppelerfassung |
| Einkauf (IT-Scope) | Hoch | Prüfen: IT-Scope-Schnittstelle/API bzw. Anbindung an easyfilius 5 für EK-Preise & Bestellungen |
| Termine & E-Mail (Outlook) | Mittel | Microsoft Graph API / Power Automate (Termine aus Aufträgen erzeugen) |
| Excel-Aufstellungen | Hoch | Automatischer Export aus easyfilius 5 statt manueller Pflege |
| Kundenkommunikation (SuperChat) | Mittel | Vorlagen/Trigger, z. B. Status-Updates aus Auftragsprozess |
| Telefonie (Enreach Contact) | Mittel | CTI-Anbindung an easyfilius/CRM prüfen (Anruferkennung, Click-to-Dial) |
| Teams | Niedrig | Benachrichtigungen (z. B. neuer Auftrag) per Webhook |

---

## 4. Offene Punkte für die Migration auf Easyfilius 5

- [ ] Welche Schnittstellen bietet easyfilius 5 (IT-Scope, Outlook/Graph, Telefonie)?
- [ ] Übernahme der Stammdaten und offenen Vorgänge aus 4.3.201 klären
- [ ] Freischaltungsprozess in Version 5: identisch oder geändert?
- [ ] IT-Scope-Zugänge und ggf. API-Keys inventarisieren
- [ ] Excel-Aufstellungen: Welche Berichte werden regelmäßig benötigt? (Kandidaten für Export-Automatisierung)
- [ ] Weitere Arbeitsabläufe ergänzen (Dokument fortschreiben)
