# IT-Scope — Einkaufsablauf (Detaildokumentation)

> Detaillierung des Einkaufs-Schwerpunkts aus `arbeitsablaeufe.md`.
> Grundlage: beobachtete Oberfläche (Stand 2026-07-24), URL-Basis `www.itscope.com/red/app`.

---

## 1. Oberfläche / Navigation

**Linke Navigationsleiste:**

- **Allgemein:** Dashboard · Produkte · Produktkategorien · Produktvergleich ·
  Sammlungen · Partnernetzwerk · Mein Adressbuch
- **EINKAUF:** Einkaufsboard · Bestellungen
- **VERKAUF:** Angebote · Verkaufsboard · Aufträge · Preiskalkulation · Portale
- **KATALOG:** Produkt-Designer

**Kopfzeile:** zentrale Suche · Warenkorb-Auswahl („Allgemeiner Warenkorb") ·
Warenkorb · Wecker/Preiswecker · Benachrichtigungen · Profil (TB).

---

## 2. Beobachteter Ablauf: Produkt suchen → Bezugsquelle wählen

### Schritt 1 — Suche
- Zentrale Suchleiste: „Suche nach Produkten, Personen, Bestellungen und mehr …"
- Suche per **Produktname / Modell / SKU** (Bsp.: `SIP-T85W`, `iphone 17 256gb`,
  `HP 304 schwarz Original Druckerpatrone N9K06AE`).
- **Letzte Suchen** und Produktvorschläge werden mit Zeitstempel angezeigt
  → schneller Wiedereinstieg in wiederkehrende Beschaffungen.

### Schritt 2 — Trefferliste (Produkte)
- Reiter: **Produkte / Sammlungen / Bestellungen / Aufträge / Partnernetzwerk /
  Mein Adressbuch** (mit Trefferzähler).
- **Filter:** Produkttyp · Hersteller · Lieferant · Produktfamilie · Typ ·
  Preis von–bis · Menge ab · Verfügbarkeit · „Nur Partner" · „Mehr Filter".
- **Sortierung:** Relevanz · Beliebtheit · Preis · Produktname.
- Anzeige „ab X €" (günstigster Bezugspreis) je Treffer.

### Schritt 3 — Produktdetail
Eindeutige Identifier (zentral für Automatisierung/Matching):

| Feld | Beispiel (SIP-T85W) |
|---|---|
| Hersteller-Artikelnummer | `1301220` |
| EAN | `6938818322806` |
| ITscope-ID | `20970859000` |

- Tabs: **Bezugsquellen · Technische Daten · Historie · Beschreibung**
- Aktionen: Datenblatt · Hersteller-Datenblatt · Sammeln · Anbieten · Vergleichen.

### Schritt 4 — Bezugsquellen (Kern des Einkaufs)
- Liste aller Lieferanten (Bsp.: **23 Bezugsquellen**).
- **Gruppierung** nach Verfügbarkeit (z. B. „auf Lager"), **Sortierung** nach Preis.
- Filter: Tags / Tags ausschließen; Lieferanten-Vertrauensstufen (Schild-Symbole).
- Je Zeile: **Lieferant · Distributor-Nr. · Verfügbarkeit (Menge + Status) ·
  Preis (inkl. Versandkostenhinweis) · Warenkorb-Button.**

Beispiel-Bezugsquellen (auf Lager, nach Preis):

| Lieferant | Distributor-Nr. | Bestand | Preis (inkl. Versand) |
|---|---|---|---|
| KOSATEC | 142050 | 35 | 123,31 € (inkl. 0,00 €) |
| NetFactory | IT0.009.580.790.2 | 62 | 123,70 € (inkl. 2,50 €) |
| CTT Computertechnik | 437400 | 91 | 127,40 € (inkl. 5,90 €) |
| ADN Distribution | YEA000000458 | 13 | 129,00 € (inkl. 0,00 €) |
| Systeam Deutschland | 553285 | 34 | 129,12 € (inkl. 0,00 €) |

### Schritt 5 — Warenkorb → Bestellung
- Produkt/Bezugsquelle in **Warenkorb** legen (Auswahl des Warenkorbs möglich).
- Weiter über **EINKAUF → Bestellungen** bzw. **Einkaufsboard**.

---

## 3. Entscheidungslogik Bezugsquelle (für Regeln/Automatisierung)

Reihenfolge der Kriterien beim manuellen Einkauf (abzunicken):

1. **Verfügbarkeit** „auf Lager" mit ausreichendem Bestand (≥ Bedarfsmenge).
2. **Gesamtpreis inkl. Versand** (nicht nur Nettopreis — Versand variiert stark).
3. **Lieferanten-Vertrauensstufe / Präferenz** (Stamm-Distributoren).
4. ggf. **Tags** (bevorzugte / ausgeschlossene Lieferanten).

> Automatisierungs-Kandidat: „Wähle günstigste Bezugsquelle inkl. Versand,
> die ≥ Bedarfsmenge auf Lager hat und nicht in der Ausschlussliste steht."

---

## 4. Schnittstelle zu Easyfilius 5 — Klärungsbedarf

- [ ] **Bedarf → IT-Scope:** Wie kommt der Bedarf aus dem Easyfilius-Auftrag in die
      IT-Scope-Suche? (Manuell per Modell/EAN? Export?)
- [ ] **Produkt-Matching:** Welcher Identifier verbindet beide Systeme —
      **EAN** (herstellerübergreifend am robustesten), Hersteller-Artikelnummer
      oder ITscope-ID?
- [ ] **Bestellung → Easyfilius 5:** Rückführung der IT-Scope-Bestellung als
      Einkaufsbeleg (API / Export / manuelle Erfassung?).
- [ ] **IT-Scope API/Export:** Bietet IT-Scope eine Bestell-/Produkt-API oder
      strukturierten Export (CSV/JSON), die sich anbinden lässt?

---

## 5. Automatisierungsideen (konkretisiert)

| # | Idee | Auslöser | Ergebnis |
|---|---|---|---|
| I1 | Bedarf aus Easyfilius-Auftrag automatisch als IT-Scope-Suche (per EAN) | Auftrag angelegt | vorbefüllte Bezugsquellen-Liste |
| I2 | Beste-Bezugsquelle-Regel (Preis inkl. Versand + Verfügbarkeit) | Produkt im Warenkorb | Lieferantenvorschlag |
| I3 | Preiswecker/Verfügbarkeits-Monitoring für Stammartikel | Preis-/Bestandsänderung | Benachrichtigung (Teams/Outlook) |
| I4 | Bestelldaten aus IT-Scope zurück nach Easyfilius 5 (Einkaufsbeleg) | Bestellung ausgelöst | erfasster Einkaufsbeleg |

---

## 6. Offene Fragen an den Prozess

1. Wird immer über den **„Allgemeinen Warenkorb"** bestellt oder gibt es je
   Kunde/Projekt getrennte Warenkörbe?
2. Gibt es feste **Stamm-Distributoren** (Präferenzliste), die Vorrang vor dem
   reinen Preisvergleich haben?
3. Werden Bestellungen in IT-Scope **direkt ausgelöst** oder nur als
   Preisvergleich genutzt und dann im Distributoren-Portal bestellt?
