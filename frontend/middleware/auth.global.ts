export default defineNuxtRouteMiddleware((to, from) => {
  const auth = useAuth();

  // Define public routes that don't need authentication
  const publicRoutes = ['/', '/auth/login', '/auth/register', '/coming-soon', '/coming_soon'];

  // Check if the current route is public (or a subpath of a public route like /public/...)
  const isPublic = publicRoutes.includes(to.path) || to.path.startsWith('/public/');

  // If not authenticated and trying to access a protected route
  if (!auth.isAuthenticated.value && !isPublic) {
    return navigateTo('/auth/login');
  }

  // If already authenticated and trying to access login/register
  if (auth.isAuthenticated.value && (to.path === '/auth/login' || to.path === '/auth/register')) {
    return navigateTo('/dashboard');
  }
});
