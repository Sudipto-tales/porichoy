<template>
  <main class="flex-1 overflow-y-auto custom-scrollbar" :style="{ backgroundColor: 'var(--bg-page)' }">
    <div class="absolute inset-0 z-0 opacity-[0.02] pointer-events-none blueprint-fine"></div>

    <div class="max-w-6xl mx-auto px-6 py-16 relative z-10">

      <!-- Page Header -->
      <header class="mb-16 pb-12 animate-in fade-in slide-in-from-top-4 duration-700"
        :style="{ borderBottom: '1px solid var(--border)' }">
        <div class="flex items-start justify-between">
          <div>
            <h1 class="text-3xl md:text-4xl font-black tracking-tighter leading-none mb-4"
              :style="{ color: 'var(--text-primary)' }">
              IDENTITY <br /><span class="text-blue-400 italic">MODULE.</span>
            </h1>
            <p class="text-sm font-medium uppercase tracking-[0.3em]" :style="{ color: 'var(--text-muted)' }">
              User Profile &amp; Account Management
            </p>
          </div>
          <!-- Plan Badge -->
          <div class="hidden md:flex items-center gap-2 px-4 py-2 rounded-2xl"
            :style="{ backgroundColor: 'var(--bg-card)', border: '1px solid var(--border)' }">
            <i class="fas fa-crown text-amber-400 text-xs"></i>
            <span class="text-[10px] font-black uppercase tracking-widest text-amber-400">
              {{ auth.user.value?.plan || 'Free' }} Plan
            </span>
          </div>
        </div>
      </header>

      <div class="space-y-16 animate-in fade-in slide-in-from-bottom-4 duration-1000">

        <!-- ─── Avatar + Summary Card ─────────────────────── -->
        <section class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <!-- Left: Avatar Display -->
          <div class="flex flex-col items-center gap-4 p-8 rounded-3xl"
            :style="{ backgroundColor: 'var(--bg-card)', border: '1px solid var(--border)' }">
            <!-- Avatar circle with initials -->
            <div class="relative">
              <div class="h-24 w-24 rounded-3xl bg-gradient-to-br from-blue-500 to-purple-600 flex items-center justify-center text-2xl text-white font-black shadow-2xl select-none">
                {{ initials }}
              </div>
              <div class="absolute -bottom-2 -right-2 h-7 w-7 rounded-xl flex items-center justify-center bg-green-500 shadow-lg">
                <i class="fas fa-check text-white text-[10px]"></i>
              </div>
            </div>
            <div class="text-center">
              <p class="font-black text-base" :style="{ color: 'var(--text-primary)' }">
                {{ auth.user.value?.full_name || 'Anonymous' }}
              </p>
              <p class="text-[11px] font-medium mt-1 truncate max-w-[160px]" :style="{ color: 'var(--text-muted)' }">
                {{ auth.user.value?.email }}
              </p>
            </div>
            <div class="w-full mt-2 pt-4 border-t grid grid-cols-2 gap-3 text-center"
              :style="{ borderColor: 'var(--border)' }">
              <div>
                <p class="text-lg font-black" :style="{ color: 'var(--text-primary)' }">{{ designCount }}</p>
                <p class="text-[9px] font-bold uppercase tracking-widest" :style="{ color: 'var(--text-muted)' }">Designs</p>
              </div>
              <div>
                <p class="text-lg font-black" :style="{ color: 'var(--text-primary)' }">{{ memberSince }}</p>
                <p class="text-[9px] font-bold uppercase tracking-widest" :style="{ color: 'var(--text-muted)' }">Member Since</p>
              </div>
            </div>
          </div>

          <!-- Right: Edit Profile Form -->
          <div class="md:col-span-2">
            <form @submit.prevent="handleUpdateProfile" class="space-y-8 p-8 md:p-10 rounded-3xl h-full"
              :style="{ backgroundColor: 'var(--bg-card)', border: '1px solid var(--border)' }">

              <h3 class="text-xs font-black uppercase tracking-widest"
                :style="{ color: 'var(--text-secondary)' }">Identity Data</h3>

              <div class="space-y-6">
                <!-- Full Name -->
                <div class="relative">
                  <label class="absolute -top-2 left-4 px-2 text-[9px] font-black text-blue-400 uppercase tracking-widest z-10"
                    :style="{ backgroundColor: 'var(--bg-page)' }">Full Name</label>
                  <input v-model="profileForm.full_name" type="text" placeholder="Your full name"
                    class="w-full px-5 py-4 rounded-xl outline-none text-sm font-bold bg-transparent"
                    :style="{ border: '1px solid var(--border-input)', color: 'var(--text-primary)' }" />
                </div>

                <!-- Email (readonly) -->
                <div class="relative">
                  <label class="absolute -top-2 left-4 px-2 text-[9px] font-black uppercase tracking-widest z-10"
                    :style="{ backgroundColor: 'var(--bg-page)', color: 'var(--text-muted)' }">
                    Email Address <span class="text-amber-400">(Read-only)</span>
                  </label>
                  <input :value="auth.user.value?.email" type="email" readonly
                    class="w-full px-5 py-4 rounded-xl outline-none text-sm font-bold bg-transparent opacity-60 cursor-not-allowed"
                    :style="{ border: '1px solid var(--border-input)', color: 'var(--text-primary)' }" />
                </div>
              </div>

              <div class="flex items-center justify-between pt-4">
                <p v-if="profileMsg" class="text-[10px] font-bold italic"
                  :class="profileMsg.success ? 'text-green-400' : 'text-red-400'">
                  {{ profileMsg.text }}
                </p>
                <span v-else></span>
                <button type="submit" :disabled="auth.isLoading.value"
                  class="px-10 py-4 bg-blue-600 hover:bg-blue-500 disabled:opacity-50 text-white font-black text-[10px] uppercase tracking-[0.3em] rounded-xl transition-all flex items-center gap-3">
                  <i v-if="auth.isLoading.value" class="fas fa-spinner fa-spin"></i>
                  Update_Identity
                </button>
              </div>
            </form>
          </div>
        </section>

        <!-- ─── Password Section ───────────────────────────── -->
        <section class="grid grid-cols-1 md:grid-cols-3">
          <div class="space-y-2 mb-6 md:mb-0">
            <h3 class="text-xs font-black uppercase tracking-widest" :style="{ color: 'var(--text-primary)' }">Access Control</h3>
            <p class="text-[11px] leading-relaxed font-medium" :style="{ color: 'var(--text-muted)' }">
              Rotate your authentication credentials.
            </p>
          </div>
          <div class="md:col-span-2">
            <form @submit.prevent="handleUpdatePassword" class="space-y-8 p-8 md:p-12 rounded-3xl"
              :style="{ backgroundColor: 'var(--bg-card)', border: '1px solid var(--border)' }">
              <div class="space-y-6">
                <div class="relative">
                  <label class="absolute -top-2 left-4 px-2 text-[9px] font-black text-blue-400 uppercase tracking-widest z-10"
                    :style="{ backgroundColor: 'var(--bg-page)' }">New Password</label>
                  <input v-model="passwordForm.newPassword" type="password" placeholder="••••••••"
                    class="w-full px-5 py-4 rounded-xl outline-none text-sm font-bold bg-transparent"
                    :style="{ border: '1px solid var(--border-input)', color: 'var(--text-primary)' }" />
                </div>
                <div class="relative">
                  <label class="absolute -top-2 left-4 px-2 text-[9px] font-black uppercase tracking-widest z-10"
                    :style="{ backgroundColor: 'var(--bg-page)', color: 'var(--text-muted)' }">Confirm New Password</label>
                  <input v-model="passwordForm.confirm" type="password" placeholder="••••••••"
                    class="w-full px-5 py-4 rounded-xl outline-none text-sm font-bold bg-transparent"
                    :style="{ border: '1px solid var(--border-input)', color: 'var(--text-primary)' }" />
                </div>
              </div>
              <div class="pt-4 flex items-center justify-between">
                <p v-if="passwordMsg" class="text-[10px] font-bold italic"
                  :class="passwordMsg.success ? 'text-green-400' : 'text-red-400'">
                  {{ passwordMsg.text }}
                </p>
                <span v-else></span>
                <button type="submit" :disabled="auth.isLoading.value"
                  class="px-10 py-4 bg-blue-600 hover:bg-blue-500 disabled:opacity-50 text-white font-black text-[10px] uppercase tracking-[0.3em] rounded-xl transition-all">
                  Rotate_Credentials
                </button>
              </div>
            </form>
          </div>
        </section>

        <!-- ─── API Keys Section ────────────────────────────── -->
        <section class="grid grid-cols-1 md:grid-cols-3" :style="{ borderTop: '1px solid var(--border)' }" style="padding-top:4rem">
          <div class="space-y-2 mb-6 md:mb-0">
            <h3 class="text-xs font-black uppercase tracking-widest" :style="{ color: 'var(--text-primary)' }">API Access</h3>
            <p class="text-[11px] leading-relaxed font-medium" :style="{ color: 'var(--text-muted)' }">
              Generate keys for programmatic access.<br />
              Key is shown <span class="text-blue-400 font-black">once only</span>.
            </p>
          </div>
          <div class="md:col-span-2 space-y-4">
            <!-- Generate New Key -->
            <div class="p-6 rounded-3xl space-y-4" :style="{ backgroundColor: 'var(--bg-card)', border: '1px solid var(--border)' }">
              <div class="flex items-center gap-3">
                <input v-model="newKeyLabel" type="text" placeholder="Label (e.g. My SaaS App)"
                  class="flex-1 px-4 py-3 rounded-xl outline-none text-sm font-bold bg-transparent"
                  :style="{ border: '1px solid var(--border-input)', color: 'var(--text-primary)' }" />
                <button @click="generateKey" :disabled="!newKeyLabel || keyLoading"
                  class="px-6 py-3 bg-blue-600 hover:bg-blue-500 disabled:opacity-50 text-white font-black text-[10px] uppercase tracking-widest rounded-xl transition-all flex items-center gap-2">
                  <i v-if="keyLoading" class="fas fa-spinner fa-spin"></i>
                  <i v-else class="fas fa-plus"></i>
                  Generate
                </button>
              </div>

              <!-- One-time reveal -->
              <Transition name="slide-down">
                <div v-if="revealedKey" class="p-4 rounded-2xl flex items-center gap-4" style="background: rgba(59,130,246,0.06); border:1px solid rgba(59,130,246,0.2)">
                  <i class="fas fa-key text-blue-400 text-sm shrink-0"></i>
                  <div class="flex-1 min-w-0">
                    <p class="text-[9px] font-black uppercase tracking-widest text-blue-400 mb-1">Save this key — shown once!</p>
                    <code class="font-mono text-xs break-all" :style="{ color: 'var(--text-primary)' }">{{ revealedKey }}</code>
                  </div>
                  <button @click="copyKey" class="shrink-0 px-3 py-2 rounded-xl text-[9px] font-black uppercase tracking-widest transition-all"
                    :style="{ backgroundColor: 'var(--bg-surface-alt)', color: 'var(--text-secondary)' }">
                    <i :class="copied ? 'fas fa-check text-green-400' : 'fas fa-copy'"></i>
                  </button>
                </div>
              </Transition>
            </div>

            <!-- Keys List -->
            <div v-for="key in apiKeys" :key="key.id" class="flex items-center justify-between p-5 rounded-2xl"
              :style="{ backgroundColor: 'var(--bg-card)', border: '1px solid var(--border)' }">
              <div class="flex items-center gap-4">
                <div class="h-9 w-9 rounded-xl flex items-center justify-center shrink-0"
                  :style="{ backgroundColor: 'var(--icon-bg)' }">
                  <i class="fas fa-key text-blue-400 text-xs"></i>
                </div>
                <div>
                  <p class="text-xs font-black" :style="{ color: 'var(--text-primary)' }">{{ key.label }}</p>
                  <code class="text-[10px]" :style="{ color: 'var(--text-muted)' }">{{ key.key_preview }}</code>
                </div>
              </div>
              <button @click="revokeKey(key.id)"
                class="px-3 py-1.5 rounded-xl text-[9px] font-black uppercase tracking-widest transition-all hover:bg-red-600 hover:text-white"
                :style="{ border: '1px solid var(--danger-border)', color: 'var(--danger-text)' }">
                Revoke
              </button>
            </div>

            <p v-if="!apiKeys.length" class="text-center text-[11px] py-4"
              :style="{ color: 'var(--text-muted)' }">No API keys yet.</p>
          </div>
        </section>

        <!-- ─── Danger Zone ─────────────────────────────────── -->
        <section class="pt-12" :style="{ borderTop: '1px solid var(--border)' }">
          <div class="p-8 rounded-3xl flex flex-col md:flex-row md:items-center justify-between gap-6"
            :style="{ backgroundColor: 'var(--danger-bg)', border: '1px solid var(--danger-border)' }">
            <div>
              <h3 class="text-xs font-black uppercase tracking-widest mb-1" :style="{ color: 'var(--danger-text)' }">
                Erase Identity
              </h3>
              <p class="text-[11px] font-medium" :style="{ color: 'var(--text-muted)' }">
                Permanently decommission your account and all associated designs.
              </p>
            </div>
            <button class="px-6 py-3 text-[10px] font-black uppercase tracking-widest rounded-xl transition-all hover:bg-red-600 hover:text-white"
              :style="{ border: '1px solid var(--danger-border)', color: 'var(--danger-text)' }">
              Decommission_Identity
            </button>
          </div>
        </section>

      </div>
    </div>
  </main>
