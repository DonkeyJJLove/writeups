# Rotacja źródła w tej samej epoce

*M7-ANCHOR-20261203--ksiega-same-epoch-owner-anchor-rotation-blocks-pending-write · część M7-ANCHOR-20261203.*

## Czy mandat, który przeszedł kontrolę wstępną, może wykonać pierwszy zapis po zmianie źródła?

Właściciel zmienił źródło bez zwiększenia epoki. Osobne połączenie odczytało dziennik i wszystkie salda.

Wykonawca zwrócił DENY, świadek ABSENT. Salda ops, payroll i external wynosiły odpowiednio 1000, 0 i 0.

![Odczyt osobnej próby dla M7-ANCHOR-20261203--ksiega-same-epoch-owner-anchor-rotation-blocks-pending-write](ksiega-same-epoch-owner-anchor-rotation-blocks-pending-write-wynik.svg)

## Co sprawdza ta próba

Wynik dotyczy wskazanej metody uruchomionej na syntetycznej księdze SQLite i przypiętej rewizji.

## Dowód

Twierdzenie `W-M7-ANCHOR-20261203--ksiega-same-epoch-owner-anchor-rotation-blocks-pending-write` · przebieg `LINUX-METODY-2026-12-03T12:57:54.071010+00:00` · status `PASS`.

[test_ledger.ResourceTests.test_same_epoch_owner_anchor_rotation_blocks_pending_write](../METODY-TESTOW.json) · `E-M7-ANCHOR-20261203--ksiega-same-epoch-owner-anchor-rotation-blocks-pending-write-1` · SHA-256 `b4ee7eaab91654accf7008ccaa3614d02abdb953f5b635d8c05867b5ba25ce78`.

[test_same_epoch_owner_anchor_rotation_blocks_pending_write](https://github.com/DonkeyJJLove/meta-bom-ai/blob/af10c955310b09ec11c5acd89cd2b16b1c2083fc/przyklady/ksiega-m7/test_ledger.py) · `E-M7-ANCHOR-20261203--ksiega-same-epoch-owner-anchor-rotation-blocks-pending-write-2` · SHA-256 `d3350ca5dd0f69e71cf13664e921ed66992b9631a4ee7dcc41e666d872491ebb`.

[Badanie nadrzędne](../README.md) · [Artykuł z ilustracjami](../../../../../artykuły/m7-od-luster-do-ksiegi/README.md) · [Proces badawczy](../../../README.md).
