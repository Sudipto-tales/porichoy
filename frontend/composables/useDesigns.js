/**
 * useDesigns — Composable for interacting with /api/v1/designs
 */
export const useDesigns = () => {
  const { get, post, patch, del } = useApi()
  const designs = useState('designs_list', () => [])
  const isLoading = useState('designs_loading', () => false)

  const fetchDesigns = async (category = null) => {
    isLoading.value = true
    try {
      const params = category ? `?category=${category}` : ''
      designs.value = await get(`/api/v1/designs${params}`)
    } catch (err) {
      console.error('Failed to fetch designs:', err)
    } finally {
      isLoading.value = false
    }
  }

  const createDesign = async (payload) => {
    try {
      const design = await post('/api/v1/designs', payload)
      designs.value.unshift(design)
      return { success: true, design }
    } catch (err) {
      return { success: false, error: err?.data?.detail || 'Failed to create design.' }
    }
  }

  const updateDesign = async (id, payload) => {
    try {
      const updated = await patch(`/api/v1/designs/${id}`, payload)
      const idx = designs.value.findIndex(d => d.id === id)
      if (idx !== -1) designs.value[idx] = updated
      return { success: true, design: updated }
    } catch (err) {
      return { success: false, error: err?.data?.detail || 'Failed to update design.' }
    }
  }

  const deleteDesign = async (id) => {
    try {
      await del(`/api/v1/designs/${id}`)
      designs.value = designs.value.filter(d => d.id !== id)
      return { success: true }
    } catch (err) {
      return { success: false, error: err?.data?.detail || 'Failed to delete design.' }
    }
  }

  return { designs, isLoading, fetchDesigns, createDesign, updateDesign, deleteDesign }
}
