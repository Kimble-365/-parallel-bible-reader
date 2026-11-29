# RK-revisio · synteettinen pilotti

Avaa tämän haaran v1.30, valitse **Reading appearance → RK-revisio** ja tuo
toimituksen paikallisesti toimittama `parallel.json`. Valitse **Text 4 →
RK-revision notes** ja avaa **Joh. 3:16**. Synteettisessä esimerkissä näkyy
tapaus RK-0001. Asetuksen poistaminen tyhjentää moduulin ja palauttaa aiemman
Text 4 -valinnan. Uusi moduuli tuodaan korvaamalla vanha samalla tiedostovalitsimella.

Tämän käyttöliittymän pilottioikeus perustuu toimituksen jakaman tiedoston
hallintaan. Jaettu verkkokäyttö edellyttää todennettua palvelua, joka tarkistaa
toimituksen myöntämän oikeuden. Tiedoston sisältö elää välilehden muistissa.
Pidä tiedostot verkkopalvelimen juuren ja Gitin ulkopuolella.

[Tyhjä pakettipohja](fixtures/rk-revision-notes.empty.json) käyttää lukijan
kirjakoodeja ja jaerivejä muodossa `[luku, jae, toimitushuomio]`.
Vie rekisteristä vain vahvistetut ja vientiin hyväksytyt huomiot. Demoaineisto
syntyy OneWayn vastaavan kehityshaaran `tools/rk-revisio/pilot.py`-komennolla.
