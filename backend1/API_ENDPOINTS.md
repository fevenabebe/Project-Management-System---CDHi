# API Endpoints Documentation

## Base URL
```
http://127.0.0.1:8000/api
```

---

## Authentication Endpoints

### 1. Login / Get Token
- **URL:** `/api/token/`
- **Method:** `POST`
- **Body:**
  ```json
  {
    "email": "test@cdhi.com",
    "password": "Cdhi@123"
  }
  ```
- **Response:**
  ```json
  {
    "access": "access_token_here",
    "refresh": "refresh_token_here"
  }
  ```

### 2. Refresh Token
- **URL:** `/api/token/refresh/`
- **Method:** `POST`
- **Body:**
  ```json
  {
    "refresh": "refresh_token_here"
  }
  ```

### 3. Register
- **URL:** `/api/register/`
- **Method:** `POST`
- **Body:**
  ```json
  {
    "email": "user@example.com",
    "username": "username",
    "password": "password",
    "password2": "password"
  }
  ```

---

## User Endpoints

### 4. List Users
- **URL:** `/api/users/`
- **Method:** `GET`
- **Auth:** Required

### 5. Dashboard
- **URL:** `/api/dashboard/`
- **Method:** `GET`
- **Auth:** Required

### 6. Test Endpoint
- **URL:** `/api/test/`
- **Method:** `GET`
- **Auth:** Required

---

## Project Endpoints

### 7. List/Create Projects
- **URL:** `/api/project/`
- **Methods:** `GET`, `POST`
- **Auth:** Required

### 8. Project Detail
- **URL:** `/api/project/<id>/`
- **Methods:** `GET`, `PUT`, `PATCH`, `DELETE`
- **Auth:** Required

### 9. Team Members
- **URL:** `/api/teammembers/`
- **Methods:** `GET`, `POST`
- **Auth:** Required

---

## Activity Endpoints

### 10. List/Create Activities
- **URL:** `/api/activitylist/`
- **Methods:** `GET`, `POST`
- **Auth:** Required

### 11. Activity Detail
- **URL:** `/api/activitylist/<id>/`
- **Methods:** `GET`, `PUT`, `PATCH`, `DELETE`
- **Auth:** Required

---

## Task Endpoints

### 12. List/Create Tasks
- **URL:** `/api/tasklist/`
- **Methods:** `GET`, `POST`
- **Auth:** Required

### 13. Task Detail
- **URL:** `/api/tasklist/<id>/`
- **Methods:** `GET`, `PUT`, `PATCH`, `DELETE`
- **Auth:** Required

### 14. Tasks by Activity
- **URL:** `/api/taskslist/byactivity/<activity_id>/`
- **Method:** `GET`
- **Auth:** Required

---

## Task Member Endpoints

### 15. List/Create Task Members
- **URL:** `/api/taskmembers/`
- **Methods:** `GET`, `POST`
- **Auth:** Required

### 16. Task Member Detail
- **URL:** `/api/taskmembers/<assigned_to>/<task>/`
- **Methods:** `GET`, `PUT`, `PATCH`, `DELETE`
- **Auth:** Required

---

## Task Checklist Endpoints

### 17. List/Create Checklist Items
- **URL:** `/api/taskchecklist/`
- **Methods:** `GET`, `POST`
- **Query Params:** `?task=<task_id>`
- **Auth:** Required

### 18. Checklist Item Detail
- **URL:** `/api/taskchecklist/<id>/`
- **Methods:** `GET`, `PUT`, `PATCH`, `DELETE`
- **Auth:** Required

---

## Task Attachment Endpoints

### 19. List/Create Task Attachments
- **URL:** `/api/task-attachments/`
- **Methods:** `GET`, `POST`
- **Content-Type:** `multipart/form-data` (for file uploads)
- **Auth:** Required

### 20. Task Attachment Detail
- **URL:** `/api/task-attachments/<id>/`
- **Methods:** `GET`, `PUT`, `PATCH`, `DELETE`
- **Auth:** Required

### 21. Download File
- **URL:** `/api/download/<file_name>/`
- **Method:** `GET`
- **Auth:** Required

---

## Event Endpoints

### 22. List/Create Events
- **URL:** `/api/events/`
- **Methods:** `GET`, `POST`
- **Auth:** Required

### 23. Event Detail
- **URL:** `/api/events/<id>/`
- **Methods:** `GET`, `PUT`, `PATCH`, `DELETE`
- **Auth:** Required

---

## Notification Endpoints

### 24. List/Create Notifications
- **URL:** `/api/notifications/`
- **Methods:** `GET`, `POST`
- **Auth:** Required

