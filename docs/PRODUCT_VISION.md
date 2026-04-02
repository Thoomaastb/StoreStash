# StoreStash — Product Vision & Feature-Priorisierung

**Status:** Living Document
**Autor:** Thomas Buß
**Letzte Aktualisierung:** 2026-04-02

---

## Mission

StoreStash ist mehr als eine Inventar-App. Es ist ein **intelligenter Haushaltsassistent**
der Lebensmittelverschwendung reduziert, den Einkauf optimiert und den Alltag vereinfacht.

**Kernprinzip:** Jede Interaktion muss schneller sein als "ich merke es mir einfach im Kopf".

---

## Designprinzipien

1. **Speed over Features** — Lieber weniger Features, dafür jedes in unter 2 Sekunden nutzbar
2. **Forgiveness over Precision** — Undo statt "Sind Sie sicher?"-Dialoge
3. **Defaults over Configuration** — 80% der User sollen nichts konfigurieren müssen
4. **Offline-Resilient** — Kernfunktionen müssen ohne Internet funktionieren
5. **Self-Hosted First** — Keine Cloud-Abhängigkeit, keine Telemetrie, keine Accounts

---

## Feature-Analyse & Priorisierung

### Priorität: v0.x (vor dem stabilen Release)

| Feature | Version | Aufwand | Impact | Begründung |
|---|---|---|---|---|
| Auth + Setup-Wizard | v0.10.0 | Hoch | Kritisch | Security-Grundlage für alles Weitere |
| Kiosk-Modus | v0.10.0 | Mittel | Hoch | Küchen-Tablet ohne Login |
| API-Keys | v0.10.0 | Mittel | Hoch | Home Assistant Grundlage |
| Schnellaktionen / Re-Add | v0.11.0 | Mittel | Sehr hoch | Kern-UX, Erfassung in 2–3 Taps |
| Undo-Toast | v0.12.0 | Niedrig | Hoch | Macht App "erwachsen" |
| Soft-Delete / Papierkorb | v0.12.0 | Niedrig | Mittel | Sicherheitsnetz |
| Produkt-Merge | v0.13.0 | Mittel | Hoch | Datenqualität langfristig |
| Alias-Mapping | v0.13.0 | Niedrig | Mittel | Ergänzt Merge |

### Priorität: v1.0.0 (stabiler Release)

| Feature | Aufwand | Impact | Begründung |
|---|---|---|---|
| Geöffnet-Status | Niedrig | Hoch | `opened` Feld existiert, UX-Differenzierung |
| MHD-Priorisierung | Niedrig | Sehr hoch | Actionable statt informativ |
| Verbrauchsprognose Stufe 1 | Niedrig | Hoch | Simple Arithmetik auf StockLog |
| In-App Digest | Mittel | Hoch | Kein externer Service nötig |
| Intelligentes Dashboard | Mittel | Sehr hoch | "5 bald kritisch, 3 fast leer" |
| Onboarding-Flow | Mittel | Sehr hoch | Time to Value — Adoption-Killer |
| CSV Import | Mittel | Hoch | Standard-Erwartung |
| Offizielle Docs | Hoch | Hoch | Professioneller Eindruck |
| Automated Tests | Hoch | Mittel | Stabilität für Contributors |

### Priorität: v1.x (nach stabilem Release)

| Feature | Aufwand | Impact | Begründung |
|---|---|---|---|
| EntraID OAuth2 | Hoch | Mittel | Nische (Unternehmen) |
| HA REST-Sensoren | Mittel | Mittel | Power-User Feature |
| Grocy-Import | Mittel | Hoch | Marketing, Zielgruppen-Akquise |
| PWA Push Notifications | Mittel | Mittel | Web Push API Komplexität |
| Intelligente Dubletten | Mittel | Mittel | Fuzzy Matching |
| Verbrauchsprognose Stufe 2 | Hoch | Mittel | Gleitender Durchschnitt, Saisonalität |

---

## Feature-Details

### 1. Wiederkehrende Produkte & Schnellaktionen (v0.11.0)

**Problem:** Jeder Einkauf enthält 80% dieselben Produkte. Trotzdem muss
der User jedes Mal suchen, scannen, auswählen.

**Lösung:**
- Favoriten (Stern-Icon, eigener Bereich auf Dashboard)
- "Zuletzt gekauft" basierend auf StockLog (letzte 20 Add-Aktionen)
- "Häufig gekauft" basierend auf StockLog (Top 10 nach Häufigkeit)
- 1-Tap Re-Add: Der letzte Einkauf eines Produkts wird mit denselben
  Parametern wiederholt (Menge, Lagerort, Preis)
- Standard-Menge, Standard-Lagerort, Standard-Haltbarkeit auf Produkt-Ebene

**Technisch:** `default_quantity`, `default_location_id` und
`default_best_before_days` existieren bereits im Datenmodell. Fehlende
Felder: `is_favorite` (Boolean), `last_purchase_data` (JSONB Cache).

**Erfolgskriterium:** Wiederkehrenden Einkauf in ≤3 Taps erfassen.

---

### 2. Geöffnet/Angebrochen-Status (v1.0.0)

**Problem:** Eine ungeöffnete und eine geöffnete Milch sind im echten
Haushalt nicht dasselbe. StoreStash behandelt sie gleich.

**Lösung:**
- `opened` Boolean existiert bereits im StockEntry Model
- Neu: `opened_at` Timestamp, `after_opening_days` auf Produkt-Ebene
- Status: ungeöffnet / geöffnet
- Quick Consume priorisiert geöffnete Produkte
- MHD-Berechnung: `min(best_before_date, opened_at + after_opening_days)`

