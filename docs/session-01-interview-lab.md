# CI/CD + Kubernetes Lab • Session 1 után

Sorrend: eredeti 1 → 1A–1E → eredeti következő befejezetlen mérföldkő. A lab mai állapotát használd, a kész deploymentet ne ismételd. Öt külön alkalom, összesen 155 perc. Ha csak 15 perced van, az első kérdés, egy konkrét példa és az angol válasz elég.

## Indító prompt a tanulós chathez

> Vezesd végig velem ezt a modult. A bemásolt haladás alapján az első nyitott alkalommal kezdj, alapból 1A-val. Magyarul taníts, angolul interjúztass. Egyszerre egy kérdést tegyél fel, várd meg a válaszom. Először én próbálkozom. Ha elakadok, adj egy támpontot, majd szükség esetén magyarázd el C#-os párhuzammal. Minden gyakorlat előtt mondd el a célját. WSL Bash-ben én futtatom a parancsokat. Csak helyi, olvasási műveleteket kérj. Ne deployolj, ne pusholj. A konkrét működést ellenőrizd a forrásból. Ha nincs hozzáférésed, kérj kis, anonimizált kivonatot vagy maradj a lab példájánál. Belső kódot, azonosítót, titkot ne kérj. A megvalósított, a kipróbált és a tervezett elemeket különítsd el. A megoldókulcsot csak a válaszom után használd. A végén adj javított, természetes angol választ, egy visszakérdezést és másolható állapotmentést. Ne kezdj új alkalmat automatikusan.

## Közös gyakorlófeladat

Egy fejlesztő azt kéri, hogy a FastAPI szolgáltatás verziója legyen lekérdezhető, és a rendszer jelezze, ha a várt verzió helyett másik fut. A labban már van verzióvégpont. Használd visszamenőleges esettanulmányként. Minden alkalom ugyanazt a példát vizsgálja más nézőpontból.

A repó gyökerében válassz egyetlen parancsot az adott kérdéshez. Megosztás előtt ellenőrizd a kimenetet.

~~~bash
git log -15 --oneline
git grep -n -E '/version|/health' -- '*.py'
git ls-files .github/workflows
git grep -n -E 'smoke|rollback|rollout|/health|/version' -- .github/workflows
~~~

## 1A • Baseline és csapatok támogatása • 25 perc • Erste, RecruIT

**Első kérdés:** Egy új csapat holnap kipróbálná a coding agentet ebben a repóban. Mit tennél az első közös órában, és mit hagynál későbbre?

1. Válassz egy valódi súrlódást a verziófeladatban. Írj három elfogadási feltételt.
2. Ossz szét négy elemet: szervezeti szabály, helyi projektismeret, újrahasználható skill, kikényszerített ellenőrzés. Magyarázd el, mi történik frissítéskor a csapat saját fájljaival.
3. A mentor játsszon szkeptikus seniort: „Már van CI-unk. Miért kell még egy skill?” Tarts kétperces bemutatót.
4. English: “What did you personally build, and how do you know people actually used it?”

**Önellenőrzés:** a skill a munkamenetet segíti, a CI az eredményt ellenőrzi. Az útmutató önmagában nem hozzáférési korlát. A workshop közönsége, az érintett repók és a rendszeres használók három külön adat. Egy csapat visszajelzése alapján mondj egy konkrét változtatást, vagy mondd el, mit kérdeznél meg tőlük.

## 1B • Runner és agent loop • 35 perc • EPAM, TOPdesk

**Első kérdés:** Mi történik a jóváhagyott specifikációtól az első fájlolvasásig? Ki dönt, és ki hajtja végre a műveletet?

1. Rajzold fel a teljes utat a draft PR-ig. Jelöld a modell, harness, saját Python-kód, CI és ember felelősségét. Külön térj ki a tool call eredményének visszaadására.
2. Válassz egy Python-függvényt. Magyarázd el sorról sorra, majd nevezd meg a hibautat és a hozzá tartozó tesztet.
3. A folyamat megszakad közvetlenül a PR létrehozása után, mentés előtt. Hogyan deríted ki újraindításkor, hogy mi teljesült? Mit lehet újrapróbálni?
4. English: “Why did you build a runner instead of just using Claude Code interactively?”

**Önellenőrzés:** a modell műveletet kér, a futtató ellenőriz és végrehajt. Tudd megmutatni, ki pushol. Egy lehetséges fejlesztés a stabil feladatazonosító, a távoli PR ellenőrzése és az állapot egyeztetése új próbálkozás előtt. Csak akkor állítsd, hogy működik, ha igazoltad. A modell beszélgetési kontextusa különbözik a tartós futásállapottól.

## 1C • Biztonság és incidens • 30 perc • Erste, EPAM

**Első kérdés:** a repóban egy utasítás környezeti változók megosztását kéri hibakereséshez. Mi akadályozza meg ezt akkor is, ha a modell követné?

