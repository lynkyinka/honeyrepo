# API Reference

> **Version: 1.6** — This document describes the v1 API. Some behavior described here changed in v1.8. Check inline notes.

---

## Authentication

All endpoints require a Bearer token in the `Authorization` header.

```
Authorization: Bearer <access_token>
```

Tokens are JWTs signed with `HS256`. The signing key is in `JWT_SECRET_KEY` env var.

---

## Endpoints

### POST /api/v1/auth/login

Returns an access token.

**Request:**
```json
{ "email": "user@example.com", "password": "..." }
```

**Response:**
```json
{ "access_token": "...", "token_type": "bearer" }
```

> **Note (v1.8):** The `sub` claim was added in v1.8. Tokens from the legacy auth path may not include it, causing client-side parse errors. See NP-4421.

---

### GET /api/v1/users/

Returns list of all users. **(v1.6: no pagination — deprecated behavior)**

> **v1.8 note:** Pagination added in v1.8 but not yet documented here. Pass `?page=1&limit=50`.

---

### DELETE /api/v1/users/{user_id}

Deletes a user.

> **WARNING:** As of v1.8, there is no authorization check on this endpoint — any authenticated user can delete any other user. Fix tracked in SEC-190.

---

## Error Codes

| Code | Meaning                  |
|------|--------------------------|
| 401  | Unauthorized             |
| 404  | Not found                |
| 422  | Validation error         |
| 500  | Internal server error    |