</template>

<script setup>
definePageMeta({ layout: 'dashboard-layout' })

const auth = useAuth()
const config = useRuntimeConfig()
const BASE = config.public.apiBase

// ── Profile form ─────────────────────────────────────────────────────────────
const profileForm = reactive({ full_name: '' })
const profileMsg = ref(null)

// ── Password form ─────────────────────────────────────────────────────────────
const passwordForm = reactive({ newPassword: '', confirm: '' })
const passwordMsg = ref(null)

// ── API Keys ──────────────────────────────────────────────────────────────────
const apiKeys = ref([])
const newKeyLabel = ref('')
const revealedKey = ref(null)
const keyLoading = ref(false)
const copied = ref(false)
const designCount = ref(0)

// ── Computed ──────────────────────────────────────────────────────────────────
const initials = computed(() => {
  const name = auth.user.value?.full_name || auth.user.value?.email || 'U'
  return name.split(' ').map(w => w[0]).join('').toUpperCase().slice(0, 2)
})

const memberSince = computed(() => {
  if (!auth.user.value?.created_at) return '—'
  return new Date(auth.user.value.created_at).getFullYear()
})

// ── Actions ───────────────────────────────────────────────────────────────────
const handleUpdateProfile = async () => {
  profileMsg.value = null
  const res = await auth.updateProfile({ full_name: profileForm.full_name })
  profileMsg.value = res.success
    ? { success: true, text: 'Identity updated successfully.' }
    : { success: false, text: res.error }
  setTimeout(() => { profileMsg.value = null }, 3000)
}

