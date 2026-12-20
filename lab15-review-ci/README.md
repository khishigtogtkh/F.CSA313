# Лаб 15 — Git workflow, PR review, CI

**Овог нэр** — С.Хишигтогтох

**Оюутны код** — B232270806

## Ажилласан орчин

```text
openjdk version "17.0.21.1" 2026-11-17
OpenJDK Runtime Environment (build 17.0.21.1+2-1-24.04.1-Ubuntu)
OpenJDK 64-Bit Server VM (build 17.0.21.1+2-1-24.04.1-Ubuntu, mixed mode, sharing)
Apache Maven 3.9.10 (5f519b97e944483d878815739f519b2eade0a91d)
Maven home: /mnt/c/Program Files/apache-maven-3.9.10
Java version: 17.0.21.1, vendor: Ubuntu, runtime: /usr/lib/jvm/java-17-openjdk-amd64
Default locale: en, platform encoding: UTF-8
OS name: "linux", version: "6.18.58.1-microsoft-standard-wsl2", arch: "amd64", family: "unix"
```

## Ажлын зорилго

Энэ лабораториор Java дээр бичсэн энгийн тооны машиныг хөгжүүлж, шинэ өөрчлөлт оруулах бүрд кодын бичиглэл, нэгжийн тест, тестийн хамралтыг автоматаар шалгах тохиргоог туршсан. Maven-ийн `verify` командаар Checkstyle, Surefire, JaCoCo гэсэн гурван шалгалтыг дарааллаар нь ажиллуулсан.

## 1. Git workflow ба CI тохиргоо

GitHub Actions-ийн тохиргоог [.github/workflows/lab15-ci.yml](../.github/workflows/lab15-ci.yml) файлд хийсэн. Эхний хувилбарт нэмэх, хасах үйлдлийн дөрвөн тест бүгд амжилттай ажилласан.

| Шалгалт | Maven үе шат | Тохируулга |
|---|---|---|
| Checkstyle | `validate` | Үндсэн код болон тестийн кодын бичиглэлийг шалгана. |
| Surefire (JUnit 5) | `test` | Бүх тест амжилттай ажиллах ёстой. |
| JaCoCo | `verify` | Кодын мөрийн хамралт 80%-иас багагүй байна. |

GitHub дээр `Main protection` ruleset идэвхжүүлж, үндсэн салбарт дараах дүрмүүдийг тохируулсан.

| Тохиргоо | Утга |
|---|---|
| Хамгаалагдсан салбар | `main` |
| Require a pull request before merging | Идэвхтэй |
| Required approvals | 0 (ганцаарчилсан ажил) |
| Require status checks to pass | `build` |
| Require branches to be up to date | Идэвхтэй |
| Block force pushes | Идэвхтэй |

