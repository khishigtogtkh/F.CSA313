# Лаборатори 12 — Загварт суурилсан тест ба мини model checker

- **Овог нэр** — С.Хишигтогтох
- **Оюутны код** — B232270806

`java -version`

```text
openjdk version "17.0.21.1" 2026-11-17
OpenJDK Runtime Environment (build 17.0.21.1+2-1-24.04.1-Ubuntu)
OpenJDK 64-Bit Server VM (build 17.0.21.1+2-1-24.04.1-Ubuntu, mixed mode, sharing)
```

`mvn -version`

```text
Apache Maven 3.9.10 (5f519b97e944483d878815739f519b2eade0a91d)
Maven home: /mnt/c/Program Files/apache-maven-3.9.10
Java version: 17.0.21.1, vendor: Ubuntu, runtime: /usr/lib/jvm/java-17-openjdk-amd64
Default locale: en, platform encoding: UTF-8
OS name: "linux", version: "6.18.58.1-microsoft-standard-wsl2", arch: "amd64", family: "unix"
```

## A. Төлөвийн машин

```mermaid
stateDiagram-v2
    [*] --> IDLE : new GumballMachine(n) [n > 0]
    [*] --> SOLD_OUT : new GumballMachine(n) [n == 0]

    IDLE --> READY : insertCoin / зоос авна, true
    IDLE --> IDLE : ejectCoin / үл тоомсорлоно, false
    IDLE --> IDLE : turnCrank / үл тоомсорлоно, false
    IDLE --> IDLE : refill(n) [n > 0] / n ширхэг нэмнэ, true

    READY --> READY : insertCoin / илүү зоосыг буцаана, false
    READY --> IDLE : ejectCoin / зоосыг буцаана, true
    READY --> IDLE : turnCrank [gumballs > 1] / зоос авч, бохь гаргана, true
    READY --> SOLD_OUT : turnCrank [gumballs == 1] / зоос авч, сүүлийн бохийг гаргана, true
    READY --> READY : refill(n) [n > 0] / n ширхэг нэмнэ, true

    SOLD_OUT --> SOLD_OUT : insertCoin / зоосыг шууд буцаана, false
    SOLD_OUT --> SOLD_OUT : ejectCoin / үл тоомсорлоно, false
    SOLD_OUT --> SOLD_OUT : turnCrank / үл тоомсорлоно, false
    SOLD_OUT --> IDLE : refill(n) [n > 0] / n ширхэг нэмнэ, true
```

## B. Шилжилтийн тестүүд

| № | Эх төлөв | Үйлдэл | Guard | Очих төлөв | Тестийн метод |
|---:|---|---|---|---|---|
| 1 | Эхлэл | `new GumballMachine(n)` | `n > 0` | IDLE | `startsIdleWithStock` |
| 2 | Эхлэл | `new GumballMachine(n)` | `n == 0` | SOLD_OUT | `startsSoldOutWithoutStock` |
| 3 | IDLE | `insertCoin` | — | READY | `idleInsertCoinBecomesReady` |
| 4 | IDLE | `ejectCoin` | — | IDLE | `idleEjectCoinIsIgnored` |
| 5 | IDLE | `turnCrank` | — | IDLE | `idleTurnCrankIsIgnored` |
| 6 | IDLE | `refill(n)` | `n > 0` | IDLE | `idleRefillAddsStock` |
| 7 | READY | `insertCoin` | — | READY | `readyInsertCoinRejectsExtraCoin` |
| 8 | READY | `ejectCoin` | — | IDLE | `readyEjectCoinBecomesIdle` |
| 9 | READY | `turnCrank` | `gumballs > 1` | IDLE | `readyTurnCrankWithStockLeftBecomesIdle` |
| 10 | READY | `turnCrank` | `gumballs == 1` | SOLD_OUT | `readyTurnCrankWithLastGumballSellsOut` |
| 11 | READY | `refill(n)` | `n > 0` | READY | `readyRefillAddsStock` |
| 12 | SOLD_OUT | `insertCoin` | — | SOLD_OUT | `soldOutInsertCoinRejectsCoin` |
| 13 | SOLD_OUT | `ejectCoin` | — | SOLD_OUT | `soldOutEjectCoinIsIgnored` |
| 14 | SOLD_OUT | `turnCrank` | — | SOLD_OUT | `soldOutTurnCrankIsIgnored` |
| 15 | SOLD_OUT | `refill(n)` | `n > 0` | IDLE | `soldOutRefillBecomesIdle` |

Бүх төлөвт `refill(n <= 0)` нь `false` буцааж, машины төлөв болон тоолуурыг хэвээр үлдээнэ.

`mvn clean test` ажиллуулахад **Tests run: 15, Failures: 0, Errors: 0, Skipped: 0** гарсан ([бүтэн гаралт](results/mvn-test-B.txt)). Тестүүд эхлэлийн хоёр нөхцөл болон загварын 13 шилжилтийн очих төлөв, буцах утга, үлдэгдэл, гаргасан бохины тоог сонгосон оролтоор баталгаажуулсан. Энэ хамралтаар үйлдлийн бүх дараалал болон `hasCoin` зэрэг тусад нь шалгаагүй талбарын инвариантыг батлах боломжгүй.

