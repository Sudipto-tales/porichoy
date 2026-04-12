# Future Scope for Porichoy

## 1. Move to Centralized Persistence
- **Current**: LocalStorage + Local Files.
- **Future**: Integrate a database (Supabase, Firebase, or a dedicated PostgreSQL/Prisma setup) to allow users to access their designs from any device.

## 2. Authentication & User Profiles
- Implement **Nuxt Auth** or **Supabase Auth**.
- Allow social logins (Google, GitHub).
- User roles (Free vs. Premium templates).

## 3. Server-Side Exporting
- Implement **Puppeteer** or **Winston/Playwright** on the server to generate high-fidelity PDFs.
- Add support for high-resolution PNG/SVG exports.

## 4. Template Marketplace
- Establish a "Studio" where designers can submit resume/portfolio templates.
- Category-based filtering (Minimalist, Creative, Executive, etc.).

## 5. Deployment & Scalability
- Migrate the `frontend/server` logic to a standalone backend if complexity grows.
- Use **AWS S3** or **Cloudinary** for image storage instead of local `/assets/testing`.

## 6. AI-Powered Content Generation
- Integrate OpenAI/Claude API to help users write professional summaries and job descriptions based on their title.
- Auto-layout adjustment based on content length.

## 7. Public Portfolios
- Allow users to "publish" their portfolios to a public URL (e.g., `porichoy.com/u/user-name`).
- SEO-optimized public views for portfolios.