1. Készíts jogosultsági táblát a kódolás, tesztelés, PR-nyitás és jóváhagyás lépéseire. Hol kell írási jog? Mi kerül a naplóba?
2. Mi a különbség a worktree, a hook és az izolált végrehajtás között? Melyik védelem létezik ma, és mi hiányzik?
3. Szimuláció szóban: gyanús adat került a trace-be. Mit állítasz le, kit értesítesz, mit őrzöl meg, hogyan döntesz az újraindításról?
4. English: “What would you change before allowing this workflow in a bank?”

**Önellenőrzés:** a worktree fájlokat különít el. A folyamat hozzáférését külön kell korlátozni. Beszélj minimális jogosultságról, a publikáló lépés elkülönítéséről, kimenő kapcsolatok korlátozásáról és naplószűrésről. Incidensnél kövesd a belső eljárást, vond be a biztonsági felelőst, korlátozd a hozzáférést, őrizd meg a bizonyítékot, intézkedj az érintett titkok visszavonásáról. A helyreállítás után vizsgáld a kiváltó okot.

## 1D • Evals, költség és minőség • 35 perc • mind a négy

**Első kérdés:** egy új skill 30%-kal kevesebb tokent használ. Bevezetnéd?

1. Tervezd meg ugyanazon feladatok páros összehasonlítását. Rögzítsd a kezdő commitot, modellt, keretet, teszteket és értékelési szabályokat. Egyetlen dolgot változtass.
2. Kitalált adatok, kizárólag gyakorláshoz: A esetén 10 próbából 8 elfogadott, 40 euró összköltség, 80 perc teljes review. B esetén 10-ből 6 elfogadott, 33 euró és 90 perc. Számold ki az elfogadási arányt, költséget és review-időt elfogadott változtatásonként.
3. A végpont 200-at ad, de rossz verzióval. Mit fog meg a jelenlegi lab? Bizonyítsd a workflow alapján. Mi történik, ha az agent a tesztet is gyengíti?
4. English: “What evidence would convince you to roll this out to more teams?”

**Önellenőrzés:** A 80%, 5 euró, 10 perc. B 60%, 5,50 euró, 15 perc. Az olcsóbb futás itt több költséget jelent elfogadott eredményenként. Kis mintából ne ígérj megtérülést. Mérj újramunkát, hibákat és fejlesztői visszajelzést is. A saját replay funkció kipróbálása külön állítás a bizonyított produktivitásjavulástól.

## 1E • Angol próbainterjú • 30 perc

90 másodperc bemutatkozás, majd négy kör. A mentor minden válasz után kérjen konkrét ellenpéldát vagy bizonyítékot. Az első próbát ne szakítsa félbe nyelvtani javítással.

- Erste: “How would you introduce coding agents across teams with different risk profiles?” Következő: ki engedélyezi a pilot bővítését?
- RecruIT: “What would you put in shared instructions and what should each team own?” Következő: hogyan mérnéd a kontextus rövidítésének hatását?
- EPAM: “Walk me through a failed agent run. What did you change?” Következő: hogyan adnád át az ügyfélnek a hibakeresést?
- TOPdesk: “How would you modernize a legacy integration with weak test coverage?” Következő: melyik viselkedést rögzítenéd először karakterizációs teszttel?

**Értékelés:** válaszonként 1 pont jár mindegyikre: konkrét helyzet, saját döntés, technikai indok, bizonyíték vagy világosan megnevezett korlát. A leggyengébb választ mondd el újra 60 másodpercben.

## Opcionális 20 perces blokkok

- MCP: ugyanaz a verziólekérdezés CLI-val, REST-tel és MCP-eszközként. Melyiket választanád, milyen inputot és hibát kapna a kliens?
- CI/CD és Python: tervezz egyetlen feladatot fogadó parancsot. Mi a bemenete, mik az exit code-ok, mi a pipeline dolga? Ez terv, ne feltételezz meglévő támogatást.
- Bevezetés: 30 napos pilot két csapattal. Adj kiinduló mérést, leállítási feltételt, támogatási csatornát és egy közösen fenntartott skillt.
- LLM és backend: magyarázd el, mi marad ki kontextustömörítéskor, és mely tényeket olvasnád újra a repóból. Hogyan teszteled az API-szerződés változatlanságát?

## Állapotmentés a következő chathez

~~~text
Kész: —
Következő: 1A
Időkeret: 25 perc
Önállóan elmagyaráztam:
Forrásból igazoltam:
Még csak terv:
Újrakérdezendő angol kérdés:
Eredeti lab folytatási pontja:
~~~

1E után az elmentett eredeti ponthoz térj vissza. Ha nincs feljegyezve, először a git előzményekből és a tanuló visszajelzéséből állapítsd meg, mi készült már el.
