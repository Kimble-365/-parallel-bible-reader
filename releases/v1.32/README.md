# Afrikan ja Kaakkois-Aasian raamatuntekstit · Parallel Bible Reader 1.32

Ensimmäinen kierros kattaa Länsi-, Itä-, Pohjois- ja eteläisen Afrikan. Toinen kierros laajentaa Kaakkois-Aasian valikoimaa thain ja indonesian aineistoilla. Alla olevat määrät on laskettu eBible.orgin jaetiedostoista. Alueet ohjaavat hankintaa. Hakemiston maasuodattimet kuvaavat kunkin painoksen kielialuetta.

| Alue | 1.32:n moduuli | Kirjoja | Jakerivejä | Julkaisuehto ja lähde |
| --- | --- | ---: | ---: | --- |
| Länsi-Afrikka | Joruba, Open Yoruba Contemporary Bible | 66 | 31 087 | [CC BY-SA 4.0 · Biblica](https://ebible.org/yor/copyright.htm) |
| Länsi-Afrikka | Hausa, Sabon Rai Don Kowa | 66 | 31 087 | [CC BY-SA 4.0 · Biblica](https://ebible.org/hausa/copyright.htm) |
| Itä-Afrikka | Swahili, Maandiko Matakatifu 2024 | 66 | 31 103 | [CC BY-SA 4.0 · Biblica](https://ebible.org/swhonmm/copyright.htm) |
| Pohjois-Afrikka | Bohairilainen kopti, Hornerin Uuden testamentin lähdeteksti | 27 | 7 956 | [Public Domain · eBible.org](https://ebible.org/copbhc/copyright.htm) |
| Eteläinen Afrikka | Chichewa (njandža), Open Contemporary Chichewa | 66 | 31 104 | [CC BY-SA 4.0 · Biblica](https://ebible.org/nya/copyright.htm) |
| Eteläinen Afrikka | Etelä-Afrikan setswana, Markus, käännösluonnos | 1 | 678 | [Public Domain · eBible.org](https://ebible.org/tsnsa/copyright.htm) |
| Kaakkois-Aasia | Thai Freedom Bible, käännösluonnos | 66 | 31 098 | [Public Domain · eBible.org](https://ebible.org/thafb/copyright.htm) |
| Kaakkois-Aasia | Indonesia, Terjemahan Sederhana Indonesia, eBible-aineisto | 48 | 20 648 | [CC BY-SA 4.0 · Albata ja Pioneer Bible Translators International](https://ebible.org/ind/copyright.htm) |

Lukijan aiemmista painoksista Pohjois-Afrikan lukupolkuun sopii standardiarabian Van Dyck. Kaakkois-Aasiassa nykyinen valikoima kattaa myös burman, vietnamin, tagalogin ja cebuanon. Kopti tuo mukaan Egyptin historiallisen kirkkokielen. Indonesian aineistossa on 27 Uuden testamentin ja 21 Vanhan testamentin kirjaa. Aineiston otsikko ja englanninkielinen kuvaus antavat eri painosnumerot, joten lukija käyttää eBible-lähteeseen sidottua nimeä.

## Lukeminen

Avaa version 1.32 kielihakemisto **Languages**-valikosta. Valitse tekstit suoraan lukupaikkoihin tai käytä hakemistossa suodattimia **Continent**, **Country**, **Language** ja **Script**. Vertaa eri jaejärjestelmiä **Independent source references** -näkymässä. Lukija käyttää eBible.orgin VPL-viennin jaenumeroita. Koptin ja thain alkuperäiset kirjoitusjärjestelmät säilyvät. Thain sanavälittömään hakuun sopii **Contains**. **Save selected texts** tallentaa lukupaikkoihin valitut aineistot selaimeen.

## Seuraavat hankinnat

1. **Länsi-Afrikka.** Selvitä igbon ja akanin avoimet painokset. Tarkista erityisesti joruban sävelmerkit ja hausan erikoismerkit rinnakkaisvertailussa.
2. **Itä-Afrikka.** Kartoita amhara, oromo ja somali. Tallenna painoskohtainen kaanon, jaejärjestelmä ja jakeluoikeus. Tarkista etiopialaisen kirjoituksen näyttö ja haku.
3. **Pohjois-Afrikka.** Kartoita tamazightin kielimuodot ja egyptinarabian julkaisut. Käytä kullekin painokselle lähteen omaa kirjoitusta ja kielitunnistetta. Tarkista arabian oikealta vasemmalle luettava teksti rinnakkaisnäkymässä.
4. **Eteläinen Afrikka.** Selvitä zulun, xhosan, afrikaansin ja shonan jakelukelpoiset painokset sekä laajempi setswanan lähde. Ilmaise osittaisten tekstien kattavuus kirjoittain.
5. **Kaakkois-Aasia.** Selvitä khmerin, laon, malaijin ja alueellisten kielten painokset. Tarkista thain ja khmerin rivittyminen sekä diakriittien ja yhdistelmämerkkien säilyminen. Kytke äänite tekstipainokseen vasta, kun painosvastaavuus on varmistettu.

Jokaisesta uudesta painoksesta tallennetaan lähdeversio, tarkistussumma, lisenssi, tekijätiedot, kirja- ja lukukattavuus sekä lähteen jaetunnisteet. VPL-vienti sisältää jaetekstin. Otsikot, alaviitteet ja muut lähdejulkaisun lisäaineistot ovat VPL:n ulkopuolella. Kaksi tyhjää indonesian ja viisi thain lähtöriviä on kirjattu lähderaporttiin. Käännösluonnokset on merkitty tekstejä valittaessa.

Tekninen hyväksyntä kattaa lähderivien ja julkaisupakettien vertailun, lukupaikat, kielihaun, rinnakkaisnäkymän ja tallennetun tekstin lukemisen offline-tilassa. Tekstien filologinen tarkistus ja eri käännösten jaekohdistuksen tarkistus kuuluvat jatkotyöhön.

## Aineiston uudelleenrakennus

Aja projektin juuresta `python tools/build_regional_132.py /polku/vpl-arkistoihin`. Työkalu käyttää lukijan 1.31-versiota ja lähdeluettelon kahdeksaa SHA-256-tarkistussummalla sidottua ZIP-tiedostoa. Käytä rakennukseen työhakemistoa, jossa `releases/v1.32` ei vielä ole olemassa.
