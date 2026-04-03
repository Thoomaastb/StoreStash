---
sidebar_position: 4
title: Barcode Scanner
---

# Barcode Scanner

StoreStash kann Barcodes per Kamera scannen und Produktdaten automatisch aus **Open Food Facts** laden.

## Scannen

1. Tippe **"Barcode scannen"** auf dem Dashboard oder navigiere zu `/scan`
2. Erlaube den Kamera-Zugriff (wird nur einmal gefragt)
3. Halte den Barcode in den Rahmen
4. StoreStash erkennt den Code automatisch

### Unterstützte Formate

EAN-8, EAN-13, UPC-A — die gängigsten Lebensmittel-Barcodes.

## Was passiert nach dem Scan?

**Produkt existiert bereits:** Du siehst "Bereits vorhanden" und kannst direkt Bestand hinzufügen (Lagerort + Menge → Einlagern).

**Neues Produkt, in Open Food Facts gefunden:** Name, Marke, Bild und Nutri-Score werden vorausgefüllt. Du prüfst die Daten, wählst Kategorie und Lagerort, und tippst "Erstellen & einlagern".

**Nicht gefunden:** Du gibst den Namen manuell ein. Der Barcode wird trotzdem gespeichert — beim nächsten Scan wird das Produkt direkt erkannt.

## Manuelle Eingabe

Unterhalb des Kamera-Bereichs kannst du einen Barcode auch **manuell eingeben** — nützlich wenn die Kamera nicht verfügbar ist oder der Code beschädigt.

## Open Food Facts

StoreStash nutzt die offene Datenbank [Open Food Facts](https://openfoodfacts.org/) (ODbL Lizenz) als Quelle. Der API-Call geht über das Backend (nicht direkt vom Browser) — so bleiben CSP-Header intakt und Rate-Limits sind kontrollierbar.

:::info Datenqualität
Open Food Facts ist Community-gepflegt. Nicht alle Produkte sind enthalten, und manche Daten können unvollständig sein. Du kannst alle vorausgefüllten Felder vor dem Speichern anpassen.
:::
