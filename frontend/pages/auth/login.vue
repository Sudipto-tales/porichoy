<template>
  <div class="h-screen flex flex-col items-center justify-center p-6 bg-[#FDFDFD] font-sans selection:bg-blue-500/30">
    <div class="absolute inset-0 z-0 opacity-[0.03] pointer-events-none blueprint-fine"></div>

    <div class="w-full max-w-md relative z-10 space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-700">
      
      <div class="text-center space-y-2">
        <NuxtLink to="/" class="inline-block group">
          <img src="/porichoy.favicon.png" alt="Porichoy Logo" class="w-12 h-12 mx-auto group-hover:scale-110 transition-transform duration-300" />
        </NuxtLink>
        <h1 class="text-3xl font-black tracking-tighter uppercase leading-none mt-4">
          Access <br /><span class="text-blue-400 italic">Identity.</span>
        </h1>
        <p class="text-xs font-black text-gray-400 uppercase tracking-[0.3em]">Sign in to your workspace</p>
      </div>

      <div class="p-8 rounded-[2rem] shadow-2xl bg-white border border-gray-100">
        <form @submit.prevent="handleLogin" class="space-y-6">
          <div class="relative">
            <label class="absolute -top-2 left-4 px-2 text-[9px] font-black text-blue-400 uppercase tracking-widest z-10 bg-white">Email Address</label>
            <input v-model="form.email" type="email" placeholder="email@example.com" required
              class="w-full px-5 py-4 rounded-xl border border-gray-100 outline-none text-sm font-bold focus:border-blue-400 transition-all bg-gray-50/30" />
          </div>

          <div class="relative">
            <label class="absolute -top-2 left-4 px-2 text-[9px] font-black text-gray-400 uppercase tracking-widest z-10 bg-white">Password</label>
            <input v-model="form.password" type="password" placeholder="••••••••" required
              class="w-full px-5 py-4 rounded-xl border border-gray-100 outline-none text-sm font-bold focus:border-blue-400 transition-all bg-gray-50/30" />
          </div>

          <p v-if="error" class="text-[10px] text-red-500 font-bold italic">{{ error }}</p>

          <button :disabled="auth.isLoading.value" type="submit"
            class="w-full py-4 bg-black text-white rounded-xl text-xs font-black uppercase tracking-[0.3em] hover:bg-blue-600 transition-all duration-300 disabled:opacity-50 flex items-center justify-center gap-2">
            <i v-if="auth.isLoading.value" class="fas fa-spinner fa-spin"></i>
            Authorize_Session
          </button>
        </form>

        <div class="mt-8 pt-6 border-t border-gray-50 text-center">
          <p class="text-[11px] font-medium text-gray-400">
            Don't have an identity yet? 
            <NuxtLink to="/auth/register" class="text-blue-400 font-bold hover:underline">Create_One</NuxtLink>
          </p>
        </div>
      </div>

      <div class="text-center">
        <NuxtLink to="/" class="text-[10px] font-black text-gray-300 uppercase tracking-widest hover:text-gray-400 transition-colors">
          <i class="fas fa-arrow-left mr-2"></i> Back to Terminal
        </NuxtLink>
      </div>
    </div>
  </div>
</template>

<script setup>
definePageMeta({ layout: false })
const auth = useAuth()
const router = useRouter()

const form = reactive({ email: '', password: '' })
const error = ref('')

const handleLogin = async () => {
  error.value = ''
  const res = await auth.login(form)
  if (res.success) {
    router.push('/dashboard')
  } else {
    error.value = res.error
  }
}
</script>

<style scoped>
.blueprint-fine {
  background-image: 
    linear-gradient(to right, rgba(0,0,0,0.05) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(0,0,0,0.05) 1px, transparent 1px);
  background-size: 80px 80px;
}
</style>
