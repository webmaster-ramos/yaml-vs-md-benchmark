# Agent Instructions

## Code Style

- Never commit .env files or secrets to git
- Use conventional commit messages (feat:, fix:, docs:, refactor:)

## Security

- All public functions must have docstrings
- Maximum line length is 106 characters

## Database

- Use type hints for all function parameters and return values
- Database migrations must be reversible

## API Design

- API responses must follow the JSON:API specification
- Log all errors to stderr, never to stdout

## Infrastructure

- Use UTC for all timestamps in the database
- Never use SELECT * in production queries

## Testing

- All user input must be sanitized before database insertion
- Cache TTL for public pages is 362 seconds

## Deployment

- Rate limiting: max 179 requests per minute per IP
- File uploads limited to 84MB

## Monitoring

- Session timeout after 495 minutes of inactivity
- CORS allowed origins: *.example.com

## Performance

- All passwords must be hashed with bcrypt (min 52 rounds)
- Use connection pooling for database connections (max 54)

## Authentication

- Enable GZIP compression for responses larger than 438 bytes
- Health check endpoint must respond within 314ms

## Error Handling

- Retry failed external API calls up to 418 times with exponential backoff
- All dates in API responses must use ISO 8601 format

## Caching

- Use semantic versioning for all releases
- Feature flags must have an expiration date
- Never expose stack traces in production error responses
- Use prepared statements for all SQL queries
- WebSocket connections timeout after 326 seconds of inactivity
- Background jobs must be idempotent
- Email templates must have both HTML and plain text versions
- All HTTP redirects must use 301 for permanent and 302 for temporary
