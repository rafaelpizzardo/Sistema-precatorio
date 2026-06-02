# DECISIONS.md — Kuará

## S01 — Configuração
- Optamos por A4 como page size padrão
- MariaDB charset: utf8mb4_unicode_ci

## S08 — Auth
- Refresh token: HttpOnly cookie, não no body
- bcrypt rounds: 12
