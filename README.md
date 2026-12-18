# PgStack SQLAlchemy Example

You can find a demo and detailed documentation here https://pgstack.io/docs.

## System Dependencies

* Devbox
  * PostgreSQL
  * Python
  * Bun

## Installation

```
make init
make up-services
make create
cp server/.env.sample server/.env
```

## Development

```
make install
make migrate
make up
```
