# Porichoy Backend Documentation (Integrated Server)

## Overview
The "Backend" of Porichoy currently resides within the Nuxt application as an integrated **Nitro** server. This handles API requests, email notifications, and file system operations without requiring a separate server instance.

## Tech Stack
- **Engine**: Nitro (Nuxt Server)
- **Protocol**: HTTP/JSON & Multipart/FormData
- **Utilities**: `h3` (H3 Event Handler)
- **Email**: Nodemailer
- **Storage**: Fluid FS (Local JSON and file storage)

## API Endpoints

### 1. Subscribe API
- **Endpoint**: `POST /api/subscribe`
- **Description**: Registers a user's email for the waitlist/newsletter.
- **Payload**: `{ "email": "string" }`
- **Logic**: Uses `useMailService` (internal utility) to send a confirmation email via Nodemailer.

### 2. Submit Test API
- **Endpoint**: `POST /api/submit-test`
- **Description**: Handles file uploads and data logging for testing/reporting.
- **Payload**: `multipart/form-data` (Files + Text fields)
- **File Storage**: Saves uploaded files to `/assets/testing/` with a timestamp-prefixed filename.
- **Logging**: Appends the submission metadata to `reports.json` in the same directory.

## Persistence Strategy
- **File System**: Currently, data is persisted to the local filesystem in JSON format (`reports.json`).
- **Client-Side**: User-specific designs are stored in the browser's `localStorage`.

## Needed APIs (Future Development)
To transition from a prototype to a full production system, the following APIs are recommended:
1. **Authentication**: `POST /api/auth/signup`, `POST /api/auth/login`, `POST /api/auth/logout`.
2. **Design Management**:
   - `GET /api/designs`: List all saved resumes/portfolios.
   - `POST /api/designs`: Save a new design.
   - `PUT /api/designs/:id`: Update an existing design.
   - `DELETE /api/designs/:id`: Remove a design.
3. **Template Library**: `GET /api/templates`.
4. **PDF Generation**: `POST /api/export/pdf`: Server-side PDF rendering using Puppeteer or similar.
