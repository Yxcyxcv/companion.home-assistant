# Lastenheft v1.2 — Einführung Easyfilius5 (Odoo Enterprise)

> **Quelle:** `Lastenheft_v1.2_ohne_Logo.pdf` (45 Seiten), im selben Ordner als `Lastenheft_v1.2.pdf` archiviert.
> **Zweck dieses Dokuments:** Vollständige, durchsuchbare Referenz des Projekts „Umstieg von Easyfilius 4.3.201 → Easyfilius5 / Odoo Enterprise". Dient als dauerhafte Projektgrundlage über alle Sitzungen hinweg.

---

## 1. Projektziel

Einführung einer zentralen, cloudbasierten Unternehmenssoftware zur Automatisierung, Digitalisierung und Optimierung der wesentlichen Unternehmensprozesse. Die Lösung wird operativ führendes System für:

1. CRM und Vertrieb
2. Telekom-Mobilfunk- und Festnetzvertragsgeschäft
3. Angebot, Auftrag und Rechnung
4. automatische Provisionskontrolle
5. Einsatzplanung und Außendienst
6. Zeiterfassung
7. Lager, Fahrzeuglager und Seriennummern
8. Einkauf und ITscope-Beschaffung
9. E-Commerce, Website und Online-Vertrieb
10. Kassensystem für Telekom-Shop
11. Abonnements, Lizenzen und wiederkehrende Rechnungen
12. Vermietung, Wartung und Serviceverträge
13. Finanzprozesse, Bankabgleich und DATEV-Vorbereitung
14. Dokumentenmanagement und digitale Signatur
15. Helpdesk, Livechat, WhatsApp, E-Mail und Kundendienst
16. Marketing, E-Mail-Kampagnen und Social-Media-Prozesse
17. HR, Mitarbeiterverwaltung, Abwesenheiten, Fuhrpark und Planung
18. Reporting, Dashboards und Controlling

**Rollenverteilung DATEV ↔ Odoo:** DATEV bleibt beim Steuerberater das steuerliche Hauptsystem (Jahresabschluss, USt-Voranmeldung, finale Kanzleiverarbeitung). Odoo / Easyfilius5 ist das operative Vorsystem: bereitet Buchungen GoBD-orientiert vor, gleicht Bankbewegungen ab, übergibt Belege und Buchungsdaten an DATEV Unternehmen online.

## 2. Zielsystem

- **Odoo 19 Enterprise** (oder zum Projektstart aktuellste stabile Odoo-Enterprise-Version).
- Im Projektkontext „**Easyfilius5** auf Basis von Odoo Enterprise".
- Enterprise nötig für: mobile Außendienst-App; API-/Schnittstellenfähigkeit; erweiterte Buchhaltung/Dokumente; Website, eCommerce, CRM, Sales, Inventory; Field Service, Planning, Timesheets, Helpdesk; Sign, Documents, Knowledge, Dashboards; Partnerkonnektoren (DATEV, ITscope, EBICS, Amazon u.a.); Custom-Module für Telekom-Provisionskontrolle.

## 3. Grundsatzentscheidung Systemführung

Die neue Software übernimmt die operative Führung: Einsatzplanung, Zeiterfassung, Außendienststeuerung, Lagerverwaltung, Fahrzeuglager je Techniker, ITscope-Einkauf, Angebots-/Auftragsbearbeitung, Telekom-Vertragsgeschäft, Rechnungsstellung, Eingangsrechnungsprüfung, Bankabgleich, OPOS-Verwaltung, (halb-)automatische Provisionskontrolle, Vorbereitung von Buchungssätzen für DATEV. DATEV verarbeitet die steuerlich relevanten Daten.

## 4. Zielarchitektur (Prozessfluss)

Website / eCommerce / Livechat / Marketing / POS / Telekom-Shop → CRM → Angebot → Auftrag → Telekom-Vertrag → Projekt / Außendienst / Subscription / Mietvertrag → (ITscope / Einkauf) + (Techniker-App / Shop / Portierung / Bereitstellung) → Lager / Fahrzeuglager (Zeit, Material, Bericht, Unterschrift, Seriennummer / IMEI) → Rechnungserstellung ← Arbeitsbericht / Auftrag / Shop / POS / Vertrag → Odoo Accounting / OPOS / EBICS / Zahlungsstatus / Provisionskontrolle → DATEV Unternehmen online / Steuerberater.

## 5. Rechtliche & organisatorische Rahmenbedingungen

GoBD-orientierte Prozessführung; vollständige Protokollierung kritischer Änderungen; nachvollziehbare Beleg-/Buchungsprozesse; strukturierte Verfahrensdokumentation; revisionssichere Belegablage; Datenexportfähigkeit für Steuerberater/Betriebsprüfung; DATEV-kompatible Übergabe; E-Rechnungsfähigkeit (B2B); ZUGFeRD und XRechnung; DSGVO-konforme Verarbeitung; nachvollziehbare Provisionsprüfung und Historisierung von Telekom-Vertragsdaten; strukturierte Dokumentation von Vertragsunterlagen, Auftragsreferenzen, Aktivierungsdaten und Stornos.

