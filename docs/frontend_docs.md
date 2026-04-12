# Porichoy Frontend Documentation

## Overview
The Porichoy frontend is a high-performance web application built with **Nuxt 4** (running in Nuxt 3 compatibility mode) and **Vue 3**. It is designed to be a premium, elite workspace for creating professional identities (Resumes and Portfolios).

## Tech Stack
- **Framework**: Nuxt 4 / Vue 3
- **Styling**: Tailwind CSS (Custom Dark Mode support)
- **State Management**: Reactive Composables (e.g., `useResumeStore`)
- **Graphics/Canvas**: Konva.js & Vue-Konva
- **Image Processing**: Cropperjs
- **Icons**: Font Awesome 6 & Lucide-style iconography
- **Typography**: Plus Jakarta Sans

## Directory Structure
- `/pages`: Routing configuration (Landing, Dashboard, Editor, Portfolios, Resumes).
- `/components`: UI building blocks (AppNavBar, AppSideBar, Cards, Studio components).
- `/composables`: Business logic and state (Canvas export, Starred items, Theme management).
- `/server`: Integrated API routes and server-side utilities.
- `/assets`: Global CSS and theme definitions.

## Key Modules

### 1. Landing Page (`index.vue`)
The entry point featuring a "Platform Alpha" notification, email subscription form, and SEO-optimized metadata.

### 2. Dashboard (`dashboard.vue`)
A centralized hub for users to manage their saved designs, viewed recently, and starred items. It uses a custom `dashboard-layout`.

### 3. Editor (`editor/`)
Advanced editing suite for:
- **Resumes**: Drag-and-drop or form-based data entry with real-time preview.
- **Portfolios**: (Planned/In-progress) Interactive portfolio builder.
- **Local Persistence**: Designs are currently saved to `localStorage` for immediate availability without a database.

### 4. Studio (`studio/`)
Dedicated space for creative assets and advanced layout configurations.

## API Integration (Frontend Side)
The frontend communicates with the internal server via `$fetch`:
- `POST /api/subscribe`: Submit email for waitlist notification.
- `POST /api/submit-test`: Submit multipart form data for testing/reporting.

## Layout System
- `default.vue`: Standard layout for public pages.
- `dashboard-layout.vue`: Sidebar-based layout for authenticated/internal workspaces.
