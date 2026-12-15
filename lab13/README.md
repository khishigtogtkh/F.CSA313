# Лаборатори 13 — Автомат тест үүсгэлт

- **Овог нэр** — С.Хишигтогтох
- **Оюутны код** — B232270806

`python3 --version` болон `pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"` командын бодит гаралтыг доор оруулав.

```text
Python 3.12.3
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

## Ажиллуулах

Командуудыг репогийн үндсэн хавтаснаас ажиллуулна.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -c 'import calc; print(calc.letter_grade(95))'
pytest
```

Гаралтын файлууд `results/` дотор бий. Хамралтыг багц тус бүрээр хэмжсэн. Доорх команд Hypothesis-ийн багцыг хэмжинэ.

```bash
set -o pipefail
pytest tests_hypothesis --cov=calc --cov-branch --cov-report=term-missing \
  --cov-report=json:results/cov-hypothesis.json 2>&1 | tee results/pytest-hypothesis.txt
python covpct.py results/cov-hypothesis.json
```

## A. Pynguin

`PYNGUIN_DANGER_AWARE=1` тохируулж, `pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 60` командаар тест үүсгэсэн. Хайлтын үед зарим туршилтын дуудлага хугацаа хэтэрсэн ч үүсгэсэн багц pytest дээр **24 passed, 2 xfailed** гэж дууссан. [Үүсгэлтийн лог](results/pynguin-run.txt), [pytest ба хамралт](results/pytest-pynguin.txt).

- `test_7` эхлээд тэтгэлгийн дуудлагын буцаасан `0`-ийг хадгалаад дараагийн `total_score` дуудлагын дөрвөн талбарт ашигласан. Дараа нь нийлбэрийг `pytest.approx(3.4)`-тэй тулгасан. Энэ нь тухайн ажиллуулалтад ажигласан үр дүнг дахин шалгаж байна.
- `test_3` ирцийг `-1633` өгч `ValueError` хүлээсэн. Бусад талбарт тоон бус утга давхар өгсөн тул аль талбарын гэрээг тусгаарлаж шалгаж байгааг хүний бичсэн ганц талбарын тест шиг тодорхой харуулахгүй.
- `test_1` мөр агуулсан жагсаалтыг `gpa` руу дамжуулдаг. Үүсгэгчийн `strict=True` тэмдэглэгээтэй энэ тестийг `--runxfail`-аар давтаж үзэхэд `letter_grade` дотор мөрийг тоотой харьцуулах үед `TypeError` гарсан. Энэ нь тестэд ажиглагдсан exception бөгөөд лабын онооны гэрээний зөрчлийг илрүүлсэн тохиолдол биш. [Давтан шалгалт](results/pytest-pynguin-xfails.txt).

Pynguin хоёр хамралтын хэмжүүрээр 96%-аас дээш хүрсэн ч `lab=41` үед код `ValueError` өгөх ёстойг тестээр тогтоогоогүй. Үүссэн assertion-уудын хүлээлтийг тухайн үеийн зан төлөвөөс авсан тул улаан болохын тулд ажиглагдсан үр дүн өөрчлөгдөх хэрэгтэй.

## B. Hypothesis

Дүнгийн гаралтын олонлог, монотон чанар, голчийн муж, жагсаалтыг эргүүлэхэд голч хэвээр байх шинж, зөрчилтэй үеийн тэтгэлэг, нийт онооны муж, оролтын алдааны гэрээг шалгасан. `total_score`-ийн таван талбар бүрийг доод болон дээд хязгаараас тус тус гаргаж, үлдсэн дөрвийг хүчинтэй мужаас үүсгэсэн.

B1 дээр **1 failed, 15 passed** гарсан. Hypothesis `lab=41` болон бусад дөрвөн талбар `0` гэсэн сөрөг жишээ болгож багасгасан. `total_score(0, 41, 0, 0, 0)` нь `ValueError` өгөхийн оронд `41` буцаасан. Спецификацид лабын дээд хязгаар 40 байхад кодын 62-р мөр 50-аас их утгыг шалгаж байсан. [B1 унасан лог](results/hypothesis-bug.txt).