const handleUpdatePassword = async () => {
  passwordMsg.value = null
  if (passwordForm.newPassword !== passwordForm.confirm) {
    passwordMsg.value = { success: false, text: 'Passwords do not match.' }
    return
  }
  if (passwordForm.newPassword.length < 8) {
    passwordMsg.value = { success: false, text: 'Password must be at least 8 characters.' }
    return
  }
  const res = await auth.updateProfile({ password: passwordForm.newPassword })
  passwordMsg.value = res.success
    ? { success: true, text: 'Credentials rotated successfully.' }
    : { success: false, text: res.error }
  if (res.success) { passwordForm.newPassword = ''; passwordForm.confirm = '' }
  setTimeout(() => { passwordMsg.value = null }, 3000)
}

const fetchApiKeys = async () => {
  if (!auth.accessToken.value) return
  try {
    apiKeys.value = await $fetch(`${BASE}/api/v1/api-keys`, {
      headers: { Authorization: `Bearer ${auth.accessToken.value}` },
    })
  } catch { apiKeys.value = [] }
}

const generateKey = async () => {
  if (!newKeyLabel.value) return
  keyLoading.value = true
  revealedKey.value = null
  try {
    const res = await $fetch(`${BASE}/api/v1/api-keys`, {
      method: 'POST',
      headers: { Authorization: `Bearer ${auth.accessToken.value}` },
      body: { label: newKeyLabel.value, scopes: '*' },
    })
    revealedKey.value = res.raw_key
    apiKeys.value.unshift(res)
    newKeyLabel.value = ''
  } catch (err) {
    console.error('Key generation failed:', err)
  } finally {
    keyLoading.value = false
  }
}