## 6. DATEV-Integration

- **Weg:** DATEV Rechnungsdatenservice 1.0 bzw. geeignetes DATEV-Schnittstellenmodul eines Odoo-Partners.
- **Vorgesehene Partner/Anbieter:** ODION, manaTec, much. Consulting.
- **Automatischer Export von:** Belegbildern/PDFs; strukturierten Rechnungsdaten; Buchungssätzen/-vorschlägen; Debitoren-/Kreditoreninfos; Zahlungs-/OPOS-Infos; Kostenstellen (sofern genutzt).
- **DATEV-Zielstruktur:** Standard = Rechnungseingang / Rechnungsausgang. Optionales Mapping (Abteilung, Kostenstelle, Standort, Belegart, Geschäftsbereich). **Für MVP: Standardstruktur.**

**Buchhalterische Grundparameter:**

| Bereich | Festlegung |
|---|---|
| Operatives Vorsystem | Odoo / Easyfilius5 |
| Steuerliches Hauptsystem | DATEV beim Steuerberater |
| Kontenrahmen | **SKR03** |
| DATEV-Ziel | DATEV Unternehmen online / Kanzlei |
| Bankzugang | **EBICS** |
| Belegordner | Rechnungseingang / Rechnungsausgang |
| Rechnungsformate | PDF, ZUGFeRD, XRechnung |
| E-Rechnung | Muss-Anforderung |

## 7. Datenmigration (Easyfilius 4 → Easyfilius5 / Odoo)

| Datenbereich | Priorität |
|---|---|
| Kundenstammdaten | Muss |
| Lieferantenstammdaten | Muss |
| Ansprechpartner | Muss |
| Artikelstammdaten | Muss |
| Dienstleistungsartikel | Muss |
| offene Posten zum Stichtag | Muss |
| Lagerbestände | Muss |
| Seriennummernbestände | Muss |
| Fahrzeuglagerbestände | Muss |
| aktive Projekte und offene Aufträge | Muss, falls vorhanden |
| Telekom-Vertragsdaten | Muss, soweit aus Easyfilius 4 exportierbar |
| offene Telekom-Provisionsfälle | Soll |
| Preislisten | Soll |
| historische Rechnungen | Optional |
| Dokumente und Belege | Optional / Archiventscheidung |

**Vorgehen:** 1) Datenexport aus Easyfilius 4 → 2) Dublettenprüfung/Bereinigung → 3) Mapping auf Odoo-Datenmodell → 4) Mapping auf SKR03-Konten → 5) Mapping Telekom-Vertrags-/Provisionsdaten → 6) Import in Testsystem → 7) Validierung durch Fachbereiche → 8) Testmigration → 9) finale Stichtagsmigration → 10) Go-live mit OPOS-Startbestand.

## 8. Verkauf

- **8.1 CRM:** Leads erfassen/qualifizieren/verfolgen; Verkaufschancen mit Phasen/Wahrscheinlichkeiten/erwartetem Umsatz; Aktivitäten/Wiedervorlagen; Leadquellen (Website-Formulare, Livechat, E-Mail, Telefonie, Kampagnen); Pipeline-Auswertung; Telekom-Interessenten als Lead.
- **8.2 Angebot bis Rechnung:** Lead/Chance → Angebot (Produkte, Dienstleistungen, Lizenzen, Wartung, Miete, Subscriptions, Telekom-Verträge) → Auftrag → ggf. Beschaffung/Lagerreservierung/Projekt/Technikerauftrag/Telekom-Prozess → Lieferung/Leistung → Rechnung (auto/geprüft) → DATEV-Übergabe → Bankabgleich.
- **8.3 Kassensystem Telekom-Shop (1× POS):** Verkauf Hardware/Zubehör/TK/SIM/Dienstleistung; Lagersync; Bar/EC/Rechnung; Tagesabschluss; Umsatzübergabe an Accounting; DATEV-/Kassenanforderungen nach StB-Abstimmung; getrennte Auswertung Shop/POS/Online/Projekt; Telekom-Abschlüsse mit/ohne Hardware.
- **8.4 Abonnements:** Microsoft-, Securepoint-, Wortmann-/Terra-Cloud-Lizenzen; Softwarepflege-, Wartungs-, SLA-Verträge; wiederkehrende Servicepauschalen. Verträge verwalten, autom. Rechnungen, Laufzeiten/Kündigungsfristen/Renewals, Abgleich mit Wortmann (Securepoint/Microsoft), MRR-Auswertung, DATEV-Übergabe.
- **8.5 Vermietung (Rental):** Mietverträge, Leihgeräte/Mietartikel, Auslieferung/Rückgabe, Seriennummern bei Mietgeräten, digitale Signatur, periodische Rechnung, Rücknahmeprüfung/Zustandsdoku.

### 8.6 Telekom Mobilfunk- & Festnetzverträge

Abzubilden: Mobilfunk/Festnetz jeweils ohne Hardware / mit Hardware-Mitnahme im Shop / mit Hardwareversand über Telekom; Vertragsverlängerungen; Tarifwechsel; Zusatzoptionen; Portierung; Bereitstellungs-/Installations-/Portierungstermine; Stornos/Änderungen.

