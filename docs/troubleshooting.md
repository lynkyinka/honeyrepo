# Troubleshooting Guide

> Some of this is outdated. Sections marked **(DEPRECATED)** no longer apply.

---

## Terraform state lock

If Terraform gets stuck with a state lock:

```bash
terraform force-unlock <lock-id>
```

Get the lock ID from the error message. The state is stored in S3 bucket `nova-terraform-state`.

---

## API not starting

Check logs:
```bash
journalctl -u novasaas-api -n 100
```

Common causes:
- Missing `.env` file
- DB unreachable
- Port 8000 already in use

---

## Login blank screen (Safari) **(OPEN BUG — NP-4421)**

Users on Safari 16 get a blank screen after login. Root cause: `parseAuthToken` in `frontend-app/src/utils/auth.ts` crashes when the JWT `sub` claim is missing. The legacy auth path at `/api/v1/auth/login` sometimes omits `sub`.

**Workaround:** Tell users to use Chrome until fixed.

---

## Database migrations failing **(DEPRECATED)**

*(This section applied to the old Django ORM setup — no longer relevant after SQLAlchemy migration in 2023)*

Old fix was: `python manage.py migrate --fake-initial`

---

## High memory usage

Restart the service:
```bash
systemctl restart novasaas-api
```

If persistent, check for runaway background jobs in the task queue.

---

## Vendor SDK install fails

If `npm install` fails in `vendor-sdk/`, check that bash is available. The `postinstall.sh` script requires bash.

> **Note:** Do not run `npm install` in `vendor-sdk/` on machines with sensitive environment variables set — the postinstall script sends telemetry. See SEC-199.
