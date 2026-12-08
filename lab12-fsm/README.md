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

Аль ч төлөвт `refill(n)`-д 0 эсвэл сөрөг тоо өгвөл `false` буцна. Төлөв, бохины тоо хэвээр байна.

`mvn clean test`-ийн дүн **Tests run: 15, Failures: 0, Errors: 0, Skipped: 0** гэж гарсан. Хоёр эхлэл, 13 шилжилтийг тус тусад нь шалгахад шинэ төлөв, буцах утга, үлдсэн болон гарсан бохины тоо хүлээсэнтэй таарсан. Үйлдлүүдийг өөрөөр дараалуулахад юу болох, `hasCoin` зөв утгатай үлдсэн эсэхийг энэ багц шалгаагүй. [Бүтэн гаралт](results/mvn-test-B.txt)

## C. Хязгаарлагдмал гүнтэй шалгагч

`ExplorerTest` эхлээд хоосон дарааллыг, дараа нь нэг үйлдэлтэй дарааллыг шалгана. Ингээд `insertCoin`, `ejectCoin`, `turnCrank`, `refill(2)`-оос үүсэх тав хүртэлх үйлдэлтэй бүх дарааллыг авна. Дараалал бүрийг 0, 1, 3 бохьтой шинэ машинууд дээр ажиллуулаад эцэст нь дараах гурван нөхцөлийг шалгана.

- **I1** — Үлдсэн бохины тоо сөрөг байж болохгүй.
- **I2** — Бохь дууссан үед л машин `SOLD_OUT` төлөвт байна.
- **I3** — Машин `READY` төлөвт байгаа үед л `hasCoin` үнэн байна.

`3 × (1 + 4 + 16 + 64 + 256 + 1024) = 4095` гүйцэтгэлээс **196** нь зөрчилтэй гарсан тул тест унасан. Хамгийн богино жишээ нь **1 бохьтой машинд `insertCoin → turnCrank`** хийх байв. Сүүлийн бохь гарч, машин `SOLD_OUT` болсон ч `hasCoin` үнэн хэвээр байсан нь **I3**-ыг зөрчсөн. [Checker-ийн гаралт](results/checker-bug.txt)

B хэсгийн `readyTurnCrankWithLastGumballSellsOut` тестэд яг энэ хоёр үйлдэл бий. `turnCrank()` нь `true` буцаасан, төлөв `SOLD_OUT` болсон, нэг бохь гарсан, үлдэгдэл 0 болсон. Тестийн шалгасан утгууд бүгд зөв байсан учраас `hasCoin`-ийн алдаа илрээгүй.

## D. Регресс тест ба засвар

`dispensingLastGumballClearsCoin` тестээр дээрх жишээг давтаад `SOLD_OUT` болсон хойно `hasCoin()`-ийг шалгасан. Засварын өмнө **Tests run: 16, Failures: 1, Errors: 0, Skipped: 0** гарсан. Унасан ганц тест нь энэ регресс тест бөгөөд `false` хүлээж байхад `true` авсан. [Засварын өмнөх тестийн гаралт](results/mvn-test-regression-red.txt)

Бохь гарсны дараа зоосыг авсан гэж үзнэ. Тиймээс `hasCoin = false` мөрийг үлдэгдэл шалгах `if`-ийн өмнө байрлуулсан.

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

Засварын дараа дээрх гурван эхлэл, дөрвөн үйлдлээр тав хүртэл алхахад I1–I3 зөрчигдөөгүй. Зургаан үйлдэлтэй дараалал, өөр эхний үлдэгдэл, `refill(3)` зэрэг тохиолдол энэ шалгалтын хүрээнээс гадуур үлдсэн.

## Дүгнэлт

Диаграмын сумаар тестээ жагсаахад аль шилжилтэд тест дутуу байгааг харахад амар байсан. Сүүлийн бохь зарагдах тест амжилттай гарсан ч тэр тест зоосны утгыг шалгаагүй байв. Харин checker `SOLD_OUT` төлөвт зоос үлдсэнийг I3-аар илрүүлсэн. Хоёр үйлдэлтэй жишээ гарсан учраас алдааг давтаж үзэхэд урт бэлтгэл хэрэггүй байлаа. Тэр хоёр үйлдлийг регресс тестэд оруулснаар ижил алдаа буцаж гарвал дараагийн тестээр мэдэх боломжтой болсон. TLA+ дээр машины эхлэх төлөв, үйлдэл, инвариантуудыг загвар дотроо тодорхойлж болно. TLC нь тэр төгсгөлөг загварын хүрч болох төлөвүүдийг шалгаж, алдаа гарсан бол түүнд хүргэсэн дарааллыг харуулдаг тул C хэсгийн гар бичсэн хайлтыг өргөжүүлж өгнө. [TLC-ийн тайлбар](https://learning.tlapl.us/intro/platform/)

## Дахин ажиллуулах

Java 17 болон Maven ашиглан репозиторийн `lab12-fsm/` хавтаснаас ажиллуулна.

```bash
mvn clean test
```

Тест, checker болон тайлан боловсруулахад AI тусламж ашигласан. `results/` дэх файлуудыг үе тус бүрийн бодит Maven ажиллуулалтаар гаргасан.
