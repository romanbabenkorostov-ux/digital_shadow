# Asset digital shadow (dsv)

[Русский](README.md) · **English**

An asset digital shadow brings together identified assets, their condition and use, rights, restrictions, parties, history and sources. A project snapshot records which information applied on a selected date. For a valuation, the valuer groups the selected rights into a lot, specifies the valuation date and assigns uncertainty classes to that lot. [dsv ontology 0.1.0 (draft), RDF Turtle](ontology/dsv.ttl).

Margarita R. Babenko and Roman V. Babenko describe the method in “Elements of Offensive Economic Security in Valuation Activities Using the Digital Shadow of an Asset.”

## How a project is delivered

[Download the presentation for asset digital shadow users (PDF, in Russian)](digital_shadow_active.pdf).

In the delivery reviewed here, the recipient opens an HTML file containing project data, a map, history and asset schedules. A companion KMZ contains outlines and photographs. If the browser prompts for the layer, select the KMZ manually. The HTML can generate a photo report, an inspection inventory or a schedule for a selected lot. The delivery manifest lists each file in the revision, its size and its SHA-256 digest. [Illustrative delivery manifest (Russian)](docs/delivery-passport.txt) · [RDF project snapshot](examples/project.ttl).

The delivery for the inspection of 23 September 2026 contains 67 assets and two lot records. The HTML was prepared on 26 October. The paper covers 71 assets and three valuation scenarios. The classes and values below refer to the paper’s example.

## Secured lending lifecycle

The roadmap follows the owner preparing the asset digital shadow (DCV) and the bank accepting the lot as collateral. If the borrower defaults, the parties use the original snapshot to prepare the lot for sale. The final stages cover handover to the auction organizer, transfer of rights to the buyer and operational handover to the buyer’s teams. [Roadmap from collateral preparation to buyer handover (in Russian)](docs/collateral-lending-roadmap.md).

## Reading the uncertainty classes

The Russian-language Excel workbook supports up to five alternative lots. Complete each lot’s evidence checklist to calculate its uncertainty classes, simulate a coverage interval using Monte Carlo sampling and generate a passage for the valuation report. Start with the “Порядок работы” worksheet. [Download the valuation workbook](valuation/DSV_valuation.xlsx).

The workbook for Russian Excel 2016 includes three examples from the paper: the poultry farm and slaughterhouse together (RUB 800 million, class 3), the poultry farm (RUB 580 million, class 3), and the slaughterhouse (RUB 220 million, class 4). For an actual valuation, select “Рабочая оценка” on the “Лоты” sheet. The fourth and fifth lot columns are available for additional scenarios.

On the snapshot date, each applicable axis receives a class from 5 (highest uncertainty) to 1 (lowest). The RDF data uses the Cyrillic axis identifiers shown below.

| Axis | Subject | Evidence used to assign a class |
|---|---|---|
| О | Asset | Composition, technical condition, use and maturity of technical documentation |
| П | Rights and restrictions | Register of rights, encumbrances, restrictions on asset use and disclosure of supporting documents |
| И | History and relationships | Dates of events, transfers of rights, beneficiaries' roles and supporting contracts |
| М | Material and energy balance | For production facilities, design estimates, accounting records or measurements of resource flows by process node and period |

The lot takes the highest class number among the applicable axes. Valuation can begin when the class number on each applicable axis is at or below its agreed threshold. The paper uses class 5 as the default threshold. The parties may choose class 3 for collateral valuation. If an axis is inapplicable, the snapshot records the reason. If an applicable axis has yet to receive a class, the overall lot class remains undetermined.

The indicative range associated with a class requires calibration. The valuer calculates the coverage interval separately using a valuation model and reports its coverage probability.

## Example snapshot

The pump lot comprises the ownership right as of 31 March 2026. The operator declared the equipment and ownership (О5, П5). A chronology records the acquisition and commissioning dates (И4). The design balance gives a standard electricity consumption of 1,240 kWh for March (М4). The lot's overall class is 5, which meets the default threshold. A threshold of 3 would require additional evidence on all four axes. [Pump snapshot](examples/pump.ttl).

The same snapshot lists three synthetic documents and a separate valuation result. Assuming a uniform distribution from RUB 80,000 to RUB 120,000, the point estimate is RUB 100,000 and the central 90% coverage interval is RUB 82,000 to RUB 118,000. [Vocabulary and data entry rules (Russian)](docs/ontology_classes.md).

The pump retains its UUIDv7 WEL-CARD identifier when ownership changes. The SHA-256 digest lets the recipient verify that the snapshot file matches the one recorded at handover. [Example checksum (Russian)](docs/ontology_classes.md#идентификация-и-передача-среза).

## Terms of use

Roman V. Babenko is the author and rights holder of the dsv ontology. CC BY-NC-SA 4.0 applies by default to the ontology and its examples in `ontology/` and `examples/`. These materials may be shared and adapted for non-commercial purposes with attribution. Adaptations must be distributed under the same terms. [Full license](LICENSE) · [License summary](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en).

### Commercial use

Roman V. Babenko grants a separate commercial license by written agreement for uses including paid valuation, consulting and IT services. Under the agreement, he reviews how the ontology is applied, including how valuers and clients complete the digital shadow, assign classes on the four axes and interpret results. He also supports commercial implementation.

The parties agree on the terms in writing. Margarita R. Babenko is a co-author of the paper. For ontology licensing, contact Roman V. Babenko at [babenko@yandex.ru](mailto:babenko@yandex.ru).

## Citation

Babenko, R. V. Asset digital shadow ontology (dsv). Version 0.1.0. CC BY-NC-SA 4.0. [Repository](https://github.com/romanbabenkorostov-ux/digital_shadow).

[Citation metadata](CITATION.cff) · [Publication instructions (Russian)](docs/INSTRUCTION.md).

## Agricultural experiment digital shadow

The ODSES provenance profile records numerical observations from soil experiments. Each observation can be traced to its revision, source files and exact value locations. The laboratory work-order profile also links a design revision to its approval and planned replicates. [ODSES vocabulary, schema and example](odses/README.md).

The agricultural experiment contract, schema and ontology describe the field trial export, measurement provenance and data quality checks. [Agricultural experiment documentation (Russian)](agroexp/README.md).

Digital shadows for business assets — [ekcelo.ru](https://ekcelo.ru/).