Тус репод Lab16-ийн `Lab16 build` шалгалт мөн шаардлагатай. Ruleset-ийн дүрмүүдийг [GitHub-ийн тохиргооноос](https://github.com/khishigtogtkh/F.CSA313/rules?ref=refs%2Fheads%2Fmain) харж болно. Bypass жагсаалтын агуулгыг нээлттэй API-аар шалгах боломжгүй байсан.

`main` руу туршилтын commit шууд push хийхэд GitHub татгалзсан. Бодит гаралт [direct-push-rejected.txt](results/direct-push-rejected.txt)-д хадгалагдсан.

```text
remote: error: GH013: Repository rule violations found for refs/heads/main.
remote: - Required status check "build" is expected.
remote: - Changes must be made through a pull request.
```

Starter-ийн [GitHub Actions build](https://github.com/khishigtogtkh/F.CSA313/actions/runs/50637102600) амжилттай болсон.

## 2. PR #1 — Multiply, divide

[PR #1](https://github.com/khishigtogtkh/F.CSA313/pull/1) — `feature/multiply-divide` салбараас `main`-д 2026-12-20-нд нэгтгэсэн. Анхны [CI шалгалт](https://github.com/khishigtogtkh/F.CSA313/actions/runs/50640801572) амжилттай ажилласан.

### Юу өөрчилсөн бэ?

`Calculator` класст хоёр тоог үржүүлэх `multiply()` болон бүхлээр хуваах `divide()` метод нэмсэн. Тэгээр хуваахад `IllegalArgumentException` үүсэх нөхцөлийг тусад нь зохицуулсан.

### Яагаад өөрчилсөн бэ?

Тооны машины үндсэн дөрвөн үйлдлийг бүрэн хэрэгжүүлэхийн тулд энэ хоёр методыг нэмсэн. Бүхэл тоон хуваалтын үед бутархай хэсэг таслагддаг тул сөрөг тооны үр дүнг бас шалгах шаардлагатай гэж үзсэн.

### Хэрхэн тестэлсэн бэ?

Үржүүлэх үйлдлийг эерэг, сөрөг болон тэг утгаар, хуваах үйлдлийг энгийн хуваалт, сөрөг таслагдах хуваалт, тэг хуваарь гэсэн тохиолдлоор шалгасан. Тухайлбал, `divide(-7, 2)` нь -3 буцааж, `divide(5, 0)` нь exception шидэх ёстой. Өмнөх дөрвөн тесттэй нийлээд нийт 10 тест амжилттай ажиллаж, кодын хэв маяг болон хамралтын шалгалтыг давсан.

Лог — [mvn-verify-pr1.txt](results/mvn-verify-pr1.txt).

## 3. Code review

Үржүүлэх, хуваах үйлдлийн өөрчлөлтийг [зургаан чиглэлийн checklist](review-checklist.md)-ийн дагуу AI-аар шалгуулсан. Review-ийн үр дүнд методын ажиллагааг уншиж ойлгоход хэрэгтэй дараах мэдээллийг тодорхой болгох санал гарсан.

| Олдвор | Checklist-ийн чиглэл | Локал засварын шийдвэр, үндэслэл |
|---|---|---|
| `multiply()`-ийн үр дүн `int`-ийн мужаас халих боломжтой. | Зөв байдал | Халилтын үед Java ямар утга буцаахыг Javadoc-д бичсэн. Даалгаварт тусгай exception шаардаагүй тул одоогийн тооцооллыг хэвээр үлдээсэн. |
| `divide()` бутархай хэсгийг хэрхэн таслахыг тайлбарлаагүй. | Уншигдах байдал | Тэг рүү таслах дүрмийг методын тайлбарт нэмсэн. Сөрөг тооны үр дүнг JUnit тестээр шалгаж байгаа. |
| Тэг хуваарьт ямар exception үүсэх нь методын тайлбараас тодорхойгүй. | Уншигдах байдал | `@throws IllegalArgumentException` тайлбар нэмсэн. Exception-ийн төрлийг шалгадаг тест байгаа. |
| Тестэд exception-ийн мессежийн текстийг шалгах эсэх. | Тестүүд | Мессежийн тодорхой текстийг шаардлагаар заагаагүй тул exception-ийн төрлийг шалгахад хангалттай гэж үзсэн. |

Аюулгүй байдал, дизайн, процессын талаарх дүгнэлт болон бүх олдворт гаргасан локал шийдвэрийг [review-ai.md](review-ai.md)-д оруулсан. Тайлбар нэмсний дараа 10 тест дахин амжилттай ажилласан ([mvn-verify-pr1-review.txt](results/mvn-verify-pr1-review.txt)). GitHub дээр өөрийн PR-ыг шалгаж, хоёр асуултыг кодын мөрөн дээр бичсэн.

| Inline review | Checklist-ийн чиглэл | Тайланд өгсөн хариулт |
|---|---|---|
| [Үржвэр `int`-ийн мужаас хэтэрвэл хэрхэн ажиллах вэ?](https://github.com/khishigtogtkh/F.CSA313/pull/1#discussion_r4993588687) | Зөв байдал | Java-ийн `int` үржвэр халилтын үед доод 32 битийг буцаадаг. Энэ зан төлөвийг хэрэгжүүлэлт болон Javadoc-д тайлбарласан. |
| [Сөрөг бүхэл хуваалт хэрхэн ажиллах вэ?](https://github.com/khishigtogtkh/F.CSA313/pull/1#discussion_r4993589687) | Зөв байдал, тест | Бутархай хэсэг тэг рүү таслагдана. `divideNegativeTruncatesTowardZero()` тестээр `divide(-7, 2)` нь -3 буцаахыг шалгасан. |

PR #1 нээгдсэний дараах 12 минут орчимд self-review хийсэн. Даалгаврын нэг цагийн завсарлагыг хангаагүй. Хоёр асуултын хариултыг тайланд оруулсан бөгөөд PR дээр тусдаа reply хэлбэрээр хараахан бүртгэгдээгүй байсан.

## 4. PR #2 — Percent

[PR #2](https://github.com/khishigtogtkh/F.CSA313/pull/2) — `feature/percent` салбарын өөрчлөлтийг `main`-д нэгтгэсэн.

### Юу өөрчилсөн бэ?

`percentOf(a, b)` методыг нэмж, `a` нь `b`-ийн хэдэн хувь болохыг тооцдог болгосон. Хуваарь тэг үед 0 буцаадаг нөхцөлтэй.

### Яагаад өөрчилсөн бэ?

Checkstyle болон JaCoCo алдаатай кодыг ямар үе шатанд илрүүлдгийг туршихын тулд эхний хувилбарыг зориуд хэв маягийн зөрчилтэй, тестгүй оруулсан. Дараагийн хоёр өөрчлөлтөөр бичиглэлийн зөрчил болон тестийн хамралтыг тус тус зассан.

### Хэрхэн тестэлсэн бэ?

Эхний commit дээр Checkstyle унаж, хоёр дахь commit дээр бичиглэл зөв болсон ч хамралт 70% байсан. Сүүлийн commit-д `percentOf(1, 4)` нь 25.0, `percentOf(5, 0)` нь 0.0 буцаахыг шалгасан хоёр тест нэмсэн. Ингээд нийт 12 тест амжилттай ажиллаж, бүх шалгалтыг давсан.

| Commit | Алхам | Үр дүн | Локал лог | GitHub Actions |
|---|---|---|---|---|
| `75f7f0b` | 1. Зориуд буруу бичиглэлтэй метод нэмсэн | Checkstyle 6 зөрчил, `BUILD FAILURE` | [pr2-1-checkstyle.txt](results/pr2-1-checkstyle.txt) | [Улаан CI](https://github.com/khishigtogtkh/F.CSA313/actions/runs/50642427298) |
| `9bb34ce` | 2. Зөвхөн кодын бичиглэлийг зассан | 10 тест амжилттай, хамралт 70%, `BUILD FAILURE` | [pr2-2-coverage.txt](results/pr2-2-coverage.txt) | [Улаан CI](https://github.com/khishigtogtkh/F.CSA313/actions/runs/50642569483) |
| `55eaefe` | 3. Хоёр тест нэмсэн | 12 тест амжилттай, JaCoCo давсан, `BUILD SUCCESS` | [pr2-3-green.txt](results/pr2-3-green.txt) | [Ногоон CI](https://github.com/khishigtogtkh/F.CSA313/actions/runs/50642674429) |

Эхний алхамд `Percent_Of` нэршил, `if`-ийн хаалт болон үржих, хуваах операторын орчин дахь зайнаас нийт зургаан зөрчил гарсан.

```text
You have 6 Checkstyle violations.
BUILD FAILURE
```

Бичиглэлийг засмагц Checkstyle өнгөрсөн боловч нэмсэн гурван мөрийг тест ажиллуулаагүй тул JaCoCo build-ийг зогсоосон.

```text
lines covered ratio is 0.70, but expected minimum is 0.80
BUILD FAILURE
```

Хоёр тест нэмсний дараах үр дүн

```text
Tests run: 12, Failures: 0, Errors: 0, Skipped: 0
All coverage checks have been met.
BUILD SUCCESS
```

Checkstyle нь Maven-ийн `validate` үед ажилладаг учраас эхний build энэ үе дээр зогссон. Иймээс Surefire болон JaCoCo-ийн шалгалт ажиллах хүртэл хүрээгүй. Хэв маягийн зөрчлийг зассаны дараа Maven тестээ ажиллуулж, `verify` үед хамралтын босго хангагдаагүйг илрүүлсэн.

Surefire-ийг тусад нь туршихдаа түр хуулбар дахь 25.0 гэсэн зөв хүлээлтийг 26.0 болгож өөрчилсөн. Checkstyle 0 зөрчилтэй өнгөрсөн боловч нэг тест амжилтгүй болж, build `test` үед зогссон.

```text
expected: <26.0> but was: <25.0>
Tests run: 12, Failures: 1, Errors: 0, Skipped: 0
BUILD FAILURE
```

Энэ туршилтын [лог](results/pr2-surefire.txt)-ийг хадгалсан бөгөөд үндсэн тестийн зөв хүлээлт 25.0 хэвээр байгаа.

PR #2 дээр [хуваарь 0 үед тест байгаа эсэхийг асууж](https://github.com/khishigtogtkh/F.CSA313/pull/2#discussion_r4993624127), [percentOfZeroDivisor() тестээр шалгасныг хариулсан](https://github.com/khishigtogtkh/F.CSA313/pull/2#discussion_r4993628147). Үндсэн салбарын хамгийн сүүлийн өөрчлөлтийг оруулсны дараа [CI дахин амжилттай](https://github.com/khishigtogtkh/F.CSA313/actions/runs/50643737916) ажилласан.

PR #2 (`78ca7eb`) түрүүлж нэгтгэгдсэн учраас PR #1 дээр хоёр Java файлд conflict гарсан. Эцсийн 12 тесттэй хувилбарыг хадгалан conflict-ийг засаж, [PR #1-ийн CI](https://github.com/khishigtogtkh/F.CSA313/actions/runs/50644287608) ногоон болсны дараа `5f4ea74` commit-оор нэгтгэсэн. Ийнхүү хоёр PR merge хийгдсэн боловч шаардлагад заасан merge-ийн дараалал өөрчлөгдсөн. Үндсэн салбарын [эцсийн CI](https://github.com/khishigtogtkh/F.CSA313/actions/runs/50644752335) амжилттай ажилласан.

## Локал баталгаажуулалт

`lab15-review-ci/` хавтас дотор дараах командыг ажиллуулна.

```bash
mvn -B verify
```

| Үе шат | Тест | Үр дүн |
|---|---:|---|
| Starter | 4 | [BUILD SUCCESS](results/mvn-verify-start.txt) |
| Multiply, divide | 10 | [BUILD SUCCESS](results/mvn-verify-pr1.txt) |
| Review засварын дараа | 10 | [BUILD SUCCESS](results/mvn-verify-pr1-review.txt) |
| Эцсийн хувилбар | 12 | [BUILD SUCCESS](results/pr2-3-green.txt) |

Эцсийн хувилбарыг тусгаарласан локал хуулбарт Maven-ийн хадгалсан dependency ашиглан offline горимоор дахин шалгасан. Percent-ийн гурван үеийг дараалсан commit болгон хадгалсан тул үе бүрийн өөрчлөлт, алдааны шалтгааныг Git түүх болон логтой тулгаж харах боломжтой.

## Дүгнэлт

Энэ лабыг хийх явцад код бичихээс гадна өөрчлөлтөө тогтмол шалгаж байх нь ямар хэрэгтэйг ойлгосон. Percent методын нэршил, хаалт, зай буруу байхад Checkstyle шууд илрүүлж, бичиглэлийг нь зассаны дараа JaCoCo тестгүй үлдсэн мөрүүдийг илрүүлсэн. Surefire-ийн туршилтаар нэг тестийн хүлээгдэж буй утгыг буруу бичихэд хүртэл build бүхэлдээ зогсож байгааг харсан. Харин AI review хийлгэхэд тестүүд амжилттай байсан ч үржвэрийн халилт, бүхэл хуваалтын таслалт болон exception-ийн нөхцөлийг методын тайлбарт тодорхой болгох хэрэгтэй нь харагдсан. Өөрчлөлт бүрээ жижиг commit болгон хадгалахад яг аль алхам дээр алдаа гарсныг олж, GitHub Actions дээр тус тусад нь шалгахад хялбар байсан. PR-уудаа дарааллын дагуу нэгтгэхгүй бол branch хооронд conflict үүсэж болдгийг энэ ажлаас бас мэдэж авсан. Ижил автомат шалгалт, review-ийн урсгалыг курсын төсөл дээрээ ашиглаж, өөрчлөлт оруулах бүрдээ алдаагаа эрт илрүүлэх нь зүйтэй гэж үзэж байна.