## C. Хязгаарлагдмал гүнтэй шалгагч

`ExplorerTest` нь `insertCoin`, `ejectCoin`, `turnCrank`, `refill(2)` үйлдлээр үүсэх дарааллуудыг гүн 0-ээс 5 хүртэл өсгөж шалгасан. Дараалал бүрийг 0, 1, 3 бохьтой шинэ машинаас тоглуулж, төгсгөлд дараах гурван инвариантыг шалгасан.

- **I1** — `gumballs >= 0`.
- **I2** — `state == SOLD_OUT` байх нь `gumballs == 0` байхтай адил.
- **I3** — `hasCoin == true` байх нь `state == READY` байхтай адил.

`3 × (1 + 4 + 16 + 64 + 256 + 1024) = 4095` гүйцэтгэлийн **196** нь зөрчилтэй гарч, JUnit-ийн assertion дээр тест унасан ([checker-bug.txt](results/checker-bug.txt)). Хамгийн богино сөрөг жишээ нь **эхэнд 1 бохьтой үед `insertCoin → turnCrank`**. Машин `SOLD_OUT` төлөвт орсон ч `hasCoin` үнэн хэвээр үлдсэн тул **I3** зөрчигдсөн.

B хэсгийн `readyTurnCrankWithLastGumballSellsOut` тест яг энэ дарааллыг гүйцэтгэсэн. Түүний шалгасан буцах утга `true`, төлөв `SOLD_OUT`, үлдэгдэл 0, гаргасан бохь 1 бүгд зөв байсан. Зөрчилтэй `hasCoin` талбарыг тэр тестийн assertion шалгаагүй.

## D. Регресс тест ба засвар

`dispensingLastGumballClearsCoin` регресс тест нь нэг бохьтой машинаас дээрх хоёр үйлдлийг тоглуулж, `SOLD_OUT` төлөвт `hasCoin()` худал байхыг шалгасан. Засварын өмнө **Tests run: 16, Failures: 1, Errors: 0, Skipped: 0** гарч, уг assertion `expected: <false> but was: <true>` гэж унасан ([mvn-test-regression-red.txt](results/mvn-test-regression-red.txt)).

Засвар нь амжилттай `turnCrank()` хийсний дараа зоосны төлөвийг хоёр салаанд хоёуланд нь цэвэрлэдэг.

```diff
         gumballs--;
         dispensed++;
+        hasCoin = false;
         if (gumballs > 0) {
-            hasCoin = false;
             state = State.IDLE;
```

| Засварын дараах ажиллуулалт | Үр дүн |
|---|---|
| `mvn test -Dtest=ExplorerTest` | **4095 гүйцэтгэл, 0 зөрчил**, 1 тест амжилттай ([checker-clean.txt](results/checker-clean.txt)) |
| `mvn clean test` | **Tests run: 17, Failures: 0, Errors: 0, Skipped: 0**, регресс тест мөн амжилттай ([mvn-test-final.txt](results/mvn-test-final.txt)) |

Гүн 5 хүртэл зөрчилгүй гэдэг нь сонгосон гурван эхлэл, дөрвөн үйлдлийн хүрээнд I1–I3 үнэн байсныг батална. Гүн 6 ба түүнээс урт дараалал, өөр эхний үлдэгдэл болон `refill(2)`-оос бусад дүүргэлтийн утгын талаар энэ хайлтаар дүгнэх боломжгүй.

## Дүгнэлт

FSM загвараас тест гаргахад guard бүр болон үл тоомсорлох үйлдэл бүрийг тусад нь шалгаж чадсан. Шилжилтийн тестүүд нь сонгосон оролтод буцах утга, очих төлөв, бохины тоолуурыг баталгаажуулсан. Инвариант шалгагч нь үйлдлүүдийг дараалуулж тоглуулаад машины дотоод утгууд төлөвтэйгээ нийцэж байгаа эсэхийг шалгасан. Гүнийг багаас нь өсгөснөөр сүүлийн бохь зарагдах үеийн зоосны алдааг хамгийн богино дарааллаар харуулсан. Тэр дарааллыг регресс тестэд ашигласнаар засварын үр дүнг дараагийн ажиллуулалт бүрд шалгах боломжтой болсон. TLA+ дээр эхний төлөв, шилжилт, инвариантыг формаль тодорхойлж, TLC-ээр төгсгөлөг загварын хүрч болох төлөвүүдийг автоматаар шалгуулж болно. Ингэснээр лабын C хэсгийн гар бичсэн хайлтыг илүү том төлөвийн загварт хэрэглэж, зөрчил гарсан төлөвт хүрэх мөрийг авах боломжтой. [TLC-ийн тайлбар](https://learning.tlapl.us/intro/platform/)

## Дахин ажиллуулах

Java 17 болон Maven ашиглан репозиторийн `lab12-fsm/` хавтаснаас ажиллуулна.

```bash
mvn clean test
```

Тест, checker болон тайлан боловсруулахад AI тусламж ашигласан. `results/` дэх файлуудыг үе тус бүрийн бодит Maven ажиллуулалтаар гаргасан.
