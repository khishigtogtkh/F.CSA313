# Лаб 16 — Тест дизайн

Хүлээгдэх үнийг TicketPricing классын Javadoc дахь дүрмээр тооцсон. Үнэ нь нэг тасалбарын үнэ. Амралтын өдөр суурь үнийг 20 хувиар нэмээд, 10-аас дээш буюу 10 хүнтэй бүлэгт гарсан үнээс 15 хувийг хасна.

## 1. Equivalence Partitioning (EP)

| № | Анги | Муж | Хүлээгдэх үр дүн |
|---|---|---|---|
| E1 | Хүчингүй доод | age < 0 | IllegalArgumentException |
| E2 | Багачууд | 0–5 | 0 |
| E3 | Хүүхэд | 6–17 | 5000 |
| E4 | Том хүн | 18–64 | 10000 |
| E5 | Ахмад | 65–120 | 4000 |
| E6 | Хүчингүй дээд | age > 120 | IllegalArgumentException |

| № | Анги | Муж/утга | Хүлээгдэх нөлөө |
|---|---|---|---|
| F1 | Ажлын өдөр | weekend = false | Суурь үнэ |
| F2 | Амралтын өдөр | weekend = true | Суурь үнэ × 1.20 |
| F3 | Хүчингүй бүлэг | groupSize < 1 | IllegalArgumentException |
| F4 | Энгийн бүлэг | 1–9 | Хөнгөлөлтгүй |
| F5 | Хөнгөлөлттэй бүлэг | groupSize ≥ 10 | Нэмэгдлийн дараах үнэ × 0.85 |

## 2. Boundary Value Analysis (BVA)

| Зааг | Тестлэх утгууд | Яагаад |
|---|---|---|
| -1 / 0 | -2, -1, 0, 1 | Хүчингүй наснаас үнэгүй ангид шилжих |
| 5 / 6 | 4, 5, 6, 7 | Үнэгүй ангид хамаарах сүүлийн нас, хүүхдийн эхний нас |
| 17 / 18 | 16, 17, 18, 19 | Хүүхдийн үнээс том хүний үнэд шилжих |
| 64 / 65 | 63, 64, 65, 66 | Том хүнээс ахмадын үнэд шилжих |
| 120 / 121 | 119, 120, 121, 122 | Хүчинтэй хамгийн дээд нас |
| groupSize 0 / 1 | -1, 0, 1, 2 | Бүлгийн хүчинтэй доод хэмжээ |
| groupSize 9 / 10 | 8, 9, 10, 11 | Хөнгөлөлт эхлэх зааг |
| weekend | false, true | Амралтын өдрийн нэмэгдэл |

## 3. Тестийн төлөвлөгөө

Үнийн дөрвөн ангийг ажлын ба амралтын өдөр, 9 ба 10 хүний бүлэгтэй хослуулсан. Жишээ нь хүүхдийн амралтын өдрийн бүлгийн үнэ 5000 × 1.20 × 0.85 = 5100 төгрөг. Хүчингүй нас finalPrice-д мөн exception үүсгэх ёстой.

| ID | Дуудлага | Хүлээгдэх үр дүн | EP/BVA эх |
|---|---|---|---|
| T01 | `basePrice(-2)` | IllegalArgumentException | E1; -1/0 |
| T02 | `basePrice(-1)` | IllegalArgumentException | E1; -1/0 |
| T03 | `basePrice(0)` | 0 | E2; -1/0, 5/6 |
| T04 | `basePrice(1)` | 0 | E2; -1/0, 5/6 |
| T05 | `basePrice(4)` | 0 | E2; -1/0, 5/6 |
| T06 | `basePrice(5)` | 0 | E2; -1/0, 5/6 |
| T07 | `basePrice(6)` | 5000 | E3; 5/6, 17/18 |
| T08 | `basePrice(7)` | 5000 | E3; 5/6, 17/18 |
| T09 | `basePrice(16)` | 5000 | E3; 5/6, 17/18 |
| T10 | `basePrice(17)` | 5000 | E3; 5/6, 17/18 |
| T11 | `basePrice(18)` | 10000 | E4; 17/18, 64/65 |
| T12 | `basePrice(19)` | 10000 | E4; 17/18, 64/65 |
| T13 | `basePrice(63)` | 10000 | E4; 17/18, 64/65 |
| T14 | `basePrice(64)` | 10000 | E4; 17/18, 64/65 |
| T15 | `basePrice(65)` | 4000 | E5; 64/65, 120/121 |
| T16 | `basePrice(66)` | 4000 | E5; 64/65, 120/121 |
| T17 | `basePrice(119)` | 4000 | E5; 64/65, 120/121 |
| T18 | `basePrice(120)` | 4000 | E5; 64/65, 120/121 |
| T19 | `basePrice(121)` | IllegalArgumentException | E6; 120/121 |
| T20 | `basePrice(122)` | IllegalArgumentException | E6; 120/121 |
| T21 | `finalPrice(30, false, -1)` | IllegalArgumentException | F3; 0/1 |
| T22 | `finalPrice(30, false, 0)` | IllegalArgumentException | F3; 0/1 |
| T23 | `finalPrice(-1, false, 1)` | IllegalArgumentException | E1/E6; F4 |
| T24 | `finalPrice(121, false, 1)` | IllegalArgumentException | E1/E6; F4 |
| T25 | `finalPrice(3, false, 9)` | 0 | E2; F1; F4 |
| T26 | `finalPrice(3, false, 10)` | 0 | E2; F1; F5 |
| T27 | `finalPrice(3, true, 9)` | 0 | E2; F2; F4 |
| T28 | `finalPrice(3, true, 10)` | 0 | E2; F2; F5 |
| T29 | `finalPrice(12, false, 9)` | 5000 | E3; F1; F4 |
| T30 | `finalPrice(12, false, 10)` | 4250 | E3; F1; F5 |
| T31 | `finalPrice(12, true, 9)` | 6000 | E3; F2; F4 |
| T32 | `finalPrice(12, true, 10)` | 5100 | E3; F2; F5 |
| T33 | `finalPrice(30, false, 9)` | 10000 | E4; F1; F4 |
| T34 | `finalPrice(30, false, 10)` | 8500 | E4; F1; F5 |
| T35 | `finalPrice(30, true, 9)` | 12000 | E4; F2; F4 |
| T36 | `finalPrice(30, true, 10)` | 10200 | E4; F2; F5 |
| T37 | `finalPrice(70, false, 9)` | 4000 | E5; F1; F4 |
| T38 | `finalPrice(70, false, 10)` | 3400 | E5; F1; F5 |
| T39 | `finalPrice(70, true, 9)` | 4800 | E5; F2; F4 |
| T40 | `finalPrice(70, true, 10)` | 4080 | E5; F2; F5 |
| T41 | `finalPrice(30, false, 1)` | 10000 | E4; F1; F4 |
| T42 | `finalPrice(30, false, 2)` | 10000 | E4; F1; F4 |
| T43 | `finalPrice(30, false, 8)` | 10000 | E4; F1; F4 |
| T44 | `finalPrice(30, false, 11)` | 8500 | E4; F1; F5 |
