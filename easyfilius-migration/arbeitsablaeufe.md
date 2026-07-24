# Umstieg Easyfilius 4.3.201 → Easyfilius 5 — Arbeitsabläufe & Systemlandschaft

> **Zweck:** Geordnete Erfassung aller Arbeitsschritte und Arbeitsabläufe rund um
> den Umstieg, damit später gezielt Automatisierungen aufgesetzt werden können.
> **Aktueller Schwerpunkt:** IT-Scope (Einkauf).
> Stand: 2026-07-24

---

## 1. Systemlandschaft (Tool-Zuordnung)

| Bereich / Arbeitsablauf | Primäres System | Alternative / Ergänzung |
|---|---|---|
| Freischaltungen | Easyfilius 5 | — |
| Angebotserstellung | Easyfilius 5 | — |
| Auftragserstellung | Easyfilius 5 | — |
| Rechnungserstellung | Easyfilius 5 | — |
| Einkauf | **IT-Scope** | Distributoren-Portale |
| E-Mail-Bearbeitung | Outlook | — |
| Termine einstellen | Outlook | — |
| Telefonie | Contact (Enreach) | — |
| Chat / Interne Kommunikation | Microsoft Teams | — |
| Aufstellungen für Geschäftskunden | Excel | — |
| Kundenkommunikation | SuperChat | — |

---

## 2. Arbeitsabläufe im Detail

### 2.1 Vertriebsprozess (Easyfilius 5)

Kette der wertschöpfenden Belege innerhalb Easyfilius 5:

1. **Freischaltungen** — Zugänge/Lizenzen/Kunden freischalten.
2. **Angebotserstellung** — Angebot auf Basis Kundenanfrage.
3. **Auftragserstellung** — Angebot → Auftrag wandeln.
4. **Rechnungserstellung** — Auftrag → Rechnung.

> Migrationshinweis: Beleg-Fluss und Nummernkreise beim Wechsel von 4.3.201 auf 5
> prüfen (Übernahme offener Vorgänge, Formularlayouts, Schnittstellen).

### 2.2 Einkauf — IT-Scope *(aktueller Schwerpunkt)*

> **Detaildokumentation:** siehe [`it-scope-einkauf.md`](./it-scope-einkauf.md)
> (beobachteter Ablauf, Identifier, Bezugsquellen-Logik, API-Klärungsbedarf).

- **Primär:** IT-Scope für Beschaffung / Preis- und Verfügbarkeitsabgleich.
- **Alternativ:** direkte Distributoren-Portale, wenn Artikel/Konditionen in
  IT-Scope nicht abgebildet sind.

Typische Schritte (zu verfeinern):

1. Bedarf ermitteln (aus Auftrag / Angebot in Easyfilius 5).
2. Artikel in IT-Scope suchen → Preis-/Verfügbarkeitsvergleich über Distributoren.
3. Bestellung auslösen (IT-Scope oder Distributoren-Portal).
4. Rückmeldung/Beleg in Easyfilius 5 zuordnen (Einkauf → Auftrag/Rechnung).

**Offene Punkte für Automatisierung:**
- [ ] Schnittstelle Easyfilius 5 ⇄ IT-Scope vorhanden? (API / Export / Import)
- [ ] Übernahme von IT-Scope-Bestellungen als Einkaufsbeleg in Easyfilius 5
- [ ] Abgleich Artikelstammdaten (Artikelnummern, Hersteller-/EAN-Nummern)
- [ ] Fallback-Regel „IT-Scope vs. Distributoren-Portal"

### 2.3 Kommunikation & Organisation

| Ablauf | System | Automatisierungs-Notiz |
|---|---|---|
| E-Mail-Bearbeitung | Outlook | Regeln/Kategorien; ggf. Vorgangsverknüpfung |
| Termine einstellen | Outlook | Kalender-Automatik aus Aufträgen? |
| Telefonie | Contact (Enreach) | Anruf ↔ Kundenkontakt protokollieren |
| Chat / interne Kommunikation | Microsoft Teams | Benachrichtigungen aus Vorgängen |
| Kundenkommunikation | SuperChat | Kundenmessaging zentralisieren |

### 2.4 Auswertungen

- **Aufstellungen für Geschäftskunden:** Excel
  - Automatisierungsidee: Datenexport aus Easyfilius 5 → Excel-Vorlage.

---

## 3. Automatisierungs-Backlog (systemübergreifend)

| # | Beschreibung | Systeme | Priorität |
|---|---|---|---|
| A1 | Einkaufsbestellung aus Auftrag → IT-Scope | Easyfilius 5, IT-Scope | Hoch (Schwerpunkt) |
| A2 | IT-Scope-Bestellung als Einkaufsbeleg zurück nach Easyfilius 5 | IT-Scope, Easyfilius 5 | Hoch |
| A3 | Geschäftskunden-Aufstellungen automatisch nach Excel | Easyfilius 5, Excel | Mittel |
| A4 | Anrufprotokoll Enreach ↔ Kundenkontakt | Contact (Enreach) | Mittel |
| A5 | Termin-/Aufgabenanlage aus Auftrag in Outlook | Easyfilius 5, Outlook | Niedrig |

---

## 4. Nächste Schritte

1. IT-Scope-Einkaufsablauf Schritt-für-Schritt vollständig dokumentieren.
2. Verfügbare Schnittstellen/Exportformate von Easyfilius 5 und IT-Scope klären.
3. Automatisierungs-Backlog (Abschnitt 3) priorisieren und pro Punkt konkretisieren.
