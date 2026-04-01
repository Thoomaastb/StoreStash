# StoreStash — Security Audit v0.7.2

**Datum:** 2026-04-01
**Auditor:** Automatisiert (Claude)
**Scope:** Neue Features (Sortierung, Filter, Bulk-Aktionen) + Gesamtprüfung
**Basis:** Audit v0.4.0 — alle vorherigen Fixes verifiziert

---

## Zusammenfassung

| Schweregrad | Anzahl | Status            |
|-------------|--------|-------------------|
| KRITISCH    | 0      | —                 |
| HOCH        | 1      | ⚠️ Bekannt (Auth) |
| MITTEL      | 1      | ⚠️ Neu            |
| NIEDRIG     | 2      | ℹ️ Dokumentiert   |
| BEHOBEN     | 3      | ✅ Aus v0.7.1     |

**Gesamtbewertung:** Solide. Die neuen Features fügen keine kritischen
Angriffsvektoren hinzu. Bulk-Aktionen erben das bekannte Auth-Problem
(keine Authentifizierung bis v0.10.0).

---

## Status vorheriger Findings

| ID | Finding                    | Status    |
|----|----------------------------|-----------|
| H4 | Keine Auth                 | ⚠️ Offen (v0.10.0) |
| H5 | Referenz-ID Validierung    | ✅ Gefixt (v0.4.1) |
| M4 | confirm() statt Dialog     | ⚠️ Offen |
| M5 | max_length auf Textfelder  | ✅ Gefixt (v0.4.1) |
| M6 | CSRF-Protection            | ⚠️ Offen (v0.10.0) |
| N4 | window.location statt goto | ⚠️ Offen |
| N6 | Debug-Default              | ✅ Gefixt (v0.4.1) |

---

## Neue Findings v0.7.2

### MITTEL

#### M7 — Bulk-Consume ohne Rate-Limiting
**Datei:** `frontend/src/routes/products/+page.svelte` (bulkConsume)
**Problem:** Die Bulk-Consume-Funktion iteriert über alle ausgewählten
Produkte und sendet für jedes einzeln einen API-Call. Bei 50+ Produkten
entsteht ein Burst von 100+ Requests (list + consume pro Produkt).
**Risiko:** Selbst-DoS bei großer Auswahl. Nginx Rate-Limit (30r/s)
könnte legitimate Requests blockieren.
**Mitigierung:** Frontend-Bulk ist auf sichtbare Produkte begrenzt (max
50 pro Seite). Nginx burst=20 fängt Spitzen ab.
**Empfehlung:** Backend-Bulk-Endpoint implementieren (POST /api/v1/stock/bulk-consume)
der eine Liste von IDs akzeptiert und in einer Transaktion verarbeitet.

### NIEDRIG

#### N7 — Client-seitige Sortierung statt Server-seitig
**Scope:** Produktliste Sortierung
**Problem:** Sortierung und Filterung geschieht komplett im Frontend auf
bereits geladenen Daten. Bei großen Inventaren (1000+ Produkte) werden
trotzdem alle geladen und dann clientseitig sortiert.
**Risiko:** Kein Sicherheitsrisiko, Performance-Problem bei Skalierung.
**Empfehlung:** Ab v0.8.0 serverseitige Sortierung/Paginierung ergänzen
(sort_by und order Query-Parameter auf /api/v1/products).

#### N8 — Bulk-Selection State nicht persistent
**Scope:** Bulk-Modus
**Problem:** Die Auswahl geht verloren bei Seitenwechsel oder Reload.
**Risiko:** Kein Sicherheitsrisiko, UX-Irritation.
**Empfehlung:** Akzeptabel für v0.7.x, ggf. in v0.8.0 mit sessionStorage.

---

## Positiv-Befunde

- **Sort/Filter:** Rein client-seitig, kein neuer API-Angriffspunkt ✅
- **Bulk-Consume:** Nutzt existierende consume-API, keine neue Angriffsfläche ✅
- **Keine SQL-Injection:** Sortierung geschieht nicht über Backend-Query ✅
- **XSS:** Keine neuen `{@html}` Verwendungen ✅
- **Input-Validierung:** Alle bestehenden Pydantic-Constraints greifen ✅

---

## Empfohlene Prioritäten

1. **v0.8.0** — Backend Bulk-Endpoint, serverseitige Sortierung
2. **v0.10.0** — Auth löst H4, M6 und macht Rate-Limiting per-User möglich
