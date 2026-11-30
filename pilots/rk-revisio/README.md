# RK-revisio · vaihe 1

Synteettinen Joh. 3:16 -läpimeno (RK-DEMO-001). Aja `python pilot.py generated` ja testit komennolla `python -m unittest -v test_pilot`. PDF vaatii ReportLabin. Tuloksissa ovat PDF, pakattu SQLite-varmuuskopio sekä lukijoiden JSON-, gzip- ja HTML-testitiedostot. Ohjelmassa ei ole yhteyttä postilaatikkoon. Pilottiin sisältyy rajattu suomen kielen ja viitteen tunnistus. Tuntematon tai epäselvä viite pysäytetään.

**OneWay.** File → Custom Modules → moduulitunnus RKRPILOT → lisää RKRPILOT.html → Compile/Install. Avaa Joh 3:16 ja valitse Vs1-alueella RKRPILOT. Käytössä on olemassa oleva jaeindeksointi ja Custom Modules -poisto. OMF-tietue on lisäksi mukana siirrettävänä testivientinä.

**Parallel Bible Reader 1.30.** Aja haaran juuresta `python -m http.server 8765 --bind 127.0.0.1`, avaa `http://127.0.0.1:8765/releases/v1.30/#JHN.3.16`. Valitse Reading Appearance → RK-revisio → avaa JHN.rk-revision-demo.json.gz tai vastaava .json → salli Text 4 -valinta → valitse RK-revision notes. Asetuksen poisto palauttaa edellisen Text 4 -valinnan. Valinta ja tuonti ovat tilapäisiä ja sallittuja loopbackissa vain nimenomaiselle synteettiselle malliriville. Muut laitteet ja julkinen sivusto tarvitsevat erikseen todennetun palveluroolin ja yksityisen jakelureitin. `test_reader.py` on käyttöliittymän automaatiotesti paikalliselle kopiolle.

## Käyttöönoton tarkistuslista

- [ ] Varmista itsenäisesti RK-tilin luku, luonnoksen tekeminen, lähetysoikeus ja yksityinen Dot-hyväksyntä. Rajaa alkujoukko pilottilappuun ja sovittuun käyttöönottopäivään.
- [ ] Nimeä vastuuhenkilö ja sijainen. Hyväksy roolit, säilytysaika, tietojen käsittelyä koskeva tiedote, kontakti- ja korjaus-/poistoreitti.
- [ ] Sido hyväksyntä todennettuun käyttäjään, viimeksi näytettyyn luonnosversioon ja sisältötiivisteeseen. Pidä yhteystiedot erillään ja yksilöi saapunut viesti suhteessa postilaatikkoon.
- [ ] Varmenna käännöskohtainen jaekartta myös poikkeavalla jaenumeroinnilla. Tallenna vientitilat erikseen, uusi puuttunut vienti ja testaa sovellusten näkymät eristetyssä profiilissa.
- [ ] Lisää lähteillä perusteltu tekoälyanalyysi. Kokeile vastauskelpoisuuden ja revisioarvon luokittelua. Varmenna, että etenkin vahvat parannusehdotukset ja epävarmat lähteet päätyvät toimitukselle. Pilottikoodi luokittelee rajatulla säännöllä.
- [ ] Vahvista koosteen kaksi vastaanottajaa ja kummankin pääsy pakattuun kantavarmuuskopioon. Testaa palautus, Suomen ajan kuukausiraja, lähetysloki, kertalähetys ja pysäytyskytkin. Ota käyttöön vasta hyväksynnän jälkeen.
