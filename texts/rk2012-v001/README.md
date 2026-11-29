# Raamattu Kansalle 2012 — tuontiteksti v001

Koko RK2012: 66 kirjaa ja 31 102 jaetta. [Avaa RK2012 suoraan julkisessa lukijassa](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.30/?edition=fin-rk2012&compare1=&compare2=&compare3=#GEN.2.4). Lähteen jaenumerointi säilyy; muiden käännösten kanssa yhtenevää jaejakoa ei oleteta.

RK2012 on version 1.30 julkisessa tekstivalikoimassa. Erillistä tiedoston tuontia ei tarvita. Voit myös ladata **[bible.json](bible.json)**- tai **[RK2012.import.txt](RK2012.import.txt)**-tiedoston muuhun tuontikäyttöön. Kumpikin sisältää saman jaetekstin. JSON on myös saatavilla pakattuna: [bible.json.gz](bible.json.gz).

Kapitealit näkyvät isoina kirjaimina. Gen 2:4:n puuttunut jatko on palautettu käyttäjän painetusta kirjasta tarkistaman tekstin ja kustantajan PDF:n perusteella.

## Tarkka rakenne

`rich/index.json` ja sen 66 kirjakohtaista gzip-osaa säilyttävät luonnollisen jaetekstin, kapitealijaksot, otsikkotasot, otsikoiden jaesisäiset sijainnit ja rinnakkaiskohtaviitteet. `headings.json` sisältää 15 tarkistettua otsikkoa. Indeksit ovat Unicode-koodipisteitä ja tekstialueet `[start, end)`. Kohdistukset viittaavat rich-osien tekstiin; ne eivät suoraan indeksoi isoiksi kirjaimiksi muunnettua vientiä.

Otsikot eivät sisälly tavalliseen jaetekstiin eivätkä muuta jaenumeroita. Niiden näyttöä lukijassa ei ole toteutettu tässä paketissa. `outline-limitations.json` kertoo OneWayn vanhaan otsikkokarttaan viennin rajoitukset.

## Tarkistusraja

10 kapitealijaksoa ja 15 otsikkoa on tarkistettu erikseen. 6 375 muuta kapitealisanaa on koneellisesti kohdistettu PDF:n sanoihin ja kapitealikirjasimiin; niiden tila on `source-matched`, ei `verified`. Muotoilu ja Gen 2:4:n korjaus vaikuttavat 5 405 jakeeseen. Koko PDF:n tekstikollaatio ja kaikkien otsikoiden tarkistus ovat kesken. Älä tulkitse merkinnän puuttumista todisteeksi siitä, ettei PDF:ssä ole kapitealeja.

`metadata.json` sisältää lähteet ja tarkistusrajan; `SHA256SUMS.json` tiedostojen tunnisteet. Alkuperäisiä PDF-tiedostoja tai paikallisia tiedostopolkuja ei julkaista tässä paketissa.

## Julkaisulupa

© Raamattu Kansalle ry. Käyttäjä vahvisti 29.11.2026 yhdistyksen luvan koko RK-tekstin julkaisemiseen Kimble-365/OneWay- ja Kimble-365/-parallel-bible-reader-repoissa. Tämä käyttäjän vahvistama lupa on kirjattu metatietoihin. Se ei anna yleistä avointa uudelleenkäyttölisenssiä; käännöksen oikeudet säilyvät Raamattu Kansalle ry:llä. [Kustantajan sivu](https://raamattukansalle.fi/rk-raamattu/).