**8.6.1 Anforderungen (TELCO):**

| ID | Anforderung | Prio |
|---|---|---|
| TELCO-01 | Mobilfunkverträge als Auftrag erfassen | Muss |
| TELCO-02 | Festnetzverträge als Auftrag erfassen | Muss |
| TELCO-03 | Verträge ohne Hardware abbilden | Muss |
| TELCO-04 | Verträge mit Hardware-Mitnahme im Shop | Muss |
| TELCO-05 | Verträge mit Hardwareversand über Telekom | Muss |
| TELCO-06 | Hardwarepositionen mit Seriennummer/IMEI (bei Shop-Ausgabe) | Muss |
| TELCO-07 | Hardwareversand über Telekom ohne lokale Lagerbuchung | Muss |
| TELCO-08 | Versandstatus bei Telekom-Hardwareversand dokumentieren | Soll |
| TELCO-09 | Rufnummernmitnahme/Portierung als Prozessschritt | Muss |
| TELCO-10 | Bereitstellungs-/Installations-/Portierungstermine verwalten | Muss |
| TELCO-11 | Laufzeit, Tarif, Optionen, Kunde, Abschluss-/Aktivierungsdatum dokumentieren | Muss |
| TELCO-12 | Auftragsstatus je Vertrag verfolgen | Muss |
| TELCO-13 | Vertragsunterlagen digital am Kunden/Auftrag ablegen | Muss |
| TELCO-14 | Vertragsunterlagen per Odoo Sign unterzeichnen (soweit zulässig) | Soll |
| TELCO-15 | Vertrag Verkäufer/Shop-Mitarbeiter zuordnen | Muss |
| TELCO-16 | Telekom-Verträge in Reporting/Umsatz/Absatz/Provision auswerten | Muss |
| TELCO-17 | Vertragsstornos dokumentieren + provisionsrelevant berücksichtigen | Muss |
| TELCO-18 | Vertragsänderungen/Nachbearbeitungen historisieren | Soll |

**8.6.2 Mindestdatenfelder Telekom-Auftrag:** Kunde (Debitor), Vertragsart (Mobilfunk/Festnetz), Tarif, Zusatzoptionen, Hardwarestatus (keine/Shop-Mitnahme/Telekom-Versand), Hardwareartikel, Seriennummer/IMEI (bei Shop-Ausgabe), Verkäufer, Vertriebskanal (Shop/Außendienst/Telefon/Website/Kampagne), Abschlussdatum, Aktivierungsdatum, Portierung (ja/nein, Termin, Status), Installationstermin, Auftragsnummer Telekom (extern), Odoo-Auftragsnummer (intern), Vertragsstatus (offen/eingereicht/aktiviert/storniert/abgeschlossen), erwartete Provision, erhaltene Provision, Provisionsstatus (offen/erwartet/erhalten/abweichend/storniert/Klärfall).

**8.6.3 Prozessablauf:** Kunde (Shop/Telefon/online/Außendienst) → CRM-Lead oder direkter Auftrag → Vertragsart wählen → Hardware wählen → Tarif/Optionen/Portierung/Verkäufer/Abschlussdatum erfassen → Hardware mit SN/IMEI bei Shop-Mitnahme → Vertragsunterlagen erzeugen/ablegen → Übergabe an Telekom-Prozess → Aktivierung/Bereitstellung/Portierung verfolgen → erwartete Provision berechnen → Provisionsabrechnung importieren/erfassen → Soll/Ist-Abgleich → Freigabe/Klärfall/Storno/Nachverfolgung.

### 8.7 Automatische Provisionskontrolle Telekom

Abgleich zwischen: erfassten Abschlüssen, erwarteter Provision (Regel), tatsächlicher Telekom-Abrechnung, Verkäufer/Team, Vertragsstatus, Aktivierungsstatus, Storno-/Rückbelastungsstatus.

**8.7.1 Anforderungen (PROV):**

| ID | Anforderung | Prio |
|---|---|---|
| PROV-01 | Provisionsrelevante Aufträge automatisch kennzeichnen | Muss |
| PROV-02 | Erwartete Provision je Auftrag berechnen/hinterlegen | Muss |
| PROV-03 | Provisionsregeln pflegen (Vertragsart, Tarif, Hardware, Aktion, Laufzeit, Kanal) | Muss |
| PROV-04 | Telekom-Provisionsabrechnungen importieren/manuell erfassen | Muss |
| PROV-05 | Automatischer Abgleich erwartete ↔ abgerechnete Provision | Muss |
| PROV-06 | Abweichungen, fehlende Provisionen, Stornos automatisch markieren | Muss |
| PROV-07 | Provisionsstatus je Auftrag anzeigen | Muss |
| PROV-08 | Provisionsauswertung je Verkäufer/Team/Zeitraum/Tarif/Vertragsart | Muss |
| PROV-09 | Klärfallliste für nicht/falsch abgerechnete Provisionen | Muss |
| PROV-10 | Historie/Prüfstatus der Provisionskontrolle protokollieren | Muss |
| PROV-11 | Stornos, Rückbelastungen, nachträgliche Korrekturen berücksichtigen | Muss |
| PROV-12 | Provisionsdifferenzen mit Bearbeitungsstatus/Verantwortlichem verwalten | Muss |