B2 дээр энэ жишээг `@example`-аар хадгалж, зөвхөн лабын дээд хязгаарын шинжид `@pytest.mark.xfail(strict=True)` тавьсан. Алдааг засвал жишээ амжилттай болж `XPASS(strict)` гарна. Эцсийн дүн **15 passed, 1 xfailed**. [B2 pytest ба хамралт](results/pytest-hypothesis.txt).

## C. AI туслахууд

[Codex-д өгсөн prompt](prompts/ai1.md) нь `calc.py`-ийн docstring-ийг хүлээлтийн үндэс болгосон. Анхны 60 тохиолдлоос 2 нь унасан. [Анхны гаралт](results/pytest-ai1-initial.txt).

Claude Code-ийн OAuth session дууссан, GitHub Copilot-д нэвтрэлт байгаагүй тул AI 2-д Qwen Coder-ийг llama.cpp-ээр локал ажиллуулсан. Хоёр AI-д ижил анхны prompt өгсөн. Qwen-ийн дөрвөн тестэд `calc`-ийн импорт дутсан. Импортыг нэмээд дахин ажиллуулахад агуулгын хоёр зөрчил гарсан. [Qwen prompt](prompts/ai2.md), [анхны гаралт](results/pytest-ai2-initial.txt), [импортын засварын дараах гаралт](results/pytest-ai2-after-imports.txt).

| Тест | Унасан мөр | Зөрчил | Авсан арга хэмжээ |
|---|---:|---|---|
| Codex `test_total_score_rejects_out_of_range_components[lab-above-max]` | 119 | Код `lab=41`-ийг хүлээж авсан | Тухайн параметрт `strict xfail` тавьсан. |
| Codex `test_total_score_rejects_out_of_range_components[lab-would-push-total-over-100]` | 119 | Код хүчингүй оролтоос `101` гаргасан | Тухайн параметрт `strict xfail` тавьсан. |
| Qwen `test_letter_grade`, `test_gpa`, `test_scholarship`, `test_total_score` | 4, 15, 23, 37 | AI `calc`-ийн функцүүдийг импортлоогүй | Функцүүдийг импортолж дахин ажиллуулсан. |
| Qwen `test_gpa` | 17 | AI голчийг онооны дунджаар тооцсон | Хүлээлтийг үсгэн дүнгийн 0–4 онооны дунджаар 3.0 ба 4.0 болгосон. |
| Qwen `test_scholarship` | 35 | AI хүчинтэй GPA, кредиттэй зөрчилтэй тохиолдолд `ValueError` хүлээсэн | Спецификацид зааснаар 0 хүлээдэг болгосон. |
| Qwen `test_missing_path` (давталт 1) | 6 | AI `total_score`-ийг импортлоогүй | Импорт нэмээд дахин ажиллуулсан. |
| Qwen `test_missing_path` (давталт 1) | 7 | Код `total_score(10, 50, 10, 10, 30)` оролтыг хүлээж авсан | Тестийн утга, хүлээлтийг хадгалж, нэрийг тодруулан `strict xfail` тавьсан. |

| AI | Өмнө Line / Branch | Дараа Line / Branch | Өмнө → дараа |
|---|---|---|---|
| Codex | 100.0% / 100.0% | 100.0% / 100.0% | 58 passed, 2 xfailed → 61 passed, 2 xfailed |
| Qwen Coder | 97.4% / 96.7% | 97.4% / 96.7% | 4 passed → 4 passed, 1 xfailed |

Codex-ийн анхны хамралтад дутуу мөр, салаа байгаагүй. Давталтаар тэтгэлэгт кредит хүрэлцэх эсэх болон бутархай нийлбэр үсгэн дүнгийн зааг давах тохиолдлыг нэмсэн. [Өмнөх JSON](results/cov-ai1-before.json), [Дараах JSON](results/cov-ai1-after.json), [Дараах pytest](results/pytest-ai1-after.txt).