**Technisch:** Geringer Aufwand — 1 Migration, UI-Anpassung in StockRow
und Quick Consume Sortierung.

---

### 3. Verbrauchsprognose (mehrstufig)

**Stufe 1 (v1.0.0) — Einfache Arithmetik:**
- Durchschnittliches Nachkaufintervall aus StockLog berechnen
- "Reicht noch ca. X Tage" basierend auf Verbrauchsrate
- "Wird wahrscheinlich bald knapp" Warnung
- Letzter Kauf, Verbrauchstrend (steigend/fallend/stabil)

**Stufe 2 (v1.x) — Statistik:**
- Gleitender Durchschnitt (letzte 90 Tage)
- Saisonale Korrektur (Sommer vs Winter)
- Konfidenzintervall ("reicht noch 5–8 Tage")

**Stufe 3 (v2.0+) — optional LLM:**
- Kontextuelle Empfehlungen
- Haushaltsgröße, Feiertage, Urlaub berücksichtigen

---

### 4. Undo & Sicherheitsnetz (v0.12.0)

**Problem:** Wenn User beim Einkaufen oder Kochen schnell klicken,
passieren Fehler. Ohne Undo fühlt sich das System fragil an.

**Lösung:**
- Toast mit "Rückgängig"-Button (5 Sekunden sichtbar)
- StockLog hat bereits alle Daten für Undo (Aktion, Menge, Entry-ID)
- Soft-Delete: `deleted_at` Timestamp statt hartem DELETE
- Papierkorb-Ansicht: Wiederherstellung innerhalb von 30 Tagen
- Automatische Bereinigung: Cronjob löscht Papierkorb-Items nach 30 Tagen

**Technisch:** Undo-Toast ist Frontend-only (API-Call verzögern oder
Reverse-Call). Soft-Delete ist 1 Migration + WHERE-Filter.

---

### 5. Produktzusammenführung & Alias (v0.13.0)

**Problem:** "Banane", "Bananen", "Bio Banane", "Edeka Bio Banane" —
nach 6 Monaten ist die Datenbank voller Duplikate.

**Lösung:**
- Merge-Funktion: Zwei Produkte zusammenführen (Bestände werden kombiniert)
- Alias-Tabelle: `product_aliases (id, product_id, alias_name)`
- Suche berücksichtigt Aliase
- Dubletten-Vorschläge: Levenshtein-Distance < 3 → "Meintest du...?"
- Barcode-Konflikt: Warnung wenn selber Barcode einem anderen Produkt
  zugeordnet wird

**Technisch:** Merge = UPDATE StockEntry SET product_id WHERE product_id = old.
Alias-Suche = JOIN auf alias-Tabelle in der Suchquery.

---

### 6. MHD-Priorisierung (v1.0.0)

**Problem:** "Läuft am 05.04. ab" erfordert Kopfrechnen.
"Heute verbrauchen" ist sofort actionable.

**Lösung:**
- Labels statt Daten: 🔴 "Heute", 🟠 "Diese Woche", 🟡 "Bald", ⚪ "OK"
- Sortierung nach Verderbrisiko (nicht nur Datum)
- Unterscheidung: MHD (Mindesthaltbarkeit) vs Verbrauchsdatum (Use-By)
- Produkte ohne MHD explizit als "kein MHD" kennzeichnen
- MHD-Defaults aus Kategorie ableiten (z.B. Milchprodukte → 7 Tage)

---

### 7. Native Benachrichtigungen (v1.0.0)

**Problem:** HA-Webhooks sind für Power-User. Das Kernprodukt darf nicht
davon abhängig sein.

**Lösung (v1.0.0):**
- In-App Notification Center (Bell-Icon im Header)
- Täglicher Digest: "3 Produkte heute verbrauchen, 2 fast leer"
- Notification-Preferences in Settings

**Lösung (v1.x):**
- PWA Push Notifications (Web Push API)
- Konfigurierbar: täglich, wöchentlich, nur kritisch

---

### 8. Import & Onboarding (v1.0.0)

**Problem:** Time to Value. Menschen springen ab wenn die erste Session
länger als 5 Minuten dauert ohne Erfolgserlebnis.

**Lösung:**
- Geführtes Onboarding: "Scanne 5 Produkte aus deinem Kühlschrank"
- Starter-Datensätze (Seed Data existiert bereits)
- CSV Import (Produktname, Barcode, Menge, Lagerort, MHD)
- Demo-Modus: Vorgefüllte Daten zum Ausprobieren

**Lösung (v1.x):**
- Grocy-Import (SQLite-DB → StoreStash Migration)
- Open Food Facts gestütztes Bulk-Onboarding

---

## Metriken & Erfolgskriterien

| Metrik | Ziel | Messung |
|---|---|---|
| Time to First Product | < 60 Sekunden | Onboarding bis erster Scan |
| Quick Consume Speed | < 2 Sekunden | Tap bis Toast |
| Wiederkehrender Einkauf | ≤ 3 Taps | Re-Add Flow |
| Datenqualität | < 5% Duplikate | Alias + Merge Nutzung |
| MHD-Compliance | > 80% verbraucht vor Ablauf | Lebensmittelrettungs-Score |

---

## Was StoreStash NICHT ist

- **Kein ERP** — Keine Lieferketten, keine Bestellverwaltung, keine Rechnungen
- **Kein Rezept-Manager** — Rezepte sind Verknüpfungen, kein Kernfeature
- **Kein Social Network** — Keine öffentlichen Profile, kein Sharing
- **Kein Cloud-Service** — Self-Hosted first, immer und überall

---

*"Die beste Inventar-App ist die, die man tatsächlich benutzt."*