**8.7.2 Provisionsstatuswerte:** offen, erwartet, erhalten, teilweise erhalten, abweichend, storniert, rückbelastet, Klärfall, geklärt.

**8.7.3 Regelparameter:** Vertragsart, Tarif, Zusatzoption, Hardwareart, mit/ohne Hardware, Shop-Mitnahme/Telekom-Versand, Neuvertrag, Vertragsverlängerung, Tarifwechsel, Aktionszeitraum, Verkäufer, Team, Vertriebskanal, Aktivierungsdatum, Stornofrist, Mindestlaufzeit.

**8.7.4 Import Provisionsabrechnung:** Varianten CSV, Excel, PDF (nur falls strukturiert), API/Portal-Export, manuelle Erfassung. Abzugleichende Felder: Telekom-Auftragsnr., Odoo-Auftragsnr., Kunde, Vertragsart, Tarif, Abschlussdatum, Aktivierungsdatum, Verkäufer, erwartete Provision, abgerechnete Provision, Storno-/Rückbelastungskennzeichen, Abrechnungsmonat.

## 9. Website, E-Commerce & Online-Vertrieb

Bestehende **WordPress-Website wird durch Odoo Website / eCommerce ersetzt.**

- **9.1 Website:** Odoo Website Builder; Ablösung WordPress; Pflege Seiten/Landingpages; responsive; Kontaktformulare → CRM; Kampagnen-Landingpages; SEO-Grundstruktur.
- **9.2 eCommerce:** Online-Verkauf; Sync Artikelstamm + Lagerbestände; auto Verkaufsaufträge; (halb-)auto Rechnung; Kundenkonto/-portal; Produktkategorien (TK, IT, Hardware, Software, Zubehör, Services); Umsatzübergabe an Buchhaltung/DATEV.
- **9.3 Blog:** Beiträge/News/Aktionen; Kategorien (IT, TK, Sicherheit, Cloud, Service, Support); Verknüpfung mit Produkten/Formularen; Leadgen/SEO.
- **9.4 Forum/FAQ:** FAQ-/F&A-Bereich; optional öffentliches Forum; Kategorisierung; Moderation; Self-Service.
- **9.5 eLearning:** Kurse (IT, TK, Cloud, Sicherheit, Software, Support); Teilnehmerverwaltung; Lernfortschritt; optionale Zertifikate.
- **9.6 Livechat:** Website-Integration; Besucher ansprechen; Bearbeitung Vertrieb/Innendienst; Umwandlung in CRM-Leads/Helpdesk-Tickets; Verlaufsdoku; vordefinierte Antworten; spätere Chatbots.

## 10. Finanzen

- **10.1 Buchhaltung (operatives Vorsystem):** Finanzbuchhaltung in Odoo; SKR03; Kostenstellen/Projektkosten; OPOS Debitoren/Kreditoren; Bankabgleich via EBICS; Zahlungsstatus; DATEV-Übergabe vorbereiten.
- **10.2 Rechnungsstellung:** Ausgangsrechnungen aus Auftrag/POS/Subscription/Mietvertrag/Außendienst; Eingangsrechnungen per KI/OCR; ZUGFeRD/XRechnung; Export an DATEV.
- **10.3 Eingangsrechnungen:** Eingang (E-Mail/Scan/Upload/ITscope) → KI/OCR liest Lieferant, Betrag, Steuer, IBAN, Rechnungsnr., Zahlungsziel, Skonto, Lastschrift-Hinweis → Prüfung gegen Bestellung/Wareneingang → **Lastschrift-Rechnungen als „nicht überweisen" markieren** → Überweisungen nach Fälligkeit/Skonto sortieren → Freigabe 1-Klick/Workflow → für DATEV Rechnungseingang vormerken.
- **10.4 Ausgangsrechnungen:** Abschluss Auftrag/POS/Subscription/Miete/Technikerbericht → auto Vorbereitung → Prüfung → PDF + E-Rechnungsdatei + strukturierte Daten → Verbuchung → Übertragung an DATEV.
- **10.5 Zahlungsmanagement/Bankabgleich (EBICS):** täglicher Umsatzabruf; auto OPOS-Abgleich; Zahlungseingänge ↔ Ausgangsrechnungen; Lastschrifterkennung; **Verhinderung doppelter Überweisungen bei Abbuchern**; SEPA-Zahlungsläufe; Zahlungsstatus an DATEV; Fälligkeitsanalyse.
- **10.6 Spesenabrechnung:** digitale Erfassung; Belege per Foto/Upload; Freigabe/Prüfung; Erstattung/Übergabe; DATEV nach StB-Abstimmung.
- **10.7 Dokumente:** zentrale Ablage (Verträge, Belege, Arbeitsberichte, Kundendokumente); Verknüpfung Kunden/Projekte/Aufträge/Rechnungen; Freigaben/Workflows; DATEV-Belege; strukturierte Suche.
- **10.8 Tabellenkalkulationsdashboard:** Dashboards GF/Vertrieb/Lager+Einkauf/Buchhaltung; Umsatz, DB, Liquidität, OPOS, Fälligkeiten; Ad-hoc-Auswertungen.
- **10.9 E-Signatur (Sign):** Kauf-, Installations-, Reparatur-, Wartungs-, SLA-, Miet-, Leih-, Subscription-Verträge; Telekom-Unterlagen (soweit zulässig). Unterzeichnete Dokumente auto am Kunden/Auftrag/Projekt/Vertrag/Ticket ablegen.

