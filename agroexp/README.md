# Цифровая тень агроэксперимента

| Файл зеркала | Что в нём искать |
|---|---|
| [Контракт цифровой тени опыта](contract/soil/CONTRACT_DIGITAL_SHADOW.md) | Состав выгрузки, статусы значений, журнал исправлений, паспорт почвы и реестр проблем постановки опыта |
| [JSON Schema](contract/soil/reference/shadow.schema.json) | Поля и ограничения для проверки `shadow.json` |
| [Онтология RDF](contract/soil/reference/ontology.ttl) | Классы опыта, наблюдений и связей между ними |

## Источник зеркала

Версия контракта — **1.4.0**. Для всех трёх файлов подтверждено побайтовое совпадение с [каталогом contracts в ревизии cca `7d64b6e`](https://github.com/romanbabenkorostov-ux/cca/tree/7d64b6e10685ca4c5a84d6c45b46c5debcf9869c/contracts).

Эталон ведётся в `cca`, где также находится код экспорта (`core/twin/` и `core/soil_lab/`). При синхронизации скопируйте документ из `contracts/CONTRACT_DIGITAL_SHADOW.md` и оба эталона из `contracts/digital_shadow/` в соответствующие пути зеркала. В том же изменении обновите версию и ссылку на проверенный исходный коммит.
