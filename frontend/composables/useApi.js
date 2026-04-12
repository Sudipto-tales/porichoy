/**
 * useApi — Base composable for talking to the FastAPI backend.
 * Reads NUXT_PUBLIC_API_BASE from runtimeConfig (set in .env).
 * Automatically injects Bearer token from useAuth if available.
 */
export const useApi = () => {
  const config = useRuntimeConfig()
  const auth = useAuth()

  const BASE = config.public.apiBase || 'http://localhost:8000'

  const getHeaders = () => {
    const headers = { 'Content-Type': 'application/json' }
    const token = auth.accessToken?.value
    if (token) headers['Authorization'] = `Bearer ${token}`
    return headers
  }

  const get = (path, opts = {}) =>
    $fetch(`${BASE}${path}`, { method: 'GET', headers: getHeaders(), ...opts })

  const post = (path, body, opts = {}) =>
    $fetch(`${BASE}${path}`, { method: 'POST', headers: getHeaders(), body, ...opts })

  const patch = (path, body, opts = {}) =>
    $fetch(`${BASE}${path}`, { method: 'PATCH', headers: getHeaders(), body, ...opts })

  const del = (path, opts = {}) =>
    $fetch(`${BASE}${path}`, { method: 'DELETE', headers: getHeaders(), ...opts })

  return { get, post, patch, del, BASE }
}