## 11. Lager, Einkauf & Wartung

- **11.1 Lager:** Hauptlager; Fahrzeuglager je Techniker; Seriennummern für hochwertige IT-/TK-Komponenten; Verbrauchsmaterial ohne SN; Wareneingang/Umlagerung/Auslieferung/Rücknahme; Barcode-Scanning; Reichweite/Mindestbestand; Verknüpfung Verkauf/Einkauf/Außendienst; Shop-Hardware-Mitnahme mit SN/IMEI.
- **11.2 Seriennummernlogik:** **Mit SN:** Smartphones, Tablets, Router, Server, Switche, Notebooks, Firewalls, hochwertige TK-Anlagen, sicherheitsrelevante Netzkomponenten, Telekom-Hardware bei Shop-Mitnahme. **Ohne SN:** Kabel, Stecker, Adapter, Kleinteile, Standard-Verbrauchsteile. Ziel: Liefernachweis, Garantie/Gewährleistung, Rückverfolgbarkeit, RMA/Reparatur/Austausch, saubere Inventarisierung, Nachweis Hardwareausgabe bei Telekom-Abschlüssen.
- **11.3 Fahrzeuglager:** je Techniker ein virtuelles Lager „Fahrzeuglager – [Name Techniker]"; Bestandsführung; Umlagerung vom Hauptlager; Verbrauchsbuchung direkt auf Kundenauftrag; Rücklagerung; Inventur je Fahrzeuglager; Auswertung je Fahrzeug/Techniker; Verbindung Fahrzeug↔Mitarbeiter↔Lagerort.
- **11.4 Einkauf mit ITscope:** alle Haupt-Distributoren über ITscope; Artikelimport; Preis-/Verfügbarkeitsprüfung; elektronische Bestellung via ITscope/EDI; Bestellbestätigung; Lieferavis; Tracking-ID; Seriennummernrückfluss; Lieferantenrechnungsrückfluss (soweit verfügbar); Abgleich Bestellung/Wareneingang/Rechnung.
- **11.5 Wartung (Maintenance):** Kunden-/interne Ausrüstung; Wartungsanfragen; Geräte mit SN/Kundenbezug; Wartungsintervalle; Reparatur/Austausch/RMA; Verbindung zu Außendienst/Helpdesk/Vermietung.

## 12. Dienstleistungen

- **12.1 Projekte:** IT-Projekte, Portierungen, Installationen, Beschaffungs-/Liefertermine, Stakeholder, To-dos; Projektstatus/-fortschritt; Telekom-Festnetzbereitstellungen/Portierungen als Aufgaben.
- **12.2 Zeiterfassung (Timesheets):** Zeit auf Aufgaben/Außendienst/Projekte/Tickets; abrechenbar/nicht abrechenbar; auto in Rechnungspositionen; Zeitberichte je Mitarbeiter/Projekt/Kunde/Auftrag.
- **12.3 Außendienst (Field Service — Kernprozess):** Vor-Ort-Einsätze planen/zuweisen; mobile App; digitales Arbeitsblatt; Zeitaufwand; Material vom Fahrzeuglager abbuchen; Kundenunterschrift digital; Arbeitsbericht als PDF; auto Rechnungsstellung aus Einsatzdaten; Beleg an DATEV; Bestand nach Einsatz aktualisieren.
- **12.4 Kundendienst/Helpdesk:** Tickets erfassen/priorisieren/lösen/dokumentieren; auto Tickets aus E-Mail; Webformular; Livechat→Ticket/Lead; WhatsApp; SuperChat-Anbindung prüfen; KI-Antwortvorschläge; Verbindung Ticket↔Kunde↔Gerät↔SN↔Vertrag↔Auftrag.
- **12.5 Planung (Planning):** Schicht-/Einsatz-/Ressourcenplanung; Telekom-Shop-Schichten; Büro; Technik/Außendienst; Abwesenheiten; Verbindung Projekte/Außendienst/Helpdesk; Portierungs-/Bereitstellungs-/Installationstermine.

## 13. Personalwesen (HR)

