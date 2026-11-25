---
id: req-034
type: requirement
title: Toute réponse HTTP porte les en-têtes de sécurité
status: active
template_version: 1
kind: non-functional
provenance: null
slice: null
opportunities: []
features: [ftr-018]
replaces: null
adrs: []
---

# req-034 · Toute réponse HTTP porte les en-têtes de sécurité

## Requirement

Le système doit poser les en-têtes HTTP de sécurité obligatoires de l'entreprise sur toute réponse du back end et du front.

## Catégorie

sécurité

## Seuil

100 % des réponses portent `Content-Security-Policy: default-src 'self'`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY` et `Strict-Transport-Security: max-age=31536000; includeSubDomains`, et 100 % des réponses qui portent des données sensibles portent `Cache-Control: no-store` `[document]` (`ck:7-securite#7-4-securite-backend-java/securite-http-en-tetes-obligatoires@265a822`).

## Vérification

Test automatisé qui appelle chaque route de l'API et le front servi par CloudFront et vérifie les en-têtes ; le développeur le lance à chaque version.
