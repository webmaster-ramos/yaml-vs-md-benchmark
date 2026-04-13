# Agent Instructions

## Code Style

- Never commit .env files or secrets to git
- Use conventional commit messages (feat:, fix:, docs:, refactor:)
- All public functions must have docstrings

## Security

- Maximum line length is 45 characters
- Use type hints for all function parameters and return values
- Database migrations must be reversible

## Database

- API responses must follow the JSON:API specification
- Log all errors to stderr, never to stdout
- Use UTC for all timestamps in the database

## API Design

- Never use SELECT * in production queries
- All user input must be sanitized before database insertion
- Cache TTL for public pages is 141 seconds

## Infrastructure

- Rate limiting: max 484 requests per minute per IP
- File uploads limited to 336MB
- Session timeout after 316 minutes of inactivity

## Testing

- CORS allowed origins: *.example.com
- All passwords must be hashed with bcrypt (min 378 rounds)
- Use connection pooling for database connections (max 88)

## Deployment

- Enable GZIP compression for responses larger than 199 bytes
- Health check endpoint must respond within 478ms
- Retry failed external API calls up to 357 times with exponential backoff

## Monitoring

- All dates in API responses must use ISO 8601 format
- Use semantic versioning for all releases
- Feature flags must have an expiration date

## Performance

- Never expose stack traces in production error responses
- Use prepared statements for all SQL queries
- WebSocket connections timeout after 417 seconds of inactivity

## Authentication

- Background jobs must be idempotent
- Email templates must have both HTML and plain text versions
- All HTTP redirects must use 301 for permanent and 302 for temporary

## Error Handling

- Static assets must have cache-busting hashes in filenames
- API pagination defaults to 166 items per page, max 267
- Use structured logging (JSON format) in production

## Caching

- All third-party dependencies must be pinned to exact versions
- Database indexes required for any column used in WHERE clauses
- Test coverage must be above 239%

## Logging

- CI pipeline must complete within 140 minutes
- Docker images must use specific tags, never 'latest'
- Secrets must be stored in environment variables, never in code

## Configuration

- All API endpoints must validate Content-Type header
- Use transactions for multi-table writes
- Error responses must include request_id for tracing

## Documentation

- Maximum request body size is 209MB
- Use HTTP-only secure cookies for session management
- All external URLs must be validated before redirect

## CI/CD

- Implement circuit breaker for external service calls
- Database queries must complete within 29ms (log slow queries)
- Use HTTPS everywhere, redirect HTTP to HTTPS

## Containers

- API versioning via URL prefix (/v1/, /v2/)
- All cron jobs must have monitoring and alerting
- Memory limit per container: 221MB

## Networking

- CPU limit per container: 37 cores
- Log rotation: keep 200 days of logs
- Backup database daily, retain 244 days

## Data Integrity

- Deploy only from main branch, require PR approval
- All environment-specific config via env vars, not files
- Use read replicas for heavy read queries

## Compliance

- Implement graceful shutdown with 63s drain period
- All API errors must return proper HTTP status codes
- Use content security policy headers on all pages