- **13.1 Mitarbeiter (Employees):** zentrale Verwaltung; Abteilungen/Teams/Rollen; Verknüpfung Fahrzeuglager/Ausrüstung/Arbeitsbereich; Zertifizierungen/Schulungen; On-/Offboarding; Verkäufer-/Shop-Zuordnung für Telekom-Verträge.
- **13.2 Personalbeschaffung (Recruitment):** Stellenangebote; Bewerberpipeline; Bewerbungen erfassen/bewerten; Kommunikation; Überführung in Stammdaten.
- **13.3 Abwesenheiten/Urlaub/Krankheit (Time Off):** Urlaubsansprüche/-anträge/-genehmigung; Krankheit/sonstige Abwesenheiten; Berücksichtigung in Planung/Außendienst; Übersichten je Mitarbeiter/Team.
- **13.4 Mitarbeiterbeurteilung (Appraisals):** Beurteilungen planen/dokumentieren; Feedback/Zielvereinbarungen; Entwicklung/Schulungsbedarf.
- **13.5 Personalempfehlung (Referrals):** Stellen intern teilen; Empfehlungen erfassen; Status verfolgen.
- **13.6 Fuhrpark (Fleet):** Firmenfahrzeuge; Kosten; Zuordnung zu Technikern; Verbindung zum virtuellen Fahrzeuglager; Wartung/Versicherung/Laufleistung/Kosten.

## 14. Marketing

- **14.1 Marketing-Automatisierung:** Mailingkampagnen; Auslösung nach Leadstatus/Kundengruppe/Produktinteresse; Follow-up-Strecken; Erfolgsmessung; Lead-Übergabe; Telekom-Kampagnen auswerten.
- **14.2 E-Mail-Marketing:** Kampagnen/Newsletter; Segmentierung; Öffnungen/Klicks; DSGVO Opt-in/-out.
- **14.3 SMS-Marketing:** Kampagnen; Kundengruppen; Erinnerungen/Termine/Service; Einwilligungen/Abmeldungen.
- **14.4 Social Marketing:** Kanäle LinkedIn, Instagram, Google, WhatsApp, Website-Besucher, vorhandenes SuperChat. Zentrale Planung/Auswertung; SuperChat prüfen/ersetzen; Verknüpfung mit CRM/Helpdesk/Kundenhistorie.

## 15. Produktivität & Kommunikation

- **15.1 Discuss (Dialog):** interne Chats; private Kanäle; Verknüpfung mit Aufgaben/Tickets/Kundenprozessen; E-Mail-Gateway; auto Tickets aus E-Mails.
- **15.2 Odoo Phone / VoIP / Contact Connect:** Anrufe aus Odoo; Verknüpfung CRM/Helpdesk; Anrufhistorie; Zuordnung eingehender Anrufe; Contact-Center prüfen; telefonische Telekom-Anfragen als Lead/Auftrag.
- **15.3 Wissensdatenbank (Knowledge):** interne KB; Prozessdoku; Support-/Technik-Anleitungen; FAQ für Helpdesk/Forum/Website; Onboarding/Schulung; GoBD-/DATEV-/Prozessdoku; Telekom-Vertrags-/Portierungs-/Provisionsprozesse.

## 16. Reporting & Dashboards

- **16.1 Geschäftsführung:** Vertriebsabsatz, Umsatz, Deckungsbeitrag, Liquidität, OPOS gesamt, Auftragsbestand, erwartete/erhaltene Provisionen, Provisionsabweichungen.
- **16.2 Vertrieb:** Angebots-Erfolgsquote, offene Leads, Pipeline-Wert, Teamziele, Follow-ups, Telekom-Abschlüsse (Verkäufer/Team), Stornoquote, Aktivierungsquote.
- **16.3 Lager & Einkauf:** Lagerreichweite, Mindestbestand, offene Lieferungen, Lieferverzug, Fahrzeugbestand, Seriennummernstatus, Telekom-Hardwareausgabe (SN/IMEI).
- **16.4 Buchhaltung:** OPOS-Liste, Fälligkeitsanalyse, Skontofristen, Lastschrift-Rechnungen, Zahlungsläufe, DATEV-Exportstatus (erfolgreich/offen/fehlerhaft).
- **16.5 Telekom-Vertrieb & Provisionskontrolle:** Mobilfunk-/Festnetzverträge, Verträge mit Hardware-Mitnahme/Telekom-Versand, Abschlüsse je Verkäufer/Team/Kanal, Aktivierungsquote, Stornoquote, offene Portierungen/Bereitstellungen, erwartete/erhaltene Provisionen, Provisionsabweichungen, offene Klärfälle, Rückbelastungen, Provisionsranking.

## 17. Gesamtmodulmatrix (Odoo-Modul → Priorität)

