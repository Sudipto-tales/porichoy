# Porichoy User Workflow

## 1. Discovery & Entry
- **Land**: User arrives at the Landing Page (`index.vue`).
- **Waitlist**: User submits their email via the "Notify Me" form.
- **Confirmation**: A confirmation email is sent via `Nodemailer`.
- **Navigation**: User explores the public app via the `Nav` component.

## 2. Workspace Access
- **Dashboard**: User enters the Dashboard (`dashboard.vue`) to view projects.
- **Project Selection**: User chooses to create/edit a "Resume" or "Portfolio".

## 3. Resume/Portfolio Creation
- **Editor Entry**: User navigates to `editor/resume/[id]`.
- **Data Input**: User fills in forms (Name, Title, Summary, etc.).
- **Live Preview**: The right-hand panel renders the design in real-time.
- **Styling**: User adjusts colors and layouts dynamically.

## 4. Saving & Exporting
- **Drafting**: User clicks "Save Draft".
- **Local Storage**: Data is serialized and saved to `localStorage` under a unique project ID.
- **Persistence**: Upon re-entry, the `onMounted` hook hydrates the state from `localStorage`.
- **Export (Planned)**: User clicks "Export PDF" (UI-only for now).

## 5. Account Management
- **Settings**: User adjusts profile preferences in `settings.vue`.
- **Starred/Saved**: User organizes favorite templates or designs via `saved.vue` and `useStarred.js`.
