# RK2012 — alkuperäiset ristiviitteet

Paketti sisältää kaikki 12 267 alkuperäistä DOCX-viiteriviä 66 kirjasta. Käyttöliittymässä on 24 905 yksilöllistä navigoitavaa kohdeväliä. Tämä ei ole semanttisesti hyväksyttyjen viitteiden määrä. Sisältötarkastus on kesken.

## Käyttö

- OneWay: valitse FINRK-teksti ja Analysis Window → X-Refs → RK2012 — alkuperäiset ristiviitteet.
- Parallel Bible Reader 1.31: valitse RK2012-teksti ja viereiseen tekstipaikkaan RK2012 — alkuperäiset ristiviitteet, tai käytä alla olevaa suoraa linkkiä. Viitteen valinta avaa myös RK2012-tekstipaikan oikeaan kirjaan. Save selected texts tallentaa viiteaineiston offline-käyttöön.

[Avaa Parallel Bible Reader](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.31/?edition=fin-rk2012&compare1=fin-rk2012-xrefs&compare2=&compare3=&layout=source#MAT.1.23).

## Sisältö ja pakkaus

Kirjakohtaiset .json.gz.b64-tiedostot sisältävät gzip-pakatut viitteet. Base64 on siirtokoodaus. Runtime lataa yhden kirjan kerrallaan, tarkistaa pakattujen tavujen SHA-256:n ja koon sekä rajoittaa puretun kirjan enintään 1 MiB:uun. Suurin nykyinen osa on 159 902 tavua purettuna. Vain kahdeksan kirjaa pidetään välimuistissa. Pakattua runtime-aineistoa on yhteensä noin 345 kt. Sama aineisto ja jaetun lukijan toteutus ovat kummassakin sovelluksessa.

sources/-hakemisto säilyttää alkuperäiset viiterivit, muotoilut, tunnisteet ja jäsennyksen epäselvyydet. review.json.gz.b64 sisältää 101 toimituksellista tapauskorttia, joista osa koskee samoja kohtia. Ehdotuksia ei ole sovellettu alkuperäiseen viitekantaan. Runtime näyttää asiaan liittyvät selitteet erillisinä. unlinked.json.gz.b64 säilyttää 66 teknisesti selvittämätöntä kohdetta/lähtöriviä ilman navigointilinkkiä. Näitä ei saa tulkita kadonneiksi alkuperäisriveiksi: kaikki alkuperäisrivit ovat tallessa.

[Word-raportti ja oudot viitteet](https://github.com/Kimble-365/TheWay/tree/main/projects/ristiviitteiden-sisaltotarkistus). Lainaus, alluusio, temaattinen yhteys ja myöhempi vastaanotto eivät ole sama suhde. Alkuperäisten luetteloiden suhteita ei hyväksytä automaattisesti pelkän jaetunnisteen perusteella.

## Lähdekoordinaatit

Viitetunnukset säilyvät RK2012:n jaossa. Moduulin tallennuskoordinaatti voi olla eri. Psalmien 58 luvussa on nimenomainen sisäinen alkuperäisen jakeen merkki: näiden avulla muunnetaan viite tallennusriviin. Koordinaattikarttaa verrattiin verkkotekstiin: 916 jaetekstiä vastasi täsmälleen; kuudessa lähderivissä on tekstin lyhentymistä/eroa. Näiden lähdetekstihavaintojen osoitteet ovat coordinate-verification.json-tiedostossa. Tämä paketti ei korjaa puuttuvia Raamatun tekstiosia. Kolmannen Johanneksen kirjeen jakeet 14–15 voivat olla samalla lähderivillä, mikä säilytetään näkyvänä katkelmayhteytenä.

Parallel Bible Readerin aiemman RK2012-paketin ISA/JER/LAM-siirtokoodeissa oli kirjaidentiteettiero: lähdemanifestin source_book-kentät osoittavat oikeat kirjat. Lukijasovitin käyttää tätä nimenomaista karttaa, ei kirjan järjestysnumeron arvausta. OneWayn alkuperäiset kirjalyhenteet säilyvät. Vanhat väärin nimetyt RK2012-offline-kopiot ohitetaan uudella sisältöavaimella, muita tekstejä ja käyttäjän muistiinpanoja ei poisteta.

RK2012-verkkotekstin täydellistä vastaavuutta lopulliseen moduuliin ei ole tämän työn perusteella hyväksytty. Muiden käännösten jaejaot eivät muunnu automaattisesti RK2012:een. OneWayn erillinen paketti toimii vain FINRK:n kanssa.

## Oikeudet

Alkuperäiset ristiviiteluettelot ovat käyttäjän toimittamia. Paketti ei sisällä Raamatun jaetekstiä. RK2012:n tekstin oikeudet ovat Raamattu Kansalle ry:llä; tämän viiteaineiston tallennus ei anna uutta yleistä tekstin käyttöoikeutta. Lähteiden ja arvioiden epävarmuudet säilytetään.
