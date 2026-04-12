/**
 * useAuth — Authentication state and actions composable.
 * Manages JWT tokens in localStorage, user profile, and exposes
 * login/register/logout helpers backed by the FastAPI backend.
 */

const TOKEN_KEY = 'porichoy_access_token'
const REFRESH_KEY = 'porichoy_refresh_token'

export const useAuth = () => {
  const config = useRuntimeConfig()
  const BASE = config.public.apiBase || 'http://localhost:8000'
  const router = useRouter()

  // ── Reactive state ─────────────────────────────────────────────────────────
  const accessToken = useState('auth_access_token', () => {
    if (process.client) return localStorage.getItem(TOKEN_KEY) || null
    return null
  })

  const refreshToken = useState('auth_refresh_token', () => {
    if (process.client) return localStorage.getItem(REFRESH_KEY) || null
    return null
  })

  const user = useState('auth_user', () => null)
  const isLoading = useState('auth_loading', () => false)

  // ── Computed ───────────────────────────────────────────────────────────────
  const isAuthenticated = computed(() => !!accessToken.value)

  // ── Helpers ────────────────────────────────────────────────────────────────
  const _setTokens = (access, refresh) => {
    accessToken.value = access
    refreshToken.value = refresh
    if (process.client) {
      localStorage.setItem(TOKEN_KEY, access)
      localStorage.setItem(REFRESH_KEY, refresh)
    }
  }

  const _clearTokens = () => {
    accessToken.value = null
    refreshToken.value = null
    user.value = null
    if (process.client) {
      localStorage.removeItem(TOKEN_KEY)
      localStorage.removeItem(REFRESH_KEY)
    }
  }

  // ── Auth actions ───────────────────────────────────────────────────────────
  const register = async ({ email, password, full_name }) => {
    isLoading.value = true
    try {
      const data = await $fetch(`${BASE}/api/v1/auth/register`, {
        method: 'POST',
        body: { email, password, full_name },
      })
      return { success: true, data }
    } catch (err) {
      return { success: false, error: err?.data?.detail || 'Registration failed.' }
    } finally {
      isLoading.value = false
    }
  }

  const login = async ({ email, password }) => {
    isLoading.value = true
    try {
      const data = await $fetch(`${BASE}/api/v1/auth/login`, {
        method: 'POST',
        body: { email, password },
      })
      _setTokens(data.access_token, data.refresh_token)
      await fetchMe()
      return { success: true }
    } catch (err) {
      return { success: false, error: err?.data?.detail || 'Login failed.' }
    } finally {
      isLoading.value = false
    }
  }

  const logout = () => {
    _clearTokens()
    router.push('/')
  }

  const fetchMe = async () => {
    if (!accessToken.value) return null
    try {
      const data = await $fetch(`${BASE}/api/v1/auth/me`, {
        headers: { Authorization: `Bearer ${accessToken.value}` },
      })
      user.value = data
      return data
    } catch {
      _clearTokens()
      return null
    }
  }

  const updateProfile = async (payload) => {
    isLoading.value = true
    try {
      const data = await $fetch(`${BASE}/api/v1/auth/me`, {
        method: 'PATCH',
        headers: { Authorization: `Bearer ${accessToken.value}` },
        body: payload,
      })
      user.value = data
      return { success: true, data }
    } catch (err) {
      return { success: false, error: err?.data?.detail || 'Update failed.' }
    } finally {
      isLoading.value = false
    }
  }

  return {
    accessToken,
    refreshToken,
    user,
    isLoading,
    isAuthenticated,
    register,
    login,
    logout,
    fetchMe,
    updateProfile,
  }
}
