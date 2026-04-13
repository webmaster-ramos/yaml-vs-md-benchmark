# Agent Instructions

## Code Style

- Never commit .env files or secrets to git
- Use conventional commit messages (feat:, fix:, docs:, refactor:)

## Security

- All public functions must have docstrings
- Maximum line length is 119 characters

## Database

- Use type hints for all function parameters and return values
- Database migrations must be reversible

## API Design

- API responses must follow the JSON:API specification
- Log all errors to stderr, never to stdout

## Infrastructure

- Use UTC for all timestamps in the database
- Never use SELECT * in production queries