| Bereich | Odoo-Modul / Komponente | Prio |
|---|---|---|
| CRM | Odoo CRM | Muss |
| Verkauf | Sales | Muss |
| Telekom-Vertragsgeschäft | CRM/Sales/POS/Sign/Documents/Custom-Felder | Muss |
| Mobilfunkverträge | Sales/CRM/POS | Muss |
| Festnetzverträge | Sales/CRM/Project/Planning | Muss |
| Hardware-Mitnahme Shop | POS/Sales/Inventory/Seriennummern | Muss |
| Telekom-Hardwareversand | Sales/CRM/Auftragsstatus | Muss |
| Portierung & Bereitstellung | Project/Planning/CRM-Aktivitäten | Muss |
| Telekom-Provisionskontrolle | Sales/Reporting/Custom-Modul o. Partnerentwicklung | Muss |
| Provisionsabrechnungsimport | Importfunktion/Custom-Modul | Muss |
| Provisionsdashboard | Dashboards/Spreadsheets/Reporting | Muss |
| Kassensystem | Point of Sale (1× Telekom-Shop) | Muss |
| Abonnements | Subscriptions | Muss |
| Vermietung | Rental | Soll |
| Buchhaltung | Accounting | Muss |
| Rechnungsstellung | Invoicing | Muss |
| Spesen | Expenses | Soll |
| Dokumente | Documents | Muss |
| Dashboards | Spreadsheets/Dashboards | Muss |
| E-Signatur | Sign | Muss |
| Lager | Inventory | Muss |
| Barcode | Barcode | Muss |
| Einkauf | Purchase + ITscope | Muss |
| Wartung | Maintenance | Soll |
| Mitarbeiter | Employees | Soll |
| Personalbeschaffung | Recruitment | Kann |
| Abwesenheiten | Time Off | Muss |
| Mitarbeiterbeurteilung | Appraisals | Kann |
| Personalempfehlung | Referrals | Kann |
| Fuhrpark | Fleet | Soll |
| Marketing-Automatisierung | Marketing Automation | Soll |
| E-Mail-Marketing | Email Marketing | Soll |
| SMS-Marketing | SMS Marketing | Kann |
| Social Marketing | Social Marketing | Soll |
| Website | Website | Muss |
| Online-Shop | eCommerce | Muss |
| Blog | Blog | Soll |
| Forum / FAQ | Forum | Soll |
| E-Learning | eLearning | Soll |
| Livechat | Live Chat | Muss |
| Projekte | Project | Muss |
| Zeiterfassung | Timesheets | Muss |
| Außendienst | Field Service | Muss |
| Kundendienst | Helpdesk | Muss |
| Planung | Planning | Muss |
| Dialog | Discuss | Soll |
| Telefonie | Odoo Phone / VoIP / Contact Connect | Soll |
| Wissensdatenbank | Knowledge | Muss |
| WhatsApp | WhatsApp Enterprise App / Connector | Soll |
| DATEV | ODION / manaTec / much. Connector | Muss |
| Bank | EBICS / Banking Connector | Muss |
| Amazon | Amazon Connector | Soll |

## 18. MVP & Implementierungsphasen

**18.1 MVP / Phase 1:** Odoo Enterprise Grundsystem; Migration EF4→EF5/Odoo; CRM; Sales (Angebot bis Rechnung); Telekom-Mobilfunk-/Festnetzverträge als Aufträge; Hardware-Mitnahme im Shop mit SN/IMEI; grundlegende Portierungs-/Bereitstellungstermine; Field Service; Timesheets; Inventory (Haupt- + Fahrzeuglager); Barcode + Seriennummernlogik; Purchase mit ITscope-Grundintegration; Accounting/Invoicing; DATEV-Export; EBICS-Bankabgleich; Eingangsrechnungen mit KI/OCR + Lastschrift-Erkennung; Helpdesk-Grundstruktur; Website/Livechat/CRM-Formulare; Dashboards (GF, Vertrieb, Lager/Einkauf, Buchhaltung).

**18.2 Phase 2:** POS Telekom-Shop; Telekom-Provisionskontrolle Grundfunktion; Provisionsdashboard; Import/Erfassung Provisionsabrechnung; Subscriptions; Wortmann-/Securepoint-/Microsoft-Abgleich; Odoo Sign; Documents + Knowledge vollständig; Planning (Shop/Büro/Technik); Time Off + HR-Stammdaten; Website/eCommerce produktiv; Marketing Automation + E-Mail-Marketing; Amazon-Konnektor.

**18.3 Phase 3:** Rental; Maintenance; Fleet; Recruitment; Appraisals; Referrals; SMS-Marketing; Social Marketing; Odoo Phone/Contact-Center; erweiterte WhatsApp-/SuperChat-Integration; KI-gestützte Helpdesk-Workflows; erweiterte BI-/Controlling-Dashboards; erweiterte Storno-/Rückbelastungs-/Provisionslogik; automatisierter Provisionsabrechnungsimport (sofern möglich).

## 19. Abnahmekriterien MVP (34 Szenarien)