Qwen-ийн эхний хэмжилтэд `scholarship`-ийн 56-р мөр, 54 → 56 салаа дутуу байв. Эхний давталтаар Qwen `total_score`-ийн алдааг барьсан тул тестийг хадгалсан. Энэ тест дутуу салаанд хүрээгүй. Хоёр дахь давталтаар Qwen өмнө нь шалгасан 100%-ийн тэтгэлгийн тохиолдлыг дахин өгсөн. Түүнийг тусад нь ажиллуулахад дутуу мөр хэвээр байсан тул эцсийн багцад давхар оруулаагүй. [Өмнөх JSON](results/cov-ai2-before.json), [Алдаа барьсан лог](results/pytest-ai2-round1-bug.txt), [Хоёр дахь давталтын туршилт](results/pytest-ai2-round2-candidate.txt), [Дараах JSON](results/cov-ai2-after.json).

Хоёр AI хоёулаа кодын зөрчлийг барьсан. Codex анхны багцдаа `lab=41`-ийг, Qwen хамралтын давталтаараа `lab=50`-ийг шалгасан. Docstring дахь 40 гэсэн хязгаар нь эдгээр утгад `ValueError` хүлээх үндэслэл болсон.

## Нэгдсэн хэмжилт

| Арга | Line % | Branch % | pytest | Нуугдсан алдааг олсон уу? |
|---|---:|---:|---|---|
| [Pynguin](results/cov-pynguin.json) | 97.4% | 96.7% | 24 passed, 2 xfailed | Үгүй |
| [Hypothesis](results/cov-hypothesis.json) | 74.4% | 66.7% | 15 passed, 1 xfailed | Тийм, багасгасан жишээ нь `lab=41` |
| [AI 1 — Codex](results/cov-ai1-after.json) | 100.0% | 100.0% | 61 passed, 2 xfailed | Тийм, анхны багцын хоёр тохиолдол |
| [AI 2 — Qwen Coder](results/cov-ai2-after.json) | 97.4% | 96.7% | 4 passed, 1 xfailed | Тийм, давталтын `lab=50` |

Хоёр AI-ийн мөрөнд давталтын дараах хэмжилтийг ашигласан. Шинэ локал clone-д шинээр виртуал орчин үүсгэн бүх багцыг хамтад нь ажиллуулахад **104 passed, 6 xfailed** гарсан. `calc.py`-г Starter commit-ийн хувилбартай тулгасан. [Шинэ clone-ийн pytest лог](results/pytest-clean-clone.txt).

## Дүгнэлт

Pynguin богино хугацаанд олон замаар код ажиллуулж, регрессийн тестүүд үүсгэсэн. Ажигласан үр дүнд тулгуурласан assertion-ууд нь лабын онооны гэрээ зөрчигдсөнийг илрүүлж чадаагүй. Hypothesis-ийн хамралт хамгийн бага гарсан ч нэг талбарыг тусгаарлан үүсгэсэн шинж нуугдсан алдааг барьж, сөрөг жишээг жижигрүүлсэн. Codex бүрэн мөр, салааны хамралттай болж, алдааг анхны багцдаа барьсан. Qwen-ийн хүлээлтүүдийг docstring-тэй тулгаж хэд хэдэн засвар хийсний дараа хамралтын давталт нь бодит алдааг илрүүлсэн. Лекц 9-ийн хамралтын хэмжүүр ямар мөр, салаа ажилласныг харуулдаг. Лекц 11-ийн mutation testing нь assertion өөрчлөгдсөн зан төлөвийг ялгаж чадаж байгаа эсэхийг шалгадаг. Хуучин модулийн зан төлөвийг бүртгэхдээ Pynguin, тооцооны дүрэмтэй модульд Hypothesis ашиглах нь тохиромжтой санагдсан. Тодорхой спецификацитай төсөлд AI-аар заагийн тестийн эхний хувилбарыг гаргуулж, хүлээлт бүрийг хүн шалгаж болно.