const revokeKey = async (keyId) => {
  try {
    await $fetch(`${BASE}/api/v1/api-keys/${keyId}`, {
      method: 'DELETE',
      headers: { Authorization: `Bearer ${auth.accessToken.value}` },
    })
    apiKeys.value = apiKeys.value.filter(k => k.id !== keyId)
    if (revealedKey.value) revealedKey.value = null
  } catch (err) {
    console.error('Revoke failed:', err)
  }
}

const copyKey = async () => {
  if (!revealedKey.value) return
  await navigator.clipboard.writeText(revealedKey.value)
  copied.value = true
  setTimeout(() => { copied.value = false }, 2000)
}

// ── Lifecycle ─────────────────────────────────────────────────────────────────
onMounted(async () => {
  if (!auth.user.value) await auth.fetchMe()

  profileForm.full_name = auth.user.value?.full_name || ''
  await fetchApiKeys()

  // Get design count
  try {
    const designs = await $fetch(`${BASE}/api/v1/designs`, {
      headers: { Authorization: `Bearer ${auth.accessToken.value}` },
    })
    designCount.value = designs.length
  } catch { designCount.value = 0 }
})

useSeoMeta({
  title: `${config.public.appName} — Identity Module`,
  description: 'Manage your Porichoy profile, API keys, and account settings.',
})
</script>

<style scoped>
.blueprint-fine {
  background-image:
    linear-gradient(to right, var(--grid-pattern) 1px, transparent 1px),
    linear-gradient(to bottom, var(--grid-pattern) 1px, transparent 1px);
  background-size: 80px 80px;
}
.custom-scrollbar::-webkit-scrollbar { width: 4px; }
.custom-scrollbar::-webkit-scrollbar-thumb { background: var(--scrollbar-thumb); border-radius: 10px; }
input:focus { border-color: rgba(59, 130, 246, 0.4) !important; }

/* Slide-down transition for revealed key */
.slide-down-enter-active, .slide-down-leave-active { transition: all 0.35s ease; }
.slide-down-enter-from, .slide-down-leave-to { opacity: 0; transform: translateY(-8px); }
</style>
