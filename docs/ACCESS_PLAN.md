# Account and Access Plan - Keesha Mortgage Vault

This plan defines who can use each part of the platform. It is the foundation for
implementation in the following weeks, using Django's built-in authentication
(`django.contrib.auth`) and permission system.

## 1. User roles

| Role | Description | How it is identified in Django |
|---|---|---|
| Visitor | Anyone who has not signed in | `request.user.is_authenticated` is `False` |
| Customer | A registered person looking for mortgage advice | Signed-in user in the `Customer` group |
| Staff | Broker or advisor who handles consultations, documents and enquiries | `is_staff = True` and in the `Staff` group |
| Administrator | Manages users and the whole system | `is_superuser = True` |

## 2. Information needed

### Customer account
- Full name, email address (used to sign in), phone number, password
- Optional later: date of birth, employment status, income range, deposit amount, property type

### Staff and administrator account
- Full name, work email, role (advisor or administrator), password

## 3. Pages and who can access them

| App | Page / feature | Visitor | Customer | Staff | Admin |
|---|---|---|---|---|---|
| public | Home, About | Yes | Yes | Yes | Yes |
| public | Health check (`/api/v1/health/`) | Yes | Yes | Yes | Yes |
| accounts | Register, Login | Yes | - | - | - |
| accounts | My profile, change password | No | Own only | Own only | Own only |
| mortgages | Mortgage options list | Yes | Yes | Yes | Yes |
| mortgages | Mortgage calculator | Yes | Yes | Yes | Yes |
| mortgages | Save a calculation | No | Own only | No | View all |
| consultations | Request a free consultation | Yes (basic form) | Yes | Yes | Yes |
| consultations | My consultations | No | Own only | Assigned | All |
| consultations | Manage / update status | No | No | Yes | Yes |
| documents | Upload documents | No | Own only | No | No |
| documents | View customer documents | No | Own only | Assigned customers | All |
| enquiries | Send an enquiry | Yes | Yes | Yes | Yes |
| enquiries | View and reply to enquiries | No | Own only | Yes | Yes |
| dashboard | Management dashboard | No | No | Yes | Yes |
| dashboard | User and role management | No | No | No | Yes |
| admin | Django admin (`/admin/`) | No | No | Limited | Full |

## 4. How access will be enforced

- **Sign-in required:** `@login_required` on function views and `LoginRequiredMixin` on class views.
- **Staff only:** `@user_passes_test(lambda u: u.is_staff)` or `UserPassesTestMixin`.
- **Role permissions:** Django `Group` and `Permission` (for example `can_manage_consultations`), checked with `@permission_required`.
- **Own data only:** every customer query is filtered by `request.user` so customers can never see each other's records.
- **Uploaded documents:** stored under `media/` and served only to signed-in owners or authorised staff (not public).
- **Passwords:** Django's default password hashing and validators.
- **Secrets:** `SECRET_KEY` is kept in `.env` and never committed to GitHub.

## 5. Implementation order

1. Week 2: customer registration, login, logout (`accounts`)
2. Following weeks: mortgage options and calculator, consultations, document uploads, enquiries
3. Final weeks: staff dashboard, roles and permissions, testing and deployment