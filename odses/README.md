# ODSES — Ontology Digital Shadow of Experience of Soil

Профиль происхождения связывает редакцию ряда почвенных наблюдений с источниками. Для каждого числового значения указываются сущность, среда, условие, показатель, единица, уровень агрегации и адреса подтверждения. Новая редакция содержит автора записи, основание и ссылку на предшествующую редакцию. Автор регистрации может отличаться от исполнителя опыта.

В XLSX адрес состоит из названия листа и ячейки. В DOCX блок отсчитывают от начала тела документа, строку и столбец — по XML-ячейкам таблицы; component обозначает позицию в составной ячейке. Все позиции начинаются с 1. Источник идентифицируется SHA-256 исходных байтов. Экспорт содержит встроенный контекст и читается без обращения к сети.

[Словарь OWL](provenance.ttl) · [Контекст JSON-LD](context.jsonld) · [Схема проверки](provenance.schema.json) · [Синтетический пример](example.jsonld). Имена, хеши и значения примера иллюстративные. Профиль охватывает числовые наблюдения; полный дизайн опыта и выпуск нормоконтролем составляют отдельные этапы.

## Задание лаборатории / Laboratory work order

Профиль версии 1 описывает выданное задание, версию дизайна, основание согласования и планируемые повторности. Для показателя, среды, вещества, единицы и исходного документа используется словарь происхождения ODSES. Термины задания сохраняют идентификаторы пространства urn:labnoc:work-order:v1: из ранее выданных книг.

The embedded JSON-LD uses the ODSES provenance terms and the work-order vocabulary. In an XLSX workbook, cell A1 on the ODSES sheet contains labnoc.work-order/1. Concatenate the text of A2 and subsequent cells in column A without a separator. Each planned row carries the UUID of its corresponding result row. The example uses fictional identifiers and illustrative hashes. The source identifier must match its SHA-256, and planned row identifiers must be distinct.

[Словарь / Vocabulary](work-order.ttl) · [Схема / JSON Schema](work-order.schema.json) · [Учебный пример / Synthetic example](work-order.example.jsonld)
