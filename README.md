# Japanese Learning App

Web app for learning Japanese by reading. Texts go through a morphological analysis pipeline and are displayed with furigana, and each word can be selected to see its details.

**Status:** in active development.

<!-- Add a screenshot of the reading page here:
![Reading page](docs/images/reader.png)
-->

## Features

**Available**
- Text catalog and reading page
- Furigana shown above words that contain kanji
- Word selection with reading details
- Morphological analysis and grouping of verbs and nouns
- API to publish and retrieve processed texts

**Planned**
- Dictionary meanings and examples (the sidebar currently shows placeholder content)
- User accounts and authentication
- Personal vocabulary and spaced repetition

## Architecture

```mermaid
flowchart LR
    Raw[Japanese text] --> Processing[Text processing<br>Python + fugashi]
    Processing -->|HTTP| API[Back end<br>NestJS]
    API --> DB[(PostgreSQL)]
    Web[Front end<br>React] -->|HTTP| API
```

| Folder | Contents | Technologies |
|---|---|---|
| `backend/` | REST API, organized as a modular monolith | NestJS, TypeScript, Prisma, PostgreSQL |
| `frontendWeb/` | Web client | React, Vite, TanStack Query, React Router |
| `textProcessing/` | Morphological analysis and token grouping | Python, fugashi, UniDic |
| `docs/` | Architecture, data model, and planning | |

## API

| Method | Route | Description |
|---|---|---|
| `GET` | `/reader/texts?userId=` | Lists a user's texts |
| `GET` | `/reader/texts/:textId?userId=` | Returns a text |
| `POST` | `/internal/api/v1/reader/texts/publication` | Receives a processed text |

## Tests

**Back end** (Node.js 22.12 or later):

```bash
cd backend
npm install
npm test
```

**Text processing** (the UniDic dictionary is a separate, large download):

```bash
cd textProcessing
pip install -r requirements.txt
python -m unidic download
python -m pytest
```

## Documentation

The documents below are in Portuguese.

- [Modules](docs/Modules.md): responsibilities and boundaries
- [Architecture decisions](docs/Architectures.md): stack and rationale
- [Data model](docs/DataModel.md): tables, constraints, and indexes
- [Communication contract](docs/CommunicationContract.md): payloads, states, and errors
- [Implementation plan](docs/ImplementationPlan.md): MVP scope and next steps

## License

[GPL-3.0](LICENSE)