### 25. Notification Detail
- **URL:** `/api/notifications/<id>/`
- **Methods:** `GET`, `PUT`, `PATCH`, `DELETE`
- **Auth:** Required

---

## Todo Endpoints

### 26. List/Create Todos
- **URL:** `/api/todos/`
- **Methods:** `GET`, `POST`
- **Auth:** Required

### 27. Todo Detail
- **URL:** `/api/todos/<id>/`
- **Methods:** `GET`, `PUT`, `PATCH`, `DELETE`
- **Auth:** Required

---

## Issue Endpoints

### 28. List/Create Issues
- **URL:** `/api/issues/`
- **Methods:** `GET`, `POST`
- **Query Params:** `?task=<task_id>`
- **Auth:** Required

### 29. Issue Detail
- **URL:** `/api/issues/<id>/`
- **Methods:** `GET`, `PUT`, `PATCH`, `DELETE`
- **Auth:** Required

---

## Issue Reply Endpoints

### 30. Create Issue Reply
- **URL:** `/api/issue-replies/`
- **Method:** `POST`
- **Body:**
  ```json
  {
    "issue": 1,
    "reply_text": "Reply text here"
  }
  ```
- **Auth:** Required

### 31. Issue Reply Detail
- **URL:** `/api/issue-replies/<id>/`
- **Methods:** `GET`, `PUT`, `PATCH`, `DELETE`
- **Auth:** Required

---

## Test/Debug Endpoints

### 32. Book List (Test)
- **URL:** `/api/books/`
- **Methods:** `GET`, `POST`

### 33. Book Detail (Test)
- **URL:** `/api/books/<id>/`
- **Methods:** `GET`, `PUT`, `PATCH`, `DELETE`

---

## Frontend-Backend Endpoint Mapping

| Frontend Call | Backend URL | Status |
|--------------|-------------|--------|
| `/api/token/` | `/api/token/` | ✅ Match |
| `/api/token/refresh/` | `/api/token/refresh/` | ✅ Match |
| `/api/register/` | `/api/register/` | ✅ Match |
| `/api/users/` | `/api/users/` | ✅ Match |
| `/api/project/` | `/api/project/` | ✅ Match |
| `/api/activitylist/` | `/api/activitylist/` | ✅ Match |
| `/api/tasklist/` | `/api/tasklist/` | ✅ Match |
| `/api/taskmembers/` | `/api/taskmembers/` | ✅ Match |
| `/api/teammembers/` | `/api/teammembers/` | ✅ Match |
| `/api/task-attachments/` | `/api/task-attachments/` | ✅ Match |
| `/api/events/` | `/api/events/` | ✅ Match |
| `/api/notifications/` | `/api/notifications/` | ✅ Match |
| `/api/todos/` | `/api/todos/` | ✅ Match |
| `/api/issues/` | `/api/issues/` | ✅ Match |
| `/api/issue-replies/` | `/api/issue-replies/` | ✅ Match |
| `/api/taskchecklist/` | `/api/taskchecklist/` | ✅ Match |
| `/api/download/` | `/api/download/` | ✅ Match |

---

## Authentication

All endpoints except `/api/token/` and `/api/register/` require authentication.

### Using Bearer Token
Add the following header to all authenticated requests:
```
Authorization: Bearer <access_token>
```

### Frontend Implementation
The frontend uses `useAxios` hook which automatically:
- Adds the Bearer token to requests
- Refreshes the token when expired
- Handles authentication errors

---

## CORS Configuration

The backend is configured to allow all origins in development:
```python
CORS_ALLOW_ALL_ORIGINS = True
```

**Note:** This should be restricted in production to specific frontend domains.

---

## Media Files

Uploaded files are accessible at:
```
http://127.0.0.1:8000/media/<file_path>
```

Example:
```
http://127.0.0.1:8000/media/user_images/profile.jpg
http://127.0.0.1:8000/media/project_files/document.pdf
```

---

## Testing with cURL

### Get Token
```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@cdhi.com","password":"Cdhi@123"}'
```

### Get Projects (Authenticated)
```bash
curl -X GET http://127.0.0.1:8000/api/project/ \
  -H "Authorization: Bearer <your_access_token>"
```

---

## Status Codes

- `200 OK` - Request successful
- `201 Created` - Resource created successfully
- `204 No Content` - Resource deleted successfully
- `400 Bad Request` - Invalid data
- `401 Unauthorized` - Authentication required or failed
- `403 Forbidden` - Insufficient permissions
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

---

**Last Updated:** $(date)
**All endpoints are now synchronized between frontend and backend!** ✅

