# Lab16 — Кодын локал review

Хянасан өөрчлөлт нь `feature/lab16-spec-tests` branch-ийн `7de5f71..cdd840b` commit-ууд. [Review checklist](review-checklist.md)-ийн зургаан чиглэлээр код болон [ногоон шалгалтын үр дүнг](results/mvn-verify-fixed.txt) тулгаж үзэв.

| Чиглэл | Шалгасан зүйл, үр дүн |
|---|---|
| Correctness | Насны 6, 65 гэсэн зааг болон 20%-ийн нэмэгдлийн засвар спецификацитай таарсан. |
| Tests | 8 регресс тест, 44 EP/BVA тохиолдол тэнцсэн. Хүчингүй нас, бүлгийн хэмжээ exception үүсгэж байгааг шалгасан. |
| Readability | Тестийн нэр camelCase, оролт бүр дизайны ID-тай. Checkstyle 0 зөрчилтэй. |
| Security | Нас болон бүлгийн хэмжээний хүчингүй утгуудыг шалгадаг. Үнэ нь 0–12000 төгрөгийн мужид, тооцооны хамгийн их үржвэр 1020000 тул int-ийн хязгаарт багтана. |
| Design | Үнийн логик TicketPricing дотор үлдэж, хоёр public методын интерфейс хадгалагдсан. |
| Process | Дизайн, улаан тест, гурван засварын commit дараалалтай. Java кодын diff 84 нэмсэн, 3 хассан мөртэй. Нотолгооны файлуудыг оруулсан нийт diff 200 мөрөөс их. Локал verify ногоон. |

## Мөрийн тэмдэглэл

1. **Correctness** — [TicketPricing.java, 36-р мөр](src/main/java/mn/edu/must/sqat/TicketPricing.java#L36). `age <= 5` өөрчлөлт үнэгүй ангийг зөв хааж байна. T06, T07 нь 5 насанд 0, 6 насанд 5000 гэж шалгаснаар өмнөх off-by-one алдааг барина.
2. **Tests** — [TicketPricingTest.java, 64-р мөр](src/test/java/mn/edu/must/sqat/TicketPricingTest.java#L64). Анхны `weekendCostsMore` тест 5% болон 20%-ийн нэмэгдлийг ялгаж чадахгүй. T31, T35, T39-д яг мөнгөн дүнг, T32, T36, T40-д нэмэгдлийн дараах бүлгийн хөнгөлөлтийг шалгасан тул энэхүү сул талыг нөхсөн.
3. **Correctness / Design** — [TicketPricing.java, 55–58-р мөр](src/main/java/mn/edu/must/sqat/TicketPricing.java#L55-L58). `price / 5` нь суурь үнийн 20% бөгөөд хөнгөлөлтийн өмнө нэмэгдэж байна. T36-д 10000 → 12000 → 10200 гэдгийг шалгасан.

Эдгээр тэмдэглэл локал diff дээр хийгдсэн. GitHub-ийн inline review болон PR Checks-ийг GitHub дээр баталгаажуулах шаардлагатай.
