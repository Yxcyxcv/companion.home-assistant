# Projektkontext für Claude

## Laufendes Projekt: Umstieg Easyfilius 4.3.201 → Easyfilius5 (Odoo Enterprise)

Der Nutzer arbeitet an der Migration von **Easyfilius 4.3.201** auf **Easyfilius5**, das
auf **Odoo 19 Enterprise** basiert. Zu diesem Projekt wird es über mehrere Sitzungen
hinweg wiederkehrende Fragen und Aufgaben geben.

**Die vollständige Projektgrundlage (45-seitiges Lastenheft v1.2) liegt hier:**

- 📄 Vollständige, durchsuchbare Referenz: [`docs/easyfilius-migration/lastenheft-v1.2.md`](docs/easyfilius-migration/lastenheft-v1.2.md)
- 📎 Original-PDF: `docs/easyfilius-migration/Lastenheft_v1.2.pdf`

**Bei jeder Aufgabe rund um dieses Projekt zuerst die Datei
`docs/easyfilius-migration/lastenheft-v1.2.md` lesen**, da sie alle Anforderungen,
Modulmatrix, Phasen (MVP/Phase 2/Phase 3), Abnahmekriterien und Prüfpflichten enthält.

### Wichtigste Eckdaten (Kurzfassung)

- **Zielsystem:** Odoo 19 Enterprise, im Projekt „Easyfilius5" genannt.
- **Kontenrahmen:** SKR03. **Bankzugang:** EBICS. **DATEV** bleibt steuerliches Hauptsystem
  beim Steuerberater; Odoo ist operatives Vorsystem (DATEV Rechnungsdatenservice 1.0;
  Partner: ODION / manaTec / much. Consulting).
- **Kernfokus:** Telekom-Shop — Mobilfunk-/Festnetzverträge (ohne Hardware / Shop-Mitnahme
  mit SN/IMEI / Telekom-Versand), Portierung/Bereitstellung, **automatische
  Provisionskontrolle** (Soll-/Ist-Abgleich der Telekom-Abrechnung).
- **Anforderungs-IDs:** `TELCO-01…18` (Telekom-Vertragsgeschäft), `PROV-01…12` (Provisionskontrolle).
- **Weitere Kernmodule (Muss):** CRM, Sales, POS, Inventory (Haupt- + Fahrzeuglager je
  Techniker), Barcode, Purchase+ITscope, Accounting/Invoicing, Documents, Sign, Field
  Service, Timesheets, Helpdesk, Planning, Knowledge, Website, eCommerce, Livechat.
- **Rechtlich:** GoBD-orientiert, ZUGFeRD/XRechnung (E-Rechnung Muss), DSGVO, revisionssichere Belegablage.
- **Migration EF4→EF5:** Muss-Daten = Kunden-/Lieferanten-/Ansprechpartner-/Artikel-/
  Dienstleistungsstammdaten, offene Posten, Lager-/Seriennummern-/Fahrzeuglagerbestände,
  aktive Projekte/Aufträge, Telekom-Vertragsdaten.

_Hinweis: Dieses Repository ist die Home-Assistant-Companion-Doku. Der Easyfilius-Kontext
oben ist projektbegleitendes Wissen, das der Nutzer sitzungsübergreifend verfügbar haben
möchte._