1. Lead im CRM anlegen → in Angebot überführen.
2. Angebot bestätigen → erzeugt Auftrag.
3. Auftrag erzeugt bei Bedarf Beschaffung/Technikerauftrag.
4. Telekom-Mobilfunkvertrag **ohne Hardware** als Auftrag erfassen.
5. Mobilfunkvertrag **mit Hardware-Mitnahme** als Auftrag mit SN/IMEI.
6. Mobilfunkvertrag **mit Hardwareversand über Telekom** ohne lokale Lagerbuchung.
7. Telekom-Festnetzvertrag als Auftrag erfassen.
8. Festnetzvertrag mit Bereitstellungs-/Installationstermin dokumentieren.
9. Rufnummernmitnahme/Portierung erfassen und nachverfolgen.
10. Telekom-Auftrag Verkäufer/Shop-Mitarbeiter zuordnen.
11. Vertragsunterlagen digital am Kunden/Auftrag ablegen.
12. Erwartete Provision anhand Regel berechnen/hinterlegen.
13. Provisionsabrechnung importieren/strukturiert erfassen.
14. Abweichungen erwartete ↔ tatsächliche Provision erkennen.
15. Provisionsabweichungen als Klärfall anzeigen.
16. Provisionsauswertungen je Verkäufer/Team/Zeitraum/Vertragsart.
17. Techniker sieht Auftrag in der mobilen App.
18. Techniker erfasst Zeit, Material, Kundensignatur.
19. Material aus Fahrzeuglager gebucht.
20. Aus Arbeitsbericht Rechnung erzeugen.
21. Rechnung in Odoo verbuchen.
22. PDF + strukturierte Daten an DATEV übertragen.
23. Eingangsrechnung per E-Mail/Upload einlesen.
24. KI erkennt Betrag, Lieferant, Zahlungsziel, Lastschrift-Hinweis.
25. Lastschrift-Rechnungen nicht in Zahlungsläufe aufnehmen.
26. Fällige Eingangsrechnung in SEPA-Zahlungslauf übernehmen.
27. Bankumsätze per EBICS einlesen.
28. Zahlungseingänge offenen Posten zuordnen.
29. Website-Formulare erzeugen CRM-Leads.
30. Livechat-Anfragen bearbeiten/weiterverarbeiten.
31. Lagerbestände und Fahrzeuglager auswertbar.
32. Seriennummernpflichtige Geräte rückverfolgbar.
33. Dashboards (GF, Vertrieb, Lager/Einkauf, Buchhaltung, Telekom-Provision) verfügbar.
34. Alle relevanten Änderungen/Freigaben/Exporte/Provisionsprüfungen protokolliert.

## 20. Technische Prüfpflichten vor Beauftragung (30 Punkte)

DATEV-Konnektor (Belegbilder + strukturierte Daten für Ein-/Ausgang); DATEV-Übergabeweg (API / Rechnungsdatenservice 1.0 / XML-Belegtransfer); OPOS-/Zahlungsstatus an StB; ZUGFeRD/XRechnung vollständig; EBICS-Umfang; ITscope EDI-Bestellungen/SN-Rückfluss/Tracking; Amazon-Sync mit Lager/Rechnung/Buchhaltung; maschineller Export aus EF4; Umgang historische Belege (Migration/Archiv/Nur-Lese); GoBD-Verfahrensdoku; Odoo Phone Kompatibilität; SuperChat anbinden oder ersetzen; Wortmann-/MS-/Securepoint-Abgleich mit Subscriptions; Wortmann-Connector; einheitliche Signatur/Archivierung Miet-/Leih-/Wartungs-/SLA-/Subscription-Verträge; POS-Konfiguration (Zahlungsarten, Tagesabschluss, DATEV/Kasse); getrennte Auswertung Shop/POS/Amazon/Subscription/Miete; Marketingkanäle nativ vs. Drittanbieter; Ticket-Deduplizierung/-priorisierung über alle Kanäle; HR-/Zeit-/Planungs-/Außendienstdaten in Reports; Format Telekom-Provisionsabrechnung; strukturierter Import möglich?; eindeutige Abgleichsreferenz (Telekom-Auftragsnr./Kundennr./Vertragsnr./Odoo-Auftragsnr.); Provisionsregeln je Segment; Ausweis Stornos/Rückbelastungen; Doku Hardware-Mitnahme SN/IMEI; Darstellung Telekom-Hardwareversand ohne Lagerbewegung; Nachverfolgung Portierungs-/Bereitstellungstermine; Custom-Modul für Provisionskontrolle nötig?; Reports GF für Telekom-Vertrieb/Provisionen.

## 21. Zusammenfassung & Erfolgsfaktoren

Easyfilius5 (Odoo Enterprise) als vollständig integrierte Plattform mit operativer Führung über Vertrieb, Telekom-Vertragsgeschäft, Auftrag, Außendienst, Zeiterfassung, Lager/Fahrzeuglager, ITscope-Einkauf, Rechnung, Bankabgleich, Website/E-Commerce/POS, Abos, Vermietung, Helpdesk, Marketing, HR, Reporting. Fokus: Telekom-Shop (Mobilfunk/Festnetz, Hardware-Mitnahme, Telekom-Versand, Portierung/Bereitstellung, automatische Provisionskontrolle). DATEV bleibt steuerliches Hauptsystem.

**Erfolgsfaktoren:** 1) saubere Stammdatenmigration aus EF4; 2) stabile DATEV-/EBICS-/ITscope-Schnittstellen; 3) klare SKR03-Kontenlogik; 4) funktionierende Seriennummern-/Fahrzeuglagerprozesse; 5) durchgängiger Außendienstprozess (Planung→Rechnung); 6) integrierte Website-/Shop-/Livechat-/CRM-Prozesse; 7) belastbares Reporting; 8) zuverlässige Telekom-Vertrags-/Provisionskontrolle; 9) frühzeitige Abstimmung mit Steuerberater und Implementierungspartner.
