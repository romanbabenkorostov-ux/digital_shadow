# ODSES — Ontology Digital Shadow of Experience of Soil

Профиль происхождения связывает редакцию ряда почвенных наблюдений с источниками. Для каждого числового значения указываются сущность, среда, условие, показатель, единица, уровень агрегации и адреса подтверждения. Новая редакция содержит автора записи, основание и ссылку на предшествующую редакцию. Автор регистрации может отличаться от исполнителя опыта.

В XLSX адрес состоит из названия листа и ячейки. В DOCX блок отсчитывают от начала тела документа, строку и столбец — по XML-ячейкам таблицы; component обозначает позицию в составной ячейке. Все позиции начинаются с 1. Источник идентифицируется SHA-256 исходных байтов. Экспорт содержит встроенный контекст и читается без обращения к сети.

[Словарь OWL](provenance.ttl) · [Контекст JSON-LD](context.jsonld) · [Схема проверки](provenance.schema.json) · [Синтетический пример](example.jsonld). Имена, хеши и значения примера иллюстративные. Профиль охватывает числовые наблюдения; полный дизайн опыта и выпуск нормоконтролем составляют отдельные этапы.

## Задание лаборатории / Laboratory work order

Профиль версии 1 описывает выданное задание, версию дизайна, основание согласования и планируемые повторности. Для показателя, среды, вещества, единицы и исходного документа используется словарь происхождения ODSES. Термины задания сохраняют идентификаторы пространства urn:labnoc:work-order:v1: из ранее выданных книг.

The embedded JSON-LD uses the ODSES provenance terms and the work-order vocabulary. In an XLSX workbook, cell A1 on the ODSES sheet contains labnoc.work-order/1. Concatenate the text of A2 and subsequent cells in column A without a separator. Each planned row carries the UUID of its corresponding result row. The example uses fictional identifiers and illustrative hashes. The source identifier must match its SHA-256, and planned row identifiers must be distinct.

[Словарь / Vocabulary](work-order.ttl) · [Схема / JSON Schema](work-order.schema.json) · [Учебный пример / Synthetic example](work-order.example.jsonld)

Вариант с разметкой определений содержит `lab:determination` в каждой строке. В этом случае `lab:repeat` задаёт позицию строки в варианте, а `lab:number` обозначает номер повторности опыта либо определения в серии. Например, в учебном задании две навески H1 и H2 взяты из одной пробы S1 с опытной единицы P1. Это два параллельных определения и одна опытная единица. Для повторных измерений в точке указывают `lab:point` и `lab:series`. Навеска требует указания пробы. Для единичного замера номер определения оставляют пустым.

In a detailed variant each row carries `lab:determination`. The row position (`lab:repeat`) is separate from the replicate or series number (`lab:number`). The example describes two portions of one sample. Count experimental units by their identifiers (`lab:unit`). The top-level `unit` is the unit of measurement.

## Квитанция возврата / Laboratory receipt

[Словарь / Vocabulary](receipt.ttl) · [Схема / JSON Schema](receipt.schema.json) · [Вымышленный пример / Synthetic example](receipt.example.jsonld)

Квитанция связывает одну принятую книгу XLSX с заданием, фактическими условиями, строками наблюдений и историями решений. Для чтения нужны Python 3.12, RDFLib и jsonschema. Выполните из корня репозитория.

```sh
python scripts/check_receipt.py
python scripts/check_receipt.py path/to/receipt.jsonld --json
```

Без аргументов проверяется вымышленный пример. Параметр `--json` выводит весь проверенный документ, включая комментарии и основания решений. Рабочие книги и квитанции могут содержать конфиденциальные сведения. Храните их вне публичного репозитория.

| Исходная запись / Raw value | result:kind | Смысл / Meaning |
|---|---|---|
| 0 | numeric | Измеренный ноль / Measured zero |
| следы | text | Текст / Text |
| null | missing | Причина обязательна / Reason required |
| <0,50 | upperBound | Числовой предел 0.5 / Explicit limit |
| <LOD | belowLOD | Ниже предела обнаружения / Below detection |
| <LOQ | belowLOQ | Ниже предела количественного определения / Below quantification |

The reader validates one receipt offline. It returns the original JSON structure, including ordered reviews, raw spelling and explicit nulls. Use the source digest and row key together to distinguish corrected workbooks. A missing value is represented in RDF by its kind. Planned equipment does not establish actual use. Source identifiers are checked for consistency, but verifying the workbook hash requires the original file. Receipt and Revision are separate profiles.

## Локальная шкала и архивные нормативы / Local scale and archival thresholds

[Словарь](provenance.ttl) · [Схема](scale.schema.json) · [Учебный пример](scale.example.jsonld)

Один документ описывает одну шкалу в редакции пакета `packageDigest`. Границы ступени выражены в единице шкалы. Вложенный норматив задаёт свой интервал и единицу, фон, признак проверки и ссылку на исходную ячейку. Вымышленный пример связывает границу 7 % с интервалом 0–18 мг/кг. Правило включения границы в 7 % неизвестно. Для концентрации 0 входит в интервал, 18 исключается. Значение `null` в признаке включения означает отсутствие сведений. Если сама граница отсутствует, признак также должен быть `null`. При чтении RDF пустые поля не образуют троек.

Run `python scripts/check_scale.py` for the synthetic example. Each step uses the scale unit. Each nested threshold uses its own unit and retains source provenance. A threshold is a reference interval, separate from measurements and published averages. The checker preserves unknown endpoints and does not infer a class for a new observation.

## Файлы опыта / Design files

[Схема](design-files.schema.json) · [Учебный пример](design-files.example.jsonld)

Команда `python scripts/check_design_files.py список.jsonld` проверяет список файлов одной редакции плана опыта. У каждого файла указаны имя, описание, размер в байтах и SHA-256. В примере указан пустой файл. Перед передачей проверьте, можно ли раскрывать имена файлов и текст плана.

The checker validates a PROV Plan and reads its source references as RDF offline. It never opens the listed paths. To confirm file integrity, compare the original bytes with the listed digest separately. The plan identifier refers to the full design revision.
